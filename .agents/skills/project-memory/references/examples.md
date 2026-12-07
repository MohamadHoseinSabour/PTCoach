# Project Memory — Worked Example

Project: a small shop app called My Shop. Two sessions, same folder.

## Session 1 — start

The project folder has no memory files yet. The agent runs `pm_init.py`, then fills in:

`PROJECT_MEMORY.md` (short version):

```markdown
# Project Memory

## Summary

- Purpose: Small shop app: browse products, cart, checkout.
- Current status: v0.1 in progress, login done, product list in progress.
- Tech stack: Next.js, PostgreSQL, Tailwind.
- Architecture: Web app only, single database, no mobile app yet.
- Known blockers: Hosting choice not decided yet.

## Current state

- Done: Project setup, login page.
- In progress: Product list page.
- Remaining: Cart, checkout, deploy.

## Architecture

- Frontend: Next.js pages for shop, product, cart, checkout.
- Backend: API routes in the same app, PostgreSQL for products and orders.

## Preferences and conventions

- Responsive by default: phone and PC, single build.
- English UI, simple wording.

## Known issues and blockers

- Hosting choice: Needs confirmation.

## Needs confirmation

- Hosting platform: user to choose.
```

During session 1, the user chooses SQLite instead of PostgreSQL for v1 to keep setup simple. The agent records it at once:

`DECISIONS.md`:

```markdown
## 2026-11-03 - Use SQLite for v1

- Decision: Use SQLite for v1, not PostgreSQL.
- Reason: Single-file, no server to run, enough for v1 data size.
- Alternatives: PostgreSQL (more setup, not needed yet).
- Consequences: Migration to PostgreSQL is a v2 task if data grows.
```

`TODO.md` is updated: product list moves to In progress, cart stays in Todo. At session end, the agent runs `pm_check.py` (pass), then gives a short summary: Completed, Changed, Decisions, Remaining, Next step, Memory files updated.

## Session 2 — a new chat, same folder

A new chat starts. No chat history is available. The agent reads the 4 memory files, or runs `pm_status.py`, and learns in seconds: purpose, v0.1 status, SQLite decision and why, product list in progress, hosting still undecided.

The agent does not ask the user to repeat the database decision. It asks only about the open item: hosting choice. It finishes the product list, moves that task to Done, adds a `CHANGELOG.md` entry, and updates `PROJECT_MEMORY.md` status to "product list done, cart in progress".

That is the whole point: the second session continues from files, not from memory of the first chat.
