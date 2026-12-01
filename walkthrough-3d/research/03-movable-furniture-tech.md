# 03 — Moving furniture in a three.js walkthrough

Scope: web sources only, read at fetch time. Nothing here comes from memory. Items marked **unverified** or **not read** are open.

## 1. Moving objects and touch

- **TransformControls** (three.js) supports translation and rotation snapping through `setTranslationSnap` (world units) and `setRotationSnap` (radians). Its docs say the mouse down/up handlers also cover touch. [threejs.org TransformControls docs](https://threejs.org/docs/pages/TransformControls.html)
- Its source listens for pointer events, captures the pointer on press (unless pointer lock is on), and sets `touchAction` to `none` so the browser does not scroll while a gizmo is dragged. Hover feedback is limited to mouse and pen. [TransformControls.js](https://unpkg.com/three/examples/jsm/controls/TransformControls.js)
- **DragControls** uses the same pointer events but does not capture the pointer. Leaving the canvas therefore ends a drag. Its docs list fewer events than the source fires (`dragstart` is missing from the list). [DragControls.js](https://unpkg.com/three/examples/jsm/controls/DragControls.js), [DragControls docs](https://threejs.org/docs/pages/DragControls.html)
- A 2020 forum thread reports touch conflicts with DragControls on phones. The recorded fix was to remove `preventDefault()` calls from the library source, which we should not copy into a shipped app. [forum thread](https://discourse.threejs.org/t/mobile-devices-and-dragcontrols/14461.md)
- **drei** wrappers add axis locks, drag limits and a pause of the default camera controls during a gizmo drag. Their docs do not discuss touch. [TransformControls](https://drei.docs.pmnd.rs/gizmos/transform-controls), [DragControls](https://drei.docs.pmnd.rs/gizmos/drag-controls), [PivotControls](https://drei.docs.pmnd.rs/gizmos/pivot-controls)

**Implication:** TransformControls with snapping is the closest fit for dragging furniture. We need to test it on the Nord CE2 Lite before trusting it. Touch behaviour is not documented.

**Not read:** the drei PivotControls source (rate-limited, then failed).

## 2. Floor and wall constraints

- `Box3.setFromObject` returns a world-axis-aligned box, which can be looser than the object. Passing `precise = true` gives a tighter box at more cost. `intersectsBox` checks overlap. [Box3 docs](https://threejs.org/docs/pages/Box3.html)
- Forum options for wall collision: 8-direction raycasts (described by its author as the crude option), a `three-mesh-bvh` shapecast (more robust), or a physics engine. [forum thread](https://discourse.threejs.org/t/collision-with-walls-floors-objects-furniture-in-room-when-using-transform-controls/60049)
- The Pascal editor uses a spatial grid with 0.5 m cells. It can ignore the moved item's own ID during checks, and it does not provide snapping. [Pascal spatial-queries guide](https://www.mintlify.com/pascalorg/editor/guides/spatial-queries)
- Physics options:
  - `@react-three/rapier` wraps Rapier, a WASM engine. It loads lazily, so a Suspense boundary is needed, and the default step is a fixed 60 fps. [repo](https://github.com/pmndrs/react-three-rapier)
  - `cannon-es` is a JavaScript-only fork with tree shaking. Its README gives no size or mobile figures. [repo](https://github.com/pmndrs/cannon-es)
  - PlayCanvas guidance (its engine, not three.js) says to limit dynamic rigid bodies, more so on phones. [guidelines](https://developer.playcanvas.com/user-manual/optimization/guidelines/)
- A configurator thread names keeping props on the floor as the main placement feature. It says Blueprint 3D caps its frame rate on slow hardware. [forum thread](https://discourse.threejs.org/t/seeking-advice-on-how-to-create-a-3d-room-configurator-using-three-js/81927)

**Implication:** A footprint check (box overlap against wall and floor boxes) is enough for placement. We do not need a physics world. This is our own reasoning, not a sourced claim.

## 3. Lighting moved objects

- `lightMap` and `aoMap` each need a second UV set. Our baked lightmaps already depend on this. [MeshStandardMaterial docs](https://threejs.org/docs/pages/MeshStandardMaterial.html)
- A Blender-to-three.js lightmap thread on UV2 is unresolved. Replies point to matching UVs to vertices. [forum thread](https://discourse.threejs.org/t/apply-uv-coordinates-and-lightmaps-baked-from-blender-to-mesh/63910.md)
- `LightProbeGenerator` builds a light probe from an environment map. `fromCubeRenderTarget` is async and needs RGBA. `fromCubeTexture` is synchronous. [LightProbeGenerator docs](https://threejs.org/docs/pages/LightProbeGenerator.html)
- `LightProbeGrid` gives position-dependent diffuse lighting from an L2 spherical-harmonic grid. The main build targets WebGPURenderer, and moving-object support is not documented. [LightProbeGrid docs](https://threejs.org/docs/pages/LightProbeGrid.html)
- drei `ContactShadows` warns about its cost. Its `frames` option caps renders, so a static scene can render once. [drei docs](https://drei.docs.pmnd.rs/staging/contact-shadows)
- Google's model-viewer draws its ground shadow with a depth pass, two blur passes and a transparent plane. Changing softness reallocates buffers. [Shadow.ts](https://cdn.jsdelivr.net/npm/@google/model-viewer@4.2.0/src/three-components/Shadow.ts)
- A forum thread on a baked gallery suggests light probes, per-room environment maps, an AO shadow-catcher plane, and matching colour and intensity. [forum thread](https://discourse.threejs.org/t/blending-dynamic-objects-into-a-baked-scene/65558)

**Implication:** A moved object needs its own soft contact shadow (for example a ContactShadows-style blurred plane) and light probes matched to the room. Baked lightmaps stay fixed to the static geometry.

## 4. Saving and sharing a layout

- Object transforms live in `position`, `quaternion`, `rotation` and `scale`. The `toJSON()` docs do not list all output fields. [Object3D docs](https://threejs.org/docs/pages/Object3D.html)
- A save thread suggests `toJSON()` with `ObjectLoader.parse()`. Transforms baked into geometry are lost, because JSON keeps only generator inputs. The workaround is to rotate the mesh instead. [forum thread](https://discourse.threejs.org/t/the-best-way-to-save-and-open-three-js-scene/16158)
- **Unverified:** a secondary summary (Dec 2025) gives browser URL limits of about 2 MB in Chromium and 1 MB in Firefox. Safari, Edge and servers are not covered. [summary](https://feeds.simonwillison.net/2025/Dec/23/url-limits-investigation/)

**Implication:** Store a layout as a small JSON list of `{ id, x, z, rotationY }` per moved item, not as a serialized scene. Send it to the server, not in the URL.

## 5. Mobile performance

- drei `PerformanceMonitor` reacts to averaged FPS. Adaptive resolution lowers the pixel ratio at runtime. With `frameloop="demand"`, direct mutations need `invalidate()`. [R3F scaling docs](https://r3f.docs.pmnd.rs/advanced/scaling-performance)
- PlayCanvas guidance (not three.js): about 100–200 draw calls on low-end phones, and six renders per shadow-casting omni light. [guidelines](https://developer.playcanvas.com/user-manual/optimization/guidelines/)
- `KTX2Loader` needs `detectSupport()` before loading and needs WebAssembly. [KTX2Loader docs](https://threejs.org/docs/pages/KTX2Loader.html)
- A KTX forum thread favours ASTC on mobile with ETC1/ETC2 fallback. Another reply says ETC1S data falls back to uncompressed RGBA, which costs memory. [forum thread](https://discourse.threejs.org/t/ktx-astc-etc-support/50815)
- Chrome 121 turned WebGPU on by default for some Android 12+ devices with Qualcomm and ARM GPUs. [Chrome blog](https://developer.chrome.com/blog/new-in-webgpu-121)
- `WebGPURenderer` falls back to WebGL 2 when WebGPU is missing. Setting `forceWebGL` pins it to WebGL 2. [WebGPURenderer docs](https://threejs.org/docs/pages/WebGPURenderer.html)

**Implication:** Keep the phone on the current WebGL 2 path, with the existing pixel-ratio cap and one lightmap set resident. Do not switch to WebGPU for this feature.

## Not read or failed

- bundlephobia.com for `cannon-es` (blocked, not retried). No bundle sizes.
- three.js `InstancedMesh` docs (blocked, not retried).
- drei `PivotControls` source (rate-limited, then failed).
- Two forum pages and the ch-bas house-builder repo (output too large).
- The model-viewer lighting example (no shadow text found).

## Open questions

1. Does TransformControls drag feel right on the Nord CE2 Lite? This needs a device test.
2. How do moved objects get soft contact shadows and matched probes without re-baking?
3. Is a footprint-only check enough, or do we need real collision?
