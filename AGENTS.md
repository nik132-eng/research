# AGENTS.md

Instructions for any AI coding agent (Claude Code, Codex / ChatGPT, Antigravity / Gemini, Cursor, others) working in this repo.

## What this repo is

Research notes, one folder per project. Not product code. The only project is `walkthrough-3d/`: research for the product repo [`nik132-eng/walkthrough-3d`](https://github.com/nik132-eng/walkthrough-3d) (floor plan → 3D walkthrough on a phone).

## If you were asked to build or continue the product

Read [`walkthrough-3d/HANDOFF.md`](walkthrough-3d/HANDOFF.md) and follow it. It has the owner's decisions, milestones M0–M6 with acceptance tests, the rules, and when to ask the owner. Do not re-research what it already decides.

## If you were asked to do more research

Follow [`PLAYBOOK.md`](PLAYBOOK.md):
- One numbered file per topic in `<project>/research/`; the lead synthesis is the last numbered file.
- Every fact carries a link; prices and product features carry a date; opinions are marked as the lead's recommendation.
- Write "not stated" when a source does not say; never fill gaps from memory.
- A separate check (a second agent or pass) compares the synthesis with the reports before commit.

## Map

| Path | Contents |
|---|---|
| `walkthrough-3d/README.md` | Questions 1–9 and where each is answered |
| `walkthrough-3d/HANDOFF.md` | Build plan for the implementing agent |
| `walkthrough-3d/research/05-recommendation.md` | Lead synthesis and order of work |
| `walkthrough-3d/research/01-04, 06` | Source reports (prompts, market, furniture tech, open source, skills) |
| `walkthrough-3d/analysis/docs/01-07` | Current system, costs, process, tech options, multi-house access, SaaS roadmap, open questions |
| `walkthrough-3d/analysis/inbox/` | Owner drops new material here |

## Rules

- No passwords, API keys or client personal data in this repo.
- Commit with a message that names what was answered or changed. Do not rewrite history.
