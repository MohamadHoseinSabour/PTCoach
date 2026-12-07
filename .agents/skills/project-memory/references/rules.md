# Project Memory — Rules and Formats

## The core rule

Chat history is not memory. Project files are the source of truth. A new session must be able to open the project folder alone and continue correctly.

## File responsibilities

| File | Holds | Update when |
| --- | --- | --- |
| `AGENTS.md` | Pointer to this skill, plus safety rules | Workflow or project-wide rule changes |
| `PROJECT_MEMORY.md` | Current purpose, status, stack, architecture, preferences, blockers | Purpose, scope, stack, architecture, API, database, service, environment, or preference changes |
| `DECISIONS.md` | Decisions and why, newest first | A decision is made, or an old decision changes |
| `TODO.md` | Current tasks and status | A task is added, started, completed, blocked, or reprioritised |
| `CHANGELOG.md` | Completed changes, newest first | A feature, fix, behaviour change, removal, deployment, or release finishes |
| `archive/` | Old log entries | `DECISIONS.md` or `CHANGELOG.md` grows past 200 lines |

## Size rules

- `PROJECT_MEMORY.md`: keep the top Summary to at most 10 lines. It is current state, not a log. If detail grows, summarise it and move old detail to `archive/`.
- `DECISIONS.md` and `CHANGELOG.md`: if either file passes 200 lines, run `pm_archive.py`. It keeps the newest entries and moves older entries, grouped by month, to `archive/`. It never deletes a file or an entry.
- `TODO.md`: done tasks stay only until they are recorded in `CHANGELOG.md`, then remove them from `TODO.md` so the active list stays short.

## Entry formats

### DECISIONS.md entry

Add directly under the header, newest first:

```markdown
## 2026-11-03 - Use SQLite for v1

- Decision: Use SQLite for v1, not PostgreSQL.
- Reason: Single-file, no server to run, enough for v1 data size.
- Alternatives: PostgreSQL (more setup, not needed yet), JSON files (no queries).
- Consequences: Migration to PostgreSQL is a v2 task if data grows past the plan.
```

### CHANGELOG.md entry

Add directly under the header, newest first:

```markdown
## 2026-11-03 - Login page

- Added: Email login page and session check.
- Fixed: Redirect loop after logout.
- Removed: Old demo login button.
```

### TODO.md format

```markdown
## In progress

- [ ] Build login page — owner: Sam, blocked by: API key decision

## Todo

- [ ] Write install guide

## Blocked

- [ ] Deploy to staging — blocked by: hosting choice

## Done (move to CHANGELOG, then remove)

- [x] Create project folder
```

Use plain task lines. Do not invent owners or dates. Leave a field blank or mark `Needs confirmation` if unknown.

## Git rules

- Commit memory files with code changes. A memory update without its code change, or a code change without its memory update, is incomplete.
- Before starting work, pull the latest project state so you do not overwrite another agent's memory update.
- If two agents edited the same file, resolve the conflict by keeping both entries, newest first, and tell the user. Never silently drop an entry.
- The skill folder itself can be committed to the project repo so the whole team gets the same skill. Memory files are per-project data and must not be copied from another project.

## Safety rules

- Never write secrets, passwords, API keys, tokens, or credentials in memory files. If a value is needed, write where it is stored (for example, "key in server config"), never the value.
- Never mark a task completed until it is verified — built, tested, or checked live, as the task requires.
- Never delete existing memory without a reason. Mark superseded records `Superseded` with a date and a pointer to the new record.
- If code, config, and memory disagree, tell the user and ask which one is correct. Do not silently fix memory to match code, or code to match memory.
- Uncertain facts go under `Needs confirmation` in `PROJECT_MEMORY.md`, and the agent asks the user. Do not guess.

## What not to record

- Every chat message, small edit, or routine check.
- Personal notes, user-level preferences, or secrets. Those belong elsewhere, not in project memory.
- Verbose history. If the next session does not need it to continue correctly, leave it out.
