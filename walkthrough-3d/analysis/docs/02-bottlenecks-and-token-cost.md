# 02. Where the time, tokens and rework went

This reads the repo's own history (`docs/critic-log.md`, `docs/phase2-plan.md`, commit log) and ranks the costs. Token figures are estimates: the repo does not record real token usage. Ask for the Claude usage export (see `inbox/`) to replace the estimates with real numbers.

## 1. Critic rounds with images (largest token cost)

- 16 rounds, 158 images sent to fresh subagents.
- Image input to critics alone is about **180,000 tokens** (estimate: an image costs about width x height / 750 tokens; computed by `tools/collect_metrics.py`).
- The real figure is several times higher. The builder also opens each render to check it ("Do not claim a room fixed without a render you looked at"), each critic writes a long answer, and the builder then reads the critic log back.
- Round 1 failed 8 of 10 rooms. Many of the problems were things a rule could catch: furniture in a door swing, a chair against the bed foot, art too high, missing fans, cut-off camera framing.

**Rounds that bought nothing:** rounds 10 to 15 (exterior and site, 6 rounds) ended "no" on taste only, and an owner correction then removed the terrace room they had been judging. The log says so: "The earlier exterior critic rounds (10-15) judged the removed elements ... and are superseded".

## 2. Missing owner facts at the start (largest rework)

| Late fact | Cost |
|---|---|
| No room on the terrace | Upper room, external stair, landing, railings built, reviewed in 6 critic rounds, then removed |
| Basement block is a rainwater tank, not a bedroom | Decision deferred into phase 2 |
| Fridge position | A whole chunk (1) and two critic rounds (7, 8) |
| Basement and road levels (D2 to D5) | Taken as defaults, still unconfirmed |

Each would have been one line in an intake form.

## 3. Hand tracing and hand placement by the model

- `tools/plan_src.py` holds wall, door and window positions typed as **pixel coordinates** read off the image by Claude. `design_src.py` places 104 furniture pieces the same way.
- It is accurate (95.9% of the traced outline within 3 px), but it is slow, image-heavy and has to be redone for every house.
- A plan reader (computer vision) or a click-to-trace editor would do this in minutes (see doc 04).

## 4. Visual bugs found late

- Coincident faces render black in Cycles. It caused the black ground bands, fascia rectangles, the basement-stair "seam" (first dismissed as shading) and the armchair patch in round 16. It was found in chunk 4, after it had existed since phase 1.
- Lesson: every new class of bug becomes a check (`check_coplanar.py` now exists). The checks should run in CI on every build, not only when remembered.

## 5. Slow loops

| Loop | Time per pass |
|---|---|
| Light bake | about 10 min per mode on an M2, CPU (GPU crashed in restricted shells) |
| Room renders for critics | minutes per room at 48 to 64 samples |
| Full rebuild after a furniture move | plan build, path check, Blender build, renders |

The bake is only needed at the end, and the skill already says so. But any geometry change after the bake means a re-bake.

## 6. Delivery problems

- **Manual deploy, not linked to Git.** Merging PR #1 did not update the site. The fix had to be uploaded directly.
- **The mobile failure was not caught.** `tools/test_viewer.mjs` runs headless desktop Chrome at 390 px width. That checks the layout, not a real phone GPU. The live site fails on a OnePlus Nord CE2 Lite (Chrome, Android). On 2026-12-01 a build that shows the failing step on screen went live; the cause is still open.
- **Git LFS for textures.** Any Git-connected deploy needs LFS turned on, or the textures become 130-byte pointer files.

## Ranking

| Rank | Problem | Fix in doc 03 |
|---|---|---|
| 1 | Missing owner facts up front | Intake form and a sign-off gate before building |
| 2 | Critic rounds on images | Rule checks first, smaller images, cheaper model, 2-round cap on taste |
| 3 | Hand tracing and placement | Plan reader or trace editor, furniture templates |
| 4 | Late visual bugs | All checks in CI |
| 5 | Manual deploy, no real-device test | Git-connected deploy, real-phone test step |
| 6 | Slow bake | Cloud GPU bake, or bake only once at the end |
