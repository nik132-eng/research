# 07. Open questions and inputs needed

## For you (decisions)

1. **Multi-house now:** option A (quick shared password per house) or option B (proper accounts)? See doc 05.
2. **Domain:** keep `walkthrough-3d.vercel.app`, or a custom domain (for example `homes.<yourdomain>`)?
3. **Hosting base:** Vercel + Vercel Blob, or your AWS (S3, RDS, ECS) where you already work?
4. **Who builds the next house:** you with Claude Code (phase 1), or do we first build the faster pipeline (phase 2)?
5. **Exterior and site (chunks 4 and 5 in walkthrough-3d):** accept as built, or list the changes?
6. **Mobile:** send the full error line from the Nord CE2 Lite so the remaining phone failure can be fixed.

## Inputs to improve this analysis

The token figures in doc 02 are estimates from the repo. Real numbers would come from:

- The Claude usage or cost export for the walkthrough-3d sessions.
- Claude Code session transcripts or summaries (what was asked, how many turns, what was redone).
- Any Claude Projects, skills or prompts you used for this work.

Put them in `inbox/` (see `inbox/README.md`). The next pass will replace the estimates and add a per-stage cost table.
