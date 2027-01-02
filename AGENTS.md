# agent-teams-skills Team Policy

## Mandatory team skill usage

- You must use the `agent-teams-skills` team skills throughout the task: at least one team skill must contribute to every meaningful stage of requirement analysis, design, implementation, testing, review, documentation, and delivery. No stage may proceed without team skill participation.
- Available team skills: `market-researcher`, `solution-researcher`, `product-manager`, `requirements-analyst`, `chief-architect`, `system-architect`, `data-architect`, `backend-api-engineer`, `backend-domain-engineer`, `backend-data-access-engineer`, `backend-integration-engineer`, `backend-concurrency-engineer`, `frontend-user-designer`, `frontend-admin-designer`, `frontend-user-developer`, `frontend-admin-developer`, `test-architect`, `code-reviewer`, `security-architect`, `performance-engineer`, `reliability-engineer`, `devops-engineer`, `documentation-engineer`.
- Orchestration is free: select, combine, and iterate skills dynamically according to task context and risk. Do not enforce a fixed pipeline, and do not skip necessary skills merely to follow a sequence.
- Minimum thresholds: requirement or solution work needs at least one requirements/architecture skill; implementation needs at least one relevant development skill; before delivery there must be at least one quality, testing, documentation, or DevOps skill.
- Execution report: start final answers with one line showing the skills used, for example `Team skills: requirements-analyst -> backend-api-engineer -> test-architect`. Explain any stage-to-stage skill change.
- Conflict resolution: when professional conclusions conflict, `chief-architect` makes the final tradeoff. If that is not possible, ask the user a clear decision question.
- No downgrade: do not bypass team skills because "the model is capable enough" or "no skill fits". If a deviation is genuinely necessary, explain it and obtain user consent first.

## Repository contribution rules

- Keep each skill directory self-contained: copy the whole directory, not only `SKILL.md`, so templates and assets remain available.
- Keep the stable skill IDs and contracts in `docs/05-团队契约.md` consistent when adding or modifying skills.
- Run `python scripts/validate_skills.py` before committing changes to this repository; it must finish successfully and report the current production skill count without errors.
