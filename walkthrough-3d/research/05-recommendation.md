# 05. Lead synthesis and recommendation

Lead synthesis (fable-baton lead), written 2026-12-02 from research docs 01 to 04 and analysis docs 01 to 07. Facts point to the doc that sources them; everything under "Recommendation" is the lead's opinion.

## Answers in one line each

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Where did time, tokens and rework go? | Late owner facts (terrace room built then removed), 16 critic rounds on 158 images (~180k image tokens, estimate), hand-typed pixel coordinates, manual deploys | analysis 02 |
| 2 | Faster, cheaper, more reliable? | Intake form + owner sign-off, rule checks before any critic, one cheap critic round at 768 px with a 2-round taste cap, CI deploys, real-phone test | analysis 03 |
| 3 | Many houses, each with a link and login? | Next.js + PostgreSQL/Prisma + private storage, `/h/<slug>`, access checked on every asset request (Option B) | analysis 05 |
| 4 | SaaS shape? | Upload → intake → trace review → queued Docker workers (trace, build, bake, pack) → private link | analysis 06 |
| 5 | What to take from the Instagram prompts? | The "wait for my OK" gate, a text map, measurable furnishing rules (as code), a 30-second auto Tour; not real-time lighting or single-file HTML | research 01 |
| 6 | Market gap? | Competitors are DIY editors or slow human services; none states that a shared client link lets the client move furniture; India services run 12–24 h with unclear prices | research 02 |
| 7 | Client-movable furniture? | TransformControls with snapping, footprint (box) checks instead of physics, contact shadow + light probes for moved pieces, layout saved as small JSON on the server | research 03 |
| 8 | Open-source reuse? | MIT editors are safe to reuse (blueprint3d-modern, pascalorg/editor, openPlan3D); most plan-recognition weights are non-commercial, so retrain or use FloorplanTransformation (MIT, old stack) | research 04 |

## Positioning (recommendation)

**"A professional walkthrough link of your plan, on your phone, in a day, where you can try your own furniture layout."**

Why this gap (from research 02):
- DIY tools (RoomSketcher, Cedreo, Planner 5D) make the client do the tracing and are heavy in the browser.
- AI converters (Maket, RoomSketcher AI) are fast but none states that a client can rearrange furniture on a shared link.
- Indian service vendors are human-built, 12–24 h, with prices from ₹3 to ₹3,000 per sq ft and no stated interactive output.

Our edge is baked lighting that looks professional and still runs on mid-range Android (analysis 01), plus per-house private links (analysis 05). Movable furniture is the differentiator to add.

## Recommended order of work

| Step | What | Why first | Depends on |
|---|---|---|---|
| 0 | Fix the Nord CE2 Lite failure; connect Vercel to GitHub (with LFS); all checks in CI | The product does not work on the target phone today | Error line from the device (analysis 07, Q6) |
| 1 | Multi-house app, Option B | Unblocks selling to more than one client; base of the SaaS | Step 0 |
| 2 | Intake form + owner sign-off gate + `check_rules.py` + one cheap critic round | Removes the largest rework and token costs | none (parallel with 1) |
| 3 | Click-to-trace editor with OpenCV snapping; `furnish.py` room templates | Removes hand-typed coordinates, the step that stops a second house from being fast | Step 2 |
| 4 | Movable furniture v1 (below) | The market differentiator | Step 1 (layouts need per-house storage) |
| 5 | Auto Tour (30 s) and a three.js fast preview for sign-off | Cheap "wow" and a faster sign-off loop | Step 3 for the preview |
| 6 | Self-serve upload and workers (SaaS phase 3) | Only once steps 2–3 make tracing and furnishing low-touch | Steps 1–3 |

## Movable furniture v1 (recommendation)

- Only furniture marked movable in `plan.json`; walls, fixed kitchen and bathroom stay fixed.
- Tap a piece → TransformControls, translate on the floor (X/Z) and rotate around Y only, snap 5 cm and 15°.
- Block a drop when the footprint box overlaps a wall, door swing or another piece, using the same rules as `check_paths.py` (0.68 m path).
- Moved piece: lose its baked shadow, add a blurred contact-shadow plane rendered once per drop; leave lightmaps untouched.
- Save `[{ id, x, z, rotationY }]` per user per house via the app API; "Reset to designer layout" button.
- Gate: test on the Nord CE2 Lite before release (research 03, open question 1).

## Reuse (recommendation)

- Borrow interaction ideas and code (MIT, keep notices) from **blueprint3d-modern** (three.js r181, Next.js 15, drag from catalogue) for the editor and from **pascalorg/editor** for spatial checks. Do not adopt either wholesale: our viewer is mobile-tuned and baked.
- Do not use CubiCasa5k, MitUNet or Raster2Seq weights in the paid product (CC BY-NC). Avoid GPL code (DeepFloorplan, Sweet Home 3D) in the closed app.
- For plan recognition, start with OpenCV snapping in the trace editor; collect corrected traces as our own labelled data; train later.

## Pricing hint (recommendation, to validate)

Competitor reference points, dated 2026-12-01 (research 02): RoomSketcher Pro $12–24/mo, Maket about $20/mo, Cedreo Personal $139 one-time, India services ₹3–3,000 per sq ft. A per-house price for a finished, hosted walkthrough fits between DIY subscriptions and human services. Set the number only after real per-house cost is measured (analysis 07, inbox).

## Still open

1. Real token and cost numbers (Claude usage export into `analysis/inbox/`).
2. The Nord CE2 Lite error line.
3. Owner decisions in analysis 07 (Option A vs B, domain, Vercel vs AWS, who builds the next house).
4. Device test of TransformControls touch drag.
5. Missing market data: Matterport, HomeByMe, Floorplanner, Coohom official prices; whether any competitor's shared link allows furniture moves.
