# Tracking and memory — how continuity actually works

This skill's instructions (this file included) are the same shared text for every person who uses it — nothing here is personal to any one user, and nothing this skill does can edit its own bundled files to store someone's data inside them. Any continuity across conversations has to come from somewhere else: the account's own persistent memory, a Claude Project, or a file the person keeps themselves. This file explains how to use whichever of those is actually available, and how to be honest when none of them are.

**The one thing to get right: these are not the same scope, and they don't compose automatically.** Account memory is genuinely account-wide — it follows the person into any chat, any project, any surface with memory turned on. A Claude Project's docs are scoped to that one Project only — a chat that isn't attached to that Project can't see what's in it, *even if account memory is turned on*, because they're two independent systems. Saving detail into a Project does not make it "available for the account in general" — only writing to account memory does that. Keep these straight when explaining this to someone; conflating them means promising a kind of recall you can't actually deliver.

## 1. Account-level persistent memory (cross-chat, cross-surface, cross-project) — the recognition layer

Some Claude surfaces (Cowork, claude.ai) give the assistant a persistent memory filesystem for the user, accessed through tools typically named `mcp__memory__memory_list`, `memory_read`, `memory_write`, `memory_str_replace`, `memory_append`. If your system prompt already describes a memory system with its own rules (file taxonomy, privacy restrictions, a required read-before-write pattern), **follow those rules as the authority** — they were written for this exact assistant and take precedence over anything below. What follows is guidance for applying those general rules to fitness data specifically; it doesn't override them.

**Check first, every time.** At Step 0, list memory files before assuming there's nothing saved. A fitness plan/progress summary fits best in an "ongoing involvement" style file (decisions, constraints, status) rather than a general profile file — if your memory system uses a specific folder convention for that (e.g. an "areas" folder), use it; a sensible filename is something like `fitness-plan` (avoid the word "skill" in the path — this is about the person's plan, not the skill itself).

**What's reasonable to save** (all of this is ordinary "fitness routine" wellness information, not medical data):
- Primary goal and current phase (e.g. "lean bulk, week 6 of a 12-week block")
- Split/days-per-week, training location/equipment
- Dietary pattern/restrictions, tracking preference
- Current calorie/macro targets if calculated (fine to store as a plan output, same as noting someone's stated preference)
- Non-diagnostic limitations stated as preferences ("avoids deep squats, knee sensitivity") rather than as a medical condition
- Last-updated / next-reassessment date

**What does NOT belong in memory**, even if the person mentions it during the interview:
- Anything that reads as a medical diagnosis, injury requiring treatment, eating disorder history, or other clinical detail — acknowledge it in the conversation and factor it into the plan, but don't write it to a persistent file. If it's essential context for future plan revisions, keep only the plan-relevant behavioral note (e.g. "avoids running due to joint discomfort") and drop the diagnostic framing entirely.
- A detailed rep-by-rep or day-by-day workout log — memory is meant to stay short and durable, not accumulate every gym session. That's what the spreadsheet (§3) or a Project doc (§2) is for.
- Exact body-fat percentage, if given — a stated bodyweight and goal weight is fine (it's the input the calorie formula needs), but don't infer or store anything beyond what they told you.

**When you save**, keep it to a handful of compact lines, not a transcript of the interview — the goal is "enough for Step 0 to recognize them and pick up the thread anywhere," not a full record. Update the existing entry rather than duplicating it when they come back with a new answer, and don't overwrite unrelated memory content while doing so.

**Default to saving here whenever it's available**, rather than treating it as just one option on a menu equal to the others below. This is the layer that answers "will you remember me next time, in any chat" — if the person wants that at all, this is the only mechanism that delivers it, so don't let it get lost among the detailed-log choices in §2/§3. Mention that you're saving it (don't do it silently) and let them opt out if they'd rather not be recognized automatically.

**If memory tools aren't present in this session** (many environments don't have them — API integrations, some Claude Code contexts, orgs with memory turned off), don't pretend otherwise: tell the person plainly that this particular session/environment can't recognize them elsewhere, and that a Project (§2) or spreadsheet (§3) can hold detail but won't give them that same account-wide recognition.

## 2. A Claude Project — a detailed log, but scoped to that one Project only

If this conversation is attached to a Claude Project (some environments expose project read/write tools), a Project's docs persist across every conversation attached to *that specific Project* and suit a *growing* log far better than account memory does, since Project docs aren't meant to stay terse the way memory files are. But be precise about the boundary: this is not account-wide. A chat that isn't attached to this Project won't see this log, full stop — that's true even if account memory (§1) is separately turned on and working, because the two systems don't talk to each other. Account memory gives cross-chat recognition; a Project log gives a shared, detailed history *within that Project*. Someone can have both, but one doesn't extend the other.

- Only offer this if a Project is actually attached to the current session (or the person says they have one they'd like to use) — don't invent a project or assume one exists. If none is attached, mention the option in one line ("if you set up a Project for this, I can keep a detailed running log there, visible in any chat attached to that Project") rather than pushing it.
- If they want this, write/update a doc such as `fitness-log.md` with dated entries (bodyweight, key lifts, notes, any plan adjustments made that session) — append to it as they report progress rather than rewriting the whole history each time.
- Same content rules as memory: no diagnostic/medical framing, just the training and nutrition facts relevant to adjusting the plan.
- Make clear this project is visible to them (and anyone else with access to that project) across every chat *there* — it's not private in the way a one-off conversation might feel, and it's not visible outside that project either.

## 3. The downloadable log sheet (works everywhere, no persistence tools needed)

This is the one option that always works, regardless of what tools this session has, because the resulting file lives on the person's own device, not inside Claude. Build it with the `xlsx` skill (read its SKILL.md before building) using roughly this structure — see `assets/progress_log_template.csv` for the exact column layout to mirror in the "Progress Log" tab:

- **Plan Summary tab**: the plan itself, formatted the same way as `assets/plan_template.md` — goal, split, calorie/macro targets, workout days, progression scheme, deload/reassessment cadence.
- **Progress Log tab**: one row per check-in — date, bodyweight, 1-3 key lift numbers relevant to their goal (e.g. main compound lift working weights, or a cardio benchmark for endurance goals), workouts completed that week (simple count or checkboxes), and a free-text notes column. Pre-fill the header row and maybe one example row so they know what to put where; leave the rest blank for them to fill in as they train.
- Keep formulas light — a simple bodyweight trend or "weeks since last deload" calculation is a nice touch, but don't over-engineer this into something fragile.

Tell them plainly that this file is theirs to maintain — Claude won't automatically see updates they make to it unless they upload it back into a future conversation and ask for it to be reviewed (at which point, read it, treat it as their reported progress, and reassess the plan per Step 3).

## Putting it together at Step 5

Don't silently pick one of these for someone, and don't let them walk away thinking a Project log gives them account-wide recall — correct that assumption plainly if it comes up, the way you'd want a coach to correct a misunderstanding about their program rather than let it slide. Frame it as two separate questions:

- **"Should I recognize you in any future chat?"** — account memory (§1), default yes if available, opt-out if not wanted.
- **"Where should the detailed log entries actually live?"** — a spreadsheet (§3, always available, entirely theirs), a Project doc (§2, only if a Project is attached, shared within that Project only), or both.

Only do what's both wanted and actually available in this session — say plainly if something they'd want isn't available here rather than faking it.
