# 06. The SaaS plan: upload a plan, get a walkthrough link

The end goal: a user signs up, uploads floor plans (and optionally an exterior photo), answers a short form, and some time later receives a private link to a 3D walkthrough of their house.

This is not to be built now. It is the direction every step in docs 03 to 05 should move towards, so nothing built today is thrown away.

## User journey

1. Sign up, create a project ("My house").
2. Upload: floor plan per level (PNG, JPG or PDF), optional exterior photo.
3. Intake form: levels, terrace use, room names, fixed items, style preset.
4. **Review the trace**: the app shows the detected walls, doors and windows over the plan; the user corrects by clicking (the trace editor from doc 04).
5. Confirm. The house goes into the build queue; the user sees status ("Building", "Lighting", "Ready").
6. Get the link (`/h/<slug>`), share it with family or the architect by inviting them (doc 05 access model).
7. Ask for changes ("move the sofa", "evening light too dark") as a new version.

## System architecture

```
Browser (Next.js app)
  ├─ upload, intake, trace editor, status, viewer
  │
API (Next.js routes or NestJS)
  ├─ auth, projects, houses, versions, access
  ├─ PostgreSQL (Prisma)
  ├─ private object storage (plans, bundles)
  └─ job queue (SQS or BullMQ)
          │
Workers (Docker)
  ├─ trace worker      : plan image -> draft plan.json (OpenCV / ML)
  ├─ build worker      : plan.json -> Blender scene -> checks -> renders
  ├─ bake worker (GPU) : lightmaps day/evening, mobile tier
  ├─ pack worker       : Draco glTF + KTX2 bundle -> storage
  └─ review worker     : optional Claude critic, one round, small images
```

Each worker is a stage of today's pipeline, wrapped in a container with a job contract: input files in storage, output files in storage, a status update in the database. Today's scripts (`build_plan.py`, `blender/*.py`, `pack_assets.mjs`, `test_viewer.mjs`) become the worker code with few changes.

## Where AI is used, and the cost to control

| Stage | AI | Cost driver | Control |
|---|---|---|---|
| Trace | ML model, not an LLM | GPU seconds | User corrects in the editor |
| Ambiguous marks | LLM on one crop | Image tokens | Only when the trace flags something |
| Furnishing | Rules; LLM only for odd rooms | Text tokens | Templates per room type |
| Review | LLM critic, optional | Image tokens | 1 round, 768 px, smaller model |
| Bake | none | GPU minutes | Bake once per approved version |

Target: a fixed, known cost per house, so you can price the product.

## Phases

| Phase | Scope | Uses Claude Code for |
|---|---|---|
| **0. Now** | Fix mobile, connect Git deploys, add CI checks | Fixes |
| **1. Multi-house (doc 05, option B)** | You build houses with Claude Code as today; the app hosts many houses with logins | Building each house |
| **2. Faster internal pipeline (doc 03)** | Intake form, trace editor, furniture templates, rule checks, GPU bake | Only exceptions and review |
| **3. Self-serve beta** | Upload, intake, trace review, queue and workers, status page; you approve each house before release | Support and fixes |
| **4. SaaS** | Payments, plans and limits, change requests as versions, architect sharing | Product work |

Phases 1 and 2 can run in parallel. Phase 3 depends on phase 2, because self-serve only works once tracing and furnishing no longer need a person typing coordinates.

## Risks

| Risk | Mitigation |
|---|---|
| Hand-drawn or low-quality plans defeat the trace model | The trace editor always lets the user fix it; start with clean digital plans |
| Users treat the model as a construction drawing | Keep the "visualisation, not a construction document" notice and the human-check notes |
| Phone GPUs fail on large textures | Mobile tier, real-device test in CI, on-screen errors |
| Build cost per house too high | Cap critic rounds, bake on demand only, cache furniture assets |
| Privacy of house plans | Private storage, per-house access, delete on request |
