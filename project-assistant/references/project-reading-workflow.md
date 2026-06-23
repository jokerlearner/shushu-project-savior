# 项目阅读工作流

Use this before writing any project learning note.

## Exploration Order

1. Inventory the project:
   - `rg --files`
   - package/manifests such as `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `pom.xml`
   - root docs such as `README`, `AGENTS.md`, `CLAUDE.md`, design docs
2. Identify entrypoints:
   - CLI commands, app bootstrap files, server startup, route registration, worker startup, agent registry
3. Find the user topic:
   - Search exact terms from the request.
   - Search synonyms and domain terms.
   - Search tests and docs for expected behavior.
4. Trace the mechanism:
   - caller -> dispatcher -> core abstraction -> state/data model -> side effects -> result
5. Check supporting evidence:
   - tests, fixtures, config defaults, error handling, permissions, logging, metrics, or docs
6. Stop reading when the question is answerable with evidence. Do not inventory the whole repo by habit.

## Evidence Map

Create a compact private map before writing:

- Key files and why they matter.
- Important symbols and responsibilities.
- Data or message flow.
- State transitions.
- Permission or failure boundaries.
- Tests or docs that confirm behavior.
- Unclear areas and whether they matter to the user's question.

## Question Tree

Turn the user request into answerable questions:

- What is the mechanism responsible for?
- What problem forced this design?
- What alternatives would a reader expect?
- How is the responsibility split?
- How does control/data move between parts?
- What protects the system from failure or misuse?
- What tradeoffs does this design create?
- What should the reader remember?

## Search Strategy

- Prefer `rg` and `rg --files`.
- Use manifests and docs to find vocabulary before searching blindly.
- Search for both names and behavior: `Agent`, `registry`, `dispatch`, `execute`, `loop`, `memory`, `compact`, `permission`, `tool`, `worker`, `subagent`.
- For JavaScript/TypeScript projects, also inspect exported symbols and route/command registries.
- For Python projects, inspect package entrypoints, `__init__.py`, CLI modules, and tests.
- For monorepos, identify the relevant package before reading deeply.

## Source Quoting

- Quote source only when it prevents ambiguity.
- Keep snippets short, usually under 15 lines.
- Do not paste generated files, vendored code, lockfiles, or large switch tables unless the table is the design.
- After quoting, explain the design meaning in prose.

## Writing From Evidence

- Reference files by path when helpful.
- Explain behavior at the subsystem level first, then descend into functions.
- If two files disagree, describe the conflict and which one is authoritative.
- If tests are missing, say that the mechanism is inferred from implementation rather than verified by tests.
