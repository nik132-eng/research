# Research playbook (fable-baton)

Each research project in this repo is run with the [fable-baton](https://github.com/realgarit/fable-baton) roles. The lead model keeps the judgement; cheaper agents do the labour. The tiers below name Claude models; with another vendor use its equivalent (top model as lead, mid tier as executor, small fast model as scout and verifier). Without subagents, one agent plays each role in turn.

| Role | Model tier | Does | Never does |
|---|---|---|---|
| Lead (orchestrator) | top model of the session | Frames the questions, reads the scout reports, makes the recommendation, writes the synthesis | Bulk searching and file reading |
| `scout` | Haiku | Web and repo discovery; returns facts with URLs, "not stated" when unknown | Recommendations |
| `executor` | Sonnet | Scoped builds: prototypes, scripts, file edits from a clear spec | Product or architecture calls |
| `architect` | Opus | Hard design problems, security-sensitive parts, review of executor work | Routine edits |
| `verifier` | Haiku | Checks the result against the plan: links resolve, claims match sources, nothing missing | Fixing things |

## Steps for a research project

1. Create `<project>/` with `README.md` stating the questions.
2. Put raw inputs (screenshots, exports, plans) in `<project>/sources/`.
3. Lead splits the questions into independent scout tasks (2 to 4 in parallel, one topic each, word limits, URLs required).
4. Scout reports go into `<project>/research/` as numbered files, kept close to what the scout returned.
5. Lead writes the synthesis and recommendation as the last numbered file.
6. Verifier checks the synthesis against the scout reports and sources; fixes are made by the lead.
7. Commit with a message that names the questions answered.

## Rules

- Facts carry a link. Opinions are marked as the lead's recommendation.
- Prices and product features are dated: they change.
- No passwords, keys or client personal data in this repo.
