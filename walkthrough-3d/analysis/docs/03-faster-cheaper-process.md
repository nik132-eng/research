# 03. A faster, more reliable, lower-token process

Goal: the next house takes hours, not weeks; Claude is used where judgement is needed and scripts do the rest.

## Principle: move work from the model to code

| Today (Claude does it) | Next (code does it, Claude reviews) |
|---|---|
| Reads pixel positions off the plan image | Plan reader or click-to-trace editor writes `plan.json`; Claude only fixes flagged items |
| Places 104 furniture pieces by hand | Room templates place furniture from room type and size; Claude adjusts exceptions |
| Critic subagents find door swings, tight gaps, missing fans | `check_rules.py` finds them in seconds with numbers |
| Re-reads long logs to know the state | One short `STATE.md` per house, updated each step |

## The new flow, per house

1. **Intake (no tokens).** A form: floors and levels, terrace use, rooms by name, fixed items (fridge, tank, car), style choice from the three presets, the exterior reference photo. This removes the rework in doc 02, section 2.
2. **Trace (low tokens).** Plan reader proposes walls, doors and windows (doc 04). A person checks the overlay and fixes mistakes by clicking. Claude only sees the overlay if something is ambiguous.
3. **Owner sign-off on the plan.** Show `overlay.png` and a top-down plan render. Nothing is built until the owner says yes. This is the cheapest point to catch mistakes.
4. **Furnish from templates.** `furnish.py` uses rules per room type ("bedroom: bed centred on the longest wall away from the door, 0.6 m clear on both sides"). Claude edits `design_src.py` only for the exceptions.
5. **Deterministic gates, all in one command** (`make check`): path width, door swing clear, coplanar faces, furniture inside rooms, headroom, lights per room, payload size. A failing gate stops the build. No critic sees a room until every gate passes.
6. **One critic round per room, cheaply.**
   - Send renders at 768 px on the long edge instead of 1080 (about half the image tokens).
   - One render per room, plus the plan crop, not two to four.
   - Use a smaller model (Sonnet or Haiku) for critics, and keep the larger model for build decisions.
   - Give the critic a fixed checklist and the fixed constraints ("window sizes are fixed by the plan") so it does not argue with the drawing.
   - **Cap taste rounds at 2.** After two "no" verdicts on style only, the owner decides. The repo reached the same conclusion, after 6 rounds.
7. **Bake once, on a GPU.** Freeze geometry, then run the bake on a rented GPU worker (minutes instead of 10+ per mode on a laptop CPU).
8. **Pack, test, deploy through CI.** On push to `main`: rebuild the viewer, run `test_viewer.mjs`, run a real-phone test (BrowserStack or a physical Android device), then deploy. No manual `vercel --prod`.

## Token savers inside Claude Code

- **Keep context small.** A `CLAUDE.md` with the rules and file map (under 100 lines), one skill per stage (`trace`, `furnish`, `check`, `critic`, `bake-deploy`), and `STATE.md` instead of re-reading `critic-log.md`.
- **Scripts print summaries, not dumps.** For example "3 failures: kitchen route 0.52 m at (7.8, 6.1)…", not 200 lines.
- **Never paste images the model does not need.** Only send renders that a check could not judge.
- **Subagents get narrow inputs.** Exact file names and one question, as the current skill already does.
- **Reuse the prompt prefix.** Keep the stable instructions at the top so they hit the prompt cache across rounds.
- **Batch fixes per room, not per critic line.** One rebuild per room, not one per problem.

## Reliability additions

| Add | Why |
|---|---|
| CI that runs all checks on every push | The coplanar bug lived from phase 1 to chunk 4 |
| Real-device smoke test | Desktop Chrome at 390 px did not catch the phone failure |
| Mobile asset tier (1024 px lightmaps, no evening set) | Low-end phones run out of GPU memory |
| On-screen error with the failing step | Already live since 2026-12-01; keep it |
| Versioned house bundles (`houses/<slug>/v3/`) | Roll back one house without touching others |

## Expected effect

These are estimates to test on the next house, not measurements.

| Area | Today | Target |
|---|---|---|
| Plan trace | Hours of image reading | Minutes plus a short review |
| Critic image tokens | about 180k for one house | under 30k (768 px, 1 render per room, 1 or 2 rounds) |
| Rework from late facts | 6 exterior rounds + a chunk | Near zero with intake and sign-off |
| Deploy | Manual, can drift from Git | Every push, tested |
