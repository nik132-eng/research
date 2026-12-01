# 01. How the current system works

Source: [`nik132-eng/walkthrough-3d`](https://github.com/nik132-eng/walkthrough-3d) at `main` (merge of PR #1, 2026-12-01).
The numbers come from `data/metrics.json`, produced by `tools/collect_metrics.py`.

## What it produces

One house as a browser walkthrough: walk through the ground floor, basement and plot, see it in day or evening light, switch finishes, measure, share a view. Live at https://walkthrough-3d.vercel.app.

## The pipeline, stage by stage

| # | Stage | Input | Code | Output | Who does the thinking |
|---|---|---|---|---|---|
| 1 | Trace the plan | `plan/floor-plan.png`, `basement-plan.png` | `tools/plan_src.py` (hand-typed pixel coordinates), `tools/build_plan.py` | `data/plan.json` (walls, doors, windows, rooms, stairs, columns in metres) + `docs/overlay.png` | Claude reads the image and types pixel coordinates |
| 2 | Interior design | plan | `tools/design_src.py` (104 furniture footprints, 78 lights, 3 finish styles) | furniture/lights in `plan.json` | Claude places every piece by hand |
| 3 | Path check | `plan.json` | `tools/check_paths.py`, `tools/audit_nav.mjs` | pass/fail at 0.68 m clear width | Script (deterministic) |
| 4 | Build 3D | `plan.json` | `blender/*.py` (bpy 5.0, about 2,650 lines) | Blender scene: shell, furniture, materials, procedural textures, trees | Script |
| 5 | Sun study | scene | `blender/lighting.py` | sun direction | Script (ray tests) |
| 6 | Room renders | scene | `blender/render_rooms.py` | JPG per camera | Script |
| 7 | Critic rounds | renders + plan crop + exterior reference | `tools/critic_pack.py`, fresh subagents | yes/no + 5 ranked problems per room | Claude subagents looking at images |
| 8 | Fix loop | critic claims | edit `design_src.py` / `furniture.py` / `shell.py`, back to step 1 | | Claude checks each claim against `plan.json`, then edits |
| 9 | Light bake | frozen scene | `blender/bake.py`, `denoise.py` | lightmaps per group, day + evening (about 10 min per mode on an M2) | Script |
| 10 | Pack | glb + lightmaps | `tools/pack_assets.mjs` | Draco glTF + KTX2, 13.8 MB | Script |
| 11 | Test | packed viewer | `tools/test_viewer.mjs` (23 checks at 390 px) | pass/fail | Script |
| 12 | Deploy | `viewer/` | Vercel CLI (`vercel --prod`) | live URL | Manual command |

The `finish-walkthrough` skill in `.claude/skills/` drives steps 8 to 12 one item at a time.

## Data contract

`data/plan.json` is the heart of the system. Every later stage reads only this file, never the image. That separation is the best design decision in the repo: it means the 3D build, viewer collision, path checks and critic plan crops all agree with each other.

Top-level keys: `meta, walls, headers, windows, doors, rooms, floor_slabs, roof_slabs, stairs, verandah, ext_stair, columns, basement, site, style, furniture, lights, views, collision`.

## Size of the work

| Measure | Value |
|---|---|
| Commits | 26, between 2026-11-14 and 2026-12-01 |
| Blender Python | 2,655 lines |
| Tools (Python + Node) | 1,510 lines |
| Viewer JS | 1,002 lines |
| Hand-authored coordinates (`plan_src.py` + `design_src.py`) | 548 lines |
| Docs | 782 lines |
| Critic rounds | 16 (24 "no" verdicts, 12 "yes") |
| Images sent to critics | 158 (18.4 MB) |
| Viewer payload | 13.8 MB (budget 30 MB) |

## What works well (keep these)

1. **One source of truth.** `plan.json` drives the geometry, the collision grid, the path check and the critic crops.
2. **Everything is code.** No downloaded models. A rebuild from the plan is repeatable.
3. **Deterministic gates catch real bugs.** `check_paths.py` and `audit_nav.mjs` caught blocked routes the critics missed (kitchen counter, fridge against the pier, lobby basin). `check_coplanar.py` turned a recurring visual bug (black patches) into a build failure.
4. **Claims are checked before acting.** The critic log shows many critic claims were wrong (ramp drop, window sizes, porch depth). Checking against `plan.json` stopped bad edits.
5. **Assumptions are written down.** `docs/assumptions.md` and `docs/human-check.md` keep the line between "visualisation" and "construction document" clear.
6. **Baked lighting gives good looks on a phone**, because the expensive light is computed once, offline.

## What it cannot do yet

- One house only: asset paths are hard-coded (`BASE = '/house/'`, `/basis/`, `/draco/` in `viewer/src/main.js`).
- No login or access control: the production URL is public.
- Each new house means repeating steps 1 to 12 with Claude, including hand tracing and hand furniture placement.
- Deploys are manual. The Vercel project is not connected to GitHub, so merging a PR does not update the site (found on 2026-12-01).
