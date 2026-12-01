# 01. Review of the six Instagram prompts

Source: six slides found on Instagram, saved in `../sources/instagram-prompts/prompt-1.jpg` to `prompt-6.jpg`. The text is transcribed below in short form; see the images for the full wording.

| # | Slide title | What the prompt asks for |
|---|---|---|
| 1 | Turn a photo of a plan into numbers | List every room with size (sq ft and m), doors, windows, connections, total area, ceiling height and unclear points; draw a text top-down map; wait for OK before building |
| 2 | Build the home as a 3D model | One HTML file, three.js from a CDN, everything drawn in code, exact room sizes, 9 ft walls, gaps for doors and windows, dollhouse view with the roof cut away, mouse rotate and zoom |
| 3 | Furnish every room | Warm Scandinavian style, named pieces per room, simple shapes at real sizes, at least 3 ft walking space, never block a door or window |
| 4 | Make it look like a photo | Oak floors, white walls, green cabinets, linen curtains, warm daylight with soft shadows, evening lamps, small details, view from above then inside, 60 fps on a normal laptop |
| 5 | Let buyers walk inside | Walk button at eye level, arrow keys and mouse look, wall collision, 30-second Tour button through every room with the room name shown |
| 6 | Show 3 styles with one click | Scandinavian, Modern Luxury, Family Friendly; change colours, materials, furniture shapes and light with a fade; keep room sizes; show the style name |

## How it compares with walkthrough-3d

| Step | Instagram prompts | walkthrough-3d today | Verdict |
|---|---|---|---|
| 1. Read the plan | One chat answer, text map, owner OK | Pixel-traced `plan.json`, 95.9% overlay match, owner decisions logged | **Take the "wait for my OK" gate and the text map.** It is the cheap sign-off our pipeline lacked (doc 02, rework). Keep our traced data for accuracy. |
| 2. Build 3D | Single HTML, real-time, CDN | Blender build, baked light, Vite viewer | Theirs is minutes, ours is hours. **Use theirs as a fast preview** right after step 1; keep Blender for the final quality. |
| 3. Furnish | One prompt, rules in words | 104 hand-placed pieces + path checks | **Their rules (3 ft clearance, never block a door) are exactly what our scripts check.** Put them in `furnish.py` as code, not in a prompt. |
| 4. Photo look | Real-time lights and shadows, 60 fps on a laptop | Baked lightmaps | Real-time soft shadows are the main reason such pages stutter or fail on budget phones. **Keep baking** for the client link; a laptop target is the wrong target for Indian clients on mid-range Android. |
| 5. Walk inside | Arrow keys, mouse, Tour button | Tap to walk, drag to look, pinch, minimap, room chips | Ours is already better on phones. **Add their 30-second auto Tour**: it is the best "wow" for a client who will not learn controls. |
| 6. Three styles | Swap colours, materials, furniture, light | Three finish presets swap colours and floor | **Add style-specific furniture sets** later; lighting changes per style need extra bakes, so swap colour and material only at first. |

## What the prompts get right

- A human checkpoint before any building.
- Measurable constraints in the prompt (3 ft clearance, 9 ft walls, 30-second tour, 60 fps).
- Everything in code, no downloaded assets (same as our repo).
- Thinking about what the buyer sees first (top view, then inside, then tour).

## Where they fall short for a paid product

| Gap | Why it matters | Our answer |
|---|---|---|
| Measurements read by a chat model from one photo | Room sizes drift; no overlay to prove the trace | Trace data + overlay image + owner sign-off |
| Single HTML file | Fine for a demo, hard to version, secure or share per client | Multi-house app with per-house login (analysis doc 05) |
| Real-time lighting at "60 fps on a laptop" | Phones are the clients' main device | Baked light, mobile asset tier, real-device test |
| Each step is a fresh prompt on the whole file | Token cost grows with the file; edits break earlier work | Data file + scripts; the model edits data, not the whole scene |
| No checks | Nothing verifies "never block a door" | Path and clearance checks as code |
| No movable furniture | Clients want to try their own layouts | See research doc 03 and 05 |

## Usable prompt kit (ours, adapted)

These keep the good ideas and fit our pipeline. They assume `plan.json` exists.

1. **Plan read and sign-off:** "From `plan.json` list every room with size in sq ft and m, doors, windows and which rooms connect, total area and every assumption. Draw a text top-down map. Stop and wait for my OK."
2. **Fast preview:** "Build a single-page three.js preview from `plan.json`: walls 2.7 m (or as given), openings for doors and windows, dollhouse view with the roof cut away, touch rotate and zoom. No lighting bake. Must open on a mid-range Android phone."
3. **Furnish by rules:** "Run `furnish.py` for each room. Report any room where a rule fails (0.9 m clear walkway, door swing clear, window not blocked). Change only the failing rooms."
4. **Tour:** "Add a Tour button: a 30-second camera path through the rooms in `views` order from the main door, room name at the bottom, any tap stops it."
