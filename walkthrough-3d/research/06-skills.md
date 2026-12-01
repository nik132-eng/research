# 06. Where to find Claude Code skills, and which fit this project

Scout report (fable-baton `scout`), gathered 2026-12-02. Star counts are as displayed on one fetch and change; last-commit dates were not shown. Skills steer agent behaviour: read each `SKILL.md` before installing. The lead's pick is in [HANDOFF.md](../HANDOFF.md) section 6.

## 1. Where skills are published

| Source | URL | Install | Stats / license |
|---|---|---|---|
| Anthropic skills | https://github.com/anthropics/skills | `/plugin marketplace add anthropics/skills`, then `/plugin install example-skills@anthropic-agent-skills` (or `document-skills@...`) | 203.2k stars; Apache 2.0 per README (document-skill license reported inconsistently, see gaps) |
| Official marketplace | https://github.com/anthropics/claude-plugins-official | Added automatically; `/plugin install <name>@claude-plugins-official` | 48.9k stars; Apache-2.0 |
| Community marketplace | https://github.com/anthropics/claude-plugins-community | `/plugin marketplace add anthropics/claude-plugins-community` | Not fetched |
| Vercel agent-skills | https://github.com/vercel-labs/agent-skills | `npx skills add vercel-labs/agent-skills --skill <name>` | 35.3k stars; MIT |
| skills CLI | https://github.com/vercel-labs/skills | `npx skills add <owner/repo>`; `npx skills find <query>` | 41.6k stars; MIT |
| skills.sh directory | https://skills.sh | `npx skills add <owner/repo>` | Run by Vercel |
| awesome-claude-code | https://github.com/hesreallyhim/awesome-claude-code | Curated list | 59.2k stars; license not stated |
| awesome-claude-skills | https://github.com/ComposioHQ/awesome-claude-skills | Curated list | 80.8k stars; Apache-2.0 |

Third-party marketplaces are not reviewed by Anthropic ([docs](https://code.claude.com/docs/en/plugins/anthropic-marketplaces)).

## 2. Skills relevant to walkthrough-3d

| Topic | Name | Repo | Install | Notes |
|---|---|---|---|---|
| three.js | threejs-skills | https://github.com/cloudai-x/threejs-skills | `npx skills add cloudai-x/threejs-skills` | 13 skills; 4.6k stars; MIT |
| three.js | threejs-webgl | https://github.com/freshtechbro/claudedesignskills | `/plugin marketplace add freshtechbro/claudedesignskills`, `/plugin install threejs-webgl` | 1.5k stars; MIT; content not opened |
| React | vercel-react-best-practices | vercel-labs/agent-skills | `npx skills add vercel-labs/agent-skills --skill vercel-react-best-practices` | "40+ rules" ([Vercel docs](https://vercel.com/docs/agent-resources/skills)) |
| Next.js | next-dev-loop and others | https://github.com/vercel/next.js | `npx skills add vercel/next.js --skill <name>` | Listed in Vercel docs; repo not opened. `next-best-practices` is no longer a skill ([next-skills](https://github.com/vercel-labs/next-skills)) |
| Vercel deploy | deploy-to-vercel | vercel-labs/agent-skills | `npx skills add vercel-labs/agent-skills --skill deploy-to-vercel` | Git push, CLI or temporary deploy |
| Prisma / Postgres | prisma/skills | https://github.com/prisma/skills | `npx skills add prisma/skills` | 9 skills, ORM v7; 80 stars; MIT |
| Browser tests | webapp-testing (Anthropic) | https://github.com/anthropics/skills/tree/main/skills/webapp-testing | via anthropics/skills | Playwright-based |
| Browser tests | playwright-skill | https://github.com/lackeyjb/playwright-skill | `/plugin marketplace add lackeyjb/playwright-skill`, `/plugin install playwright-skill@playwright-skill` | 3.3k stars; MIT |
| Design | frontend-design (Anthropic) | https://github.com/anthropics/skills/tree/main/skills/frontend-design | via anthropics/skills | Visual design guidance |
| Blender | blender-developer-tools | https://github.com/TMHSDigital/Blender-Developer-Tools | `/plugin marketplace add TMHSDigital/Blender-Developer-Tools@plugin-dist`, then install | 22 stars; skills CC BY-NC-ND 4.0 |
| Security | claude-code-security-review | https://github.com/anthropics/claude-code-security-review | `/security-review` in Claude Code, or GitHub Action | 7.2k stars; MIT; "not hardened against prompt injection" |
| Security | Trail of Bits skills | https://github.com/trailofbits/skills | `/plugin marketplace add trailofbits/skills` | 47 plugins; 8.6k stars; CC-BY-SA-4.0 |
| Security | security-guidance | claude-plugins-official | `/plugin install security-guidance@claude-plugins-official` | Contents not opened |
| Workflow | superpowers | https://github.com/obra/superpowers | `/plugin install superpowers@claude-plugins-official` | TDD, systematic debugging, verification among 15 skills; MIT |
| Workflow | mattpocock/skills | https://github.com/mattpocock/skills | `claude plugin install mattpocock-skills@claude-plugins-official` | `tdd`, `diagnosing-bugs` among 27; MIT |
| CI review | claude-code-action | https://github.com/anthropics/claude-code-action | `/install-github-app` ([docs](https://code.claude.com/docs/en/github-actions)) | `anthropics/claude-code-action@v1`; MIT |

## 3. Anthropic guidance on skills

- No recommended number of skills. Every installed skill's listing costs context on every turn; `/skill-doctor` shows the cost ([docs](https://code.claude.com/docs/en/skills)).
- Claude Code truncates `description` + `when_to_use` at 1,536 characters. API guidance: description ≤ 1,024 characters, SKILL.md under 500 lines, test on Haiku, Sonnet and Opus, at least three evaluations ([best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

## Gaps

- Document-skill license: README says Apache 2.0, a secondary summary says source-available; pdf/pptx/xlsx license files not opened.
- Not fetched: vercel/next.js skill stats, community marketplace contents, most SKILL.md files.
- Failed: kndoshn/threejs-skill-plugin (404); the Claude skills blog post (redirect not followed).
