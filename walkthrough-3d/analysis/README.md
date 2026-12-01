# walkthrough-3d analysis

An analysis of [`nik132-eng/walkthrough-3d`](https://github.com/nik132-eng/walkthrough-3d), the plan-to-3D house walkthrough built with Claude Code, and a plan for where it goes next.

## Summary

- **What works:** one data file (`plan.json`) drives everything; all geometry is code; deterministic checks (paths, navigation, coplanar faces) caught real bugs; assumptions are written down.
- **Where the cost went:** 16 critic rounds on 158 images (about 180k image tokens before any text), six exterior rounds judging a terrace room that the owner then removed, and hand-typed pixel coordinates for every wall and furniture piece.
- **Fastest wins:** an intake form and owner sign-off before building; rule checks before any critic; smaller critic images, one round, a cheaper model, and a 2-round cap on taste; a trace editor instead of typed coordinates; deploys from Git with a real-phone test.
- **Many houses with logins:** a Next.js app with PostgreSQL, private storage and per-house access, each house at `/h/<slug>`; small change to the viewer.
- **SaaS later:** upload, intake, trace review, queued Docker workers (trace, build, bake, pack), private link.

## Documents

| # | Document | Question it answers |
|---|---|---|
| 01 | [Current system](docs/01-current-system.md) | How does the pipeline work today? |
| 02 | [Bottlenecks and token cost](docs/02-bottlenecks-and-token-cost.md) | Where did the time, tokens and rework go? |
| 03 | [Faster, cheaper process](docs/03-faster-cheaper-process.md) | How do we build the next house faster and more reliably? |
| 04 | [Technology options](docs/04-technology-options.md) | What other technologies could we use? |
| 05 | [Multi-house access](docs/05-multi-house-access.md) | How do many houses, each with its own link and login, live in one app? |
| 06 | [SaaS roadmap](docs/06-saas-roadmap.md) | What does the eventual product look like, in which phases? |
| 07 | [Open questions](docs/07-open-questions.md) | What do we need to decide or collect next? |

## Re-run the numbers

```bash
git clone https://github.com/nik132-eng/walkthrough-3d ../walkthrough-3d
pip install pillow
python3 tools/collect_metrics.py ../walkthrough-3d > data/metrics.json
```

## Next input

More Claude material (usage exports, session summaries, skills) goes in [`inbox/`](inbox/README.md).
