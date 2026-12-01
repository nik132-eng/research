# 05. Lead synthesis and recommendation

Lead synthesis (fable-baton lead), written 2026-12-02 from research docs 01 to 04 and analysis docs 01 to 07. Facts point to the doc that sources them; everything under "Recommendation" is the lead's opinion.

## Answers in one line each

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Where did time, tokens and rework go? | Late owner facts (terrace room built then removed), 16 critic rounds on 158 images (~180k image tokens, estimate), hand-typed pixel coordinates, manual deploys | analysis 02 |
| 2 | Faster, cheaper, more reliable? | Intake form + owner sign-off, rule checks before any critic, one cheap critic round at 768 px with a 2-round taste cap, CI deploys, real-phone test | analysis 03 |
| 3 | Many houses, each with a link and login? | Next.js + PostgreSQL/Prisma + private storage, `/h/<slug>`, access checked on every asset request (Option B) | analysis 05 |
| 4 | SaaS shape? | Upload → intake → trace review → queued Docker workers (trace, build, bake, pack) → private link | analysis 06 |
| 5 | What to take from the Instagram prompts? | The "wait for my OK" gate, a text map, measurable furnishing rules (as code), a 30-second auto Tour, and a single-page three.js preview for sign-off; not real-time lighting or a single HTML file as the client deliverable | research 01 |
| 6 | Market gap? | Three groups: DIY editors where the user traces (Cedreo, HomeByMe, Floorplanner), AI converters (RoomSketcher, Planner 5D, Maket, Coohom; speeds are vendor claims), and human services (IndiaCADworks 12–24 h; IndiaMART vendors ₹3–3,000 per sq ft). Maket rearranges furniture via prompts. Floorplanner's Spaceplanner link lets a visitor add, move and remove furniture (developer docs; Level 3, public project); Planner 5D and Matterport shares are view-only by default; others not stated | research 02 + addendum |
| 7 | Client-movable furniture? | TransformControls with snapping (touch needs a device test); footprint (box) checks instead of physics (lead's reasoning; boxes can be looser than the object when rotated); soft shadows for moved pieces are still open (contact-shadow plane is the candidate); layout saved as small JSON on the server | research 03 |
| 8 | Open-source reuse? | MIT editors are safe to reuse (blueprint3d-modern, pascalorg/editor, openPlan3D); three of six plan-recognition projects are non-commercial (CubiCasa5k code and data, MitUNet and Raster2Seq weights), so retrain or use FloorplanTransformation (MIT, old stack). Repos with no license grant no reuse right | research 04 |

## Positioning (recommendation)

**"A professional walkthrough link of your plan, on your phone, done for you, where you can try your own furniture layout."** (Turnaround target "hours, not weeks" from analysis 03 is a goal, not yet measured.)

Why this gap (from research 02):
- DIY editors (Cedreo, HomeByMe, Floorplanner) make the user trace and build; reviewers report heavy browser load for some tools (Planner 5D, Coohom).
- AI converters (RoomSketcher, Planner 5D, Maket, Coohom) claim fast conversion; output is an editable project for the account owner. Maket rearranges furniture via prompts.
- Indian service vendors are human-built (IndiaCADworks 12–24 h; IndiaMART vendors ₹3–3,000 per sq ft).

Our edge is baked lighting that looks professional with a phone-first viewer (analysis 01; the Nord CE2 Lite failure was being fixed on 2026-12-01 and needs a device reconfirmation, HANDOFF M0), plus per-house access control once the multi-house app exists (analysis 05; today the live URL is public, and any viewer can still save the files their browser downloads). Movable furniture on a shared link is not unique (Floorplanner Spaceplanner, 02 addendum), so the differentiator is the combination: done-for-you build + baked professional look + private per-client link + phone-first + furniture moves with layout rules (doors and walkways stay clear). No competitor found markets this to homebuyers.

## Recommended order of work

| Step | What | Why first | Depends on |
|---|---|---|---|
| 0 | Fix the Nord CE2 Lite failure; connect Vercel to GitHub (with LFS); all checks in CI | The product does not work on the target phone today | Error line from the device (analysis 07, Q6) |
| 1 | Multi-house app, Option B | Unblocks selling to more than one client; base of the SaaS | Step 0 |
| 2 | Intake form + owner sign-off gate + `check_rules.py` + one cheap critic round | Removes the largest rework and token costs | none (parallel with 1) |
| 3 | Click-to-trace editor with OpenCV snapping; `furnish.py` room templates | Removes hand-typed coordinates, the step that stops a second house from being fast | Step 2 |
| 4 | Movable furniture v1 (below) | The market differentiator | Step 1 (layouts need per-house storage) |
| 5 | Auto Tour (30 s) and a three.js fast preview for sign-off | Cheap "wow" and a faster sign-off loop | Step 3 for the preview |
| 6 | Self-serve upload and workers (SaaS phase 3), GPU bake worker | Only once steps 2–3 make tracing and furnishing low-touch | Steps 1–3 |

Also recommended in analysis 03/04 and kept: a mobile asset tier (1024 px lightmaps) if the phone check in step 0 shows memory trouble. The owner scoped steps 0–5 for now (HANDOFF.md).

## Movable furniture v1 (recommendation)

- Only furniture marked movable in `plan.json`; walls, fixed kitchen and bathroom stay fixed.
- Tap a piece → TransformControls, translate on the floor (X/Z) and rotate around Y only, snap 5 cm and 15°.
- Block a drop when the footprint box overlaps a wall, door swing or another piece, using the same rules as `check_paths.py` (0.68 m path).
- Moved piece: lose its baked shadow, add a blurred contact-shadow plane rendered once per drop; leave lightmaps untouched.
- Save `[{ id, x, z, rotationY }]` per user per house via the app API; "Reset to designer layout" button.
- Gate: test on the Nord CE2 Lite before release (research 03, open question 1).

## Reuse (recommendation)

- Borrow interaction ideas and code (MIT, keep notices) from **blueprint3d-modern** (three.js r181, Next.js 15, drag from catalogue) for the editor and from **pascalorg/editor** for spatial checks. Do not adopt either wholesale: our viewer is mobile-tuned and baked.
- Do not use CubiCasa5k (code and data CC BY-NC) or MitUNet and Raster2Seq weights (CC BY-NC) in the paid product. Avoid GPL code (DeepFloorplan, Sweet Home 3D) in the closed app. Do not copy repos with no license (for example threejs-3d-room-designer).
- For plan recognition, start with OpenCV snapping in the trace editor; collect corrected traces as our own labelled data; train later.

## Pricing hint (recommendation, to validate)

Competitor reference points (research 02, dated 2026-12-01/02): RoomSketcher Pro $12–24/mo, Maket about $20/mo, Cedreo Personal $139 one-time, Planner 5D Premium ₹425/mo, Coohom Pro ₹2,890/mo, India services ₹3–3,000 per sq ft. A per-house price for a finished, hosted walkthrough fits between DIY subscriptions and human services. Set the number only after real per-house cost is measured (analysis 07, inbox).

## Still open

1. Real token and cost numbers (Claude usage export into `analysis/inbox/`).
2. Nord CE2 Lite: owner reports no error shown (2026-12-02); full load still to be confirmed on the device (HANDOFF M0).
3. Decided 2026-12-02: Option B, Vercel + Neon + Blob, scope M0–M6 (HANDOFF.md). Still open: custom domain, who builds the next house.
4. Device test of TransformControls touch drag; soft shadows for moved pieces without re-baking; whether a footprint check is enough (research 03).
5. Still missing (02 addendum): Matterport, HomeByMe and Floorplanner subscription prices; RoomSketcher, Coohom, Cedreo, HomeByMe, Maket shared-link furniture rights.
6. Exterior and site (chunks 4 and 5): accept as built or list changes (analysis 07).
