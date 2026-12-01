# 04. Technology options

For each stage: what we use now, what else exists, and a recommendation. The recommendations favour your current stack (Next.js, NestJS, TypeScript, PostgreSQL, Prisma, AWS, Docker) so you can build with what you already know.

## Reading the floor plan (biggest gain)

| Option | What it is | Fit |
|---|---|---|
| **Now:** Claude types pixel coordinates | Accurate but slow and costly per house | Replace |
| OpenCV line and thick-stroke detection | Classical image processing; `tools/scan_lines.py` already starts this | Good first step, free, needs clean plans |
| Open-source plan-recognition models | Research models detect walls, rooms, doors and windows, for example a U-Net wall-polygon model with its dataset ([MLSTRUCT-FP](https://github.com/MLSTRUCT/MLSTRUCT-FP)), a multi-task network for walls, doors, windows and room types ([Zeng et al.](https://arxiv.org/abs/1908.11025)), and a Hugging Face model that outputs walls, rooms, doors and windows as JSON boxes ([2DPlan2Strct](https://huggingface.co/OsamaMo/2dplan2strct)) | Promising; test on your plans, Indian hand-drawn styles may need fine-tuning |
| Train your own segmentation | Label a few dozen of your plans and train an instance-segmentation model ([Roboflow guide](https://roboflow.com/answers/detect-floor-plans)) | Best accuracy for your plan style; needs labelled data |
| **Click-to-trace editor** | A web canvas over the plan; the user clicks wall corners, drags doors; snaps to detected lines | **Recommended for v1.** Fast, accurate, a human stays in control, and it doubles as the correction tool for any model later |

Recommendation: build the trace editor first (it is also the review screen in the SaaS), add OpenCV snapping, then add an ML model that pre-fills it.

## Building the 3D model

| Option | Pros | Cons |
|---|---|---|
| **Now:** Blender `bpy` (Python) | Full control, Cycles bake, procedural textures | Heavy (Python 3.11, bpy wheel), needs a worker machine |
| three.js geometry built in the browser from `plan.json` | No server build; instant preview while tracing | No offline light bake; lower visual quality |
| IFC / BIM (IfcOpenShell) | Standard format architects can open | More complex; useful later for export |

Recommendation: keep Blender for the final quality build (it already works). Add a quick three.js preview straight from `plan.json` for the trace and sign-off step.

## Lighting

| Option | Look | Phone performance | Build time |
|---|---|---|---|
| **Now:** Cycles lightmap bake | Best | Good if textures fit memory | About 10 min per mode on CPU |
| Bake on a cloud GPU (AWS g-instances, RunPod, Modal) | Same | Same | Minutes |
| Real-time lights + ambient occlusion only | Flat, game-like | Variable on low-end GPUs | None |
| WebGPU path tracing in the browser | Very good on new devices | Poor or unsupported on budget phones | None |

Recommendation: keep baking, move it to a GPU worker, and ship a mobile tier with smaller lightmaps.

## Viewer

| Option | Notes |
|---|---|
| **Now:** three.js + Vite | Works; keep it |
| Babylon.js, PlayCanvas | Similar engines; switching would buy little |
| Gaussian splatting | For real-world photo capture of built houses, not for plans; a possible later "as built" feature |

## Storage, hosting and access

| Need | Option |
|---|---|
| App and pages | Next.js on Vercel (current host), or your AWS + Docker setup |
| Private house files | Vercel private Blob, or S3 / Cloudflare R2. Vercel's signed URLs give time-limited access to one file without exposing the store token ([Vercel docs](https://vercel.com/docs/vercel-blob/vercel-signed-urls)) |
| Users, houses, access | PostgreSQL + Prisma |
| Login | Auth.js, or your NestJS auth; passwords hashed with argon2 or bcrypt |
| Build jobs | Queue (SQS or BullMQ on Redis) + Docker workers with Blender |

## Using Claude in the product

| Use | Where |
|---|---|
| Owner intake chat that fills the intake form | Cheap model, text only |
| Explaining ambiguous plan marks ("16c", "CB1") | Larger model, one cropped image |
| Room critic, one round | Smaller model, 768 px images, fixed checklist |
| Writing the "assumptions" and "check with your architect" notes | Text only, from `plan.json` |

Everything else (tracing, furnishing rules, building, baking, packing, testing) stays deterministic code, so the cost per house is predictable.
