# 04. Open-source reuse: editors and plan recognition

Scout report (fable-baton `scout`), gathered 2026-12-01 from the project pages. Star counts and dates change; "not stated" means the page did not show it. License notes are facts about the license, not legal advice.

## A. Plan and furniture editors

| Project | License | Activity; stars | Stack | Does | Closed SaaS reuse |
|---|---|---|---|---|---|
| [blueprint3d](https://github.com/furnishup/blueprint3d) | MIT | updated Jan 2021; 2.0k | TypeScript, three.js | 2D plan, 3D design | Allowed (keep notice) |
| [blueprint3d-modern](https://github.com/charmlinn/blueprint3d-modern) ([forum post](https://discourse.threejs.org/t/blueprint3d-modern-a-full-typescript-three-js-r181-rewrite-of-the-abandoned-blueprint3d-floor-planner/90610)) | MIT | forum post 2026-03-26; 152 | TypeScript, three.js r181, Next.js 15 | 2D walls, 2D/3D toggle, drag furniture from a catalogue | Allowed |
| [react-planner](https://github.com/cvdlab/react-planner) | MIT | last push about 2024-04; 1.5k | React, Redux | 2D plan, 3D navigation, catalogue drag-in | Allowed |
| [pascalorg/editor](https://github.com/pascalorg/editor) | MIT | release 1.0.0, 2026-09-12; 25.2k | React 19, Next.js 16, react-three-fiber, WebGPU | 3D building editor, furniture placement; walkthrough demos are in a separate non-open "Pascal Next" preview | Allowed |
| [openPlan3D](https://github.com/laanlabs/openPlan3D) | MIT | not stated; 258 | SvelteKit, three.js | 2D/3D editor; drag, rotate, resize furniture | Allowed |
| [blueprint-js](https://github.com/aalavandhaann/blueprint-js) | MIT | not stated; 588 | PixiJS, three.js | blueprint3d-derived 2D and 3D | Allowed |
| [house-planner](https://github.com/egmalt/house-planner) | MIT (assets separate) | not stated; 308 | React 19, Konva, react-three-fiber | 2D (mm scale) plus 3D preview | Allowed (code) |
| [threejs-sims-house-builder](https://github.com/ch-bas/threejs-sims-house-builder) | MIT | not stated; 83 | three.js, React, Next.js 15 | 3D home builder; SVG/DXF/PDF plan export | Allowed |
| [Sweet Home 3D](https://www.sweethome3d.com/) ([JS online](https://www.sweethome3d.com/SweetHome3DJSOnline.jsp), [license](https://www.sweethome3d.com/license/)) | GPL-2.0 or later | v7.5, updated 2026-10-20 | Java; JS/WebGL port | Desktop editor; HTML5 3D viewer export | Derivative code must stay GPL when distributed |
| [threejs-3d-room-designer](https://github.com/CodeHole7/threejs-3d-room-designer) | none shown | not stated; 461 | React, three.js | 2D walls, 3D, product placement | No license: no right to reuse |
| [planova](https://github.com/XUranus/planova) | Apache-2.0 | not stated; 6 | Tauri, react-three-fiber | Desktop AI plan photo/PDF to 3D | Allowed |

## B. Plan recognition (image to walls, rooms, doors)

| Project | License | Date; stars | Does | Closed SaaS reuse |
|---|---|---|---|---|
| [CubiCasa5k](https://github.com/CubiCasa/CubiCasa5k) ([dataset](https://zenodo.org/records/2613548)) | Code CC BY-NC 4.0; data CC BY-NC-SA 4.0 | dataset 2019; 629 | Multi-task plan model, 5,000 plans | Non-commercial only |
| [MLSTRUCT-FP](https://github.com/MLSTRUCT/MLSTRUCT-FP) | MIT (code); dataset license not stated | archived 2026-04-29; 67 | 954 plans, 70,873 wall segments; data loader, no model | Code allowed; check data terms |
| [MitUNet](https://github.com/aliasstudio/mitunet) ([paper](https://arxiv.org/abs/2512.02413)), 2025 | Code MIT; weights CC BY-NC 4.0 | 20 | Wall segmentation | Retrain with own data to use commercially |
| [Raster2Seq](https://github.com/Cornell-VAILab/Raster2Seq), 2026 | Code MIT; checkpoints CC BY-NC 4.0 | 82 | Raster to room, door, window polygons | README: weights do not cover commercial SaaS |
| [FloorplanTransformation](https://github.com/art-programmer/FloorplanTransformation) (ICCV 2017) | MIT | 689 | Raster to walls, doors, icons, rooms | Allowed, but old stack (Torch7, Python 2.7) |
| [DeepFloorplan](https://github.com/zlzeng/DeepFloorplan) (ICCV 2019) | GPL-3.0 | 419 | Room boundaries and room types | GPL obligations if distributed |

Papers with no code found: [FGSSNet](https://arxiv.org/abs/2507.10343) (Jul 2025), [FloorplanVLM](https://arxiv.org/abs/2602.06507) (Feb 2026, releases FPBench-2K), [SALI-FP](https://arxiv.org/abs/2609.25615).

Also checked, licenses not stated: [RasterScan](https://github.com/RasterScan/Floor-Plan-Recognition), [xmarva/floorplan-detection](https://github.com/xmarva/floorplan-detection), [arcada](https://github.com/TechSeeDev/arcada), [planto3d](https://github.com/gyetis/planto3d), [floor-plan-editor](https://github.com/makamekm/floor-plan-editor).

## License facts used above

- MIT, Apache-2.0: hosted and closed-source use permitted; keep the notices.
- GPL-2.0+, GPL-3.0: distributed derivative or combined code must be GPL with source.
- CC BY-NC: commercial use not granted.
- No license shown: default copyright, no permission granted.
