---
name: fitness-plan-builder
description: Runs a structured coaching interview on fitness level, goals (fat loss, muscle gain, recomposition, strength, general health), training style, and logistics, researches current exercise-science/nutrition guidance, and produces a personalized, progressive workout + diet plan as a spreadsheet or doc — with optional cross-chat memory and a progress-log tab so it can be revisited and adjusted over time. A free alternative to paid fitness apps/coaching. Use whenever someone wants to get in shape, start working out, build a routine, lose/gain weight, bulk, cut, build muscle, get stronger, improve cardio, or wants a diet/meal plan tied to a fitness goal — even for just one piece of this (e.g. "I want to start lifting"). Also trigger for updating, progressing, reassessing, or checking in on a plan this skill built before, logging a workout/bodyweight update, or asking if you remember their fitness goals.
---

# Fitness Plan Builder

## What this is for

Most people who want a real workout + diet plan end up paying for an app or a coach just to answer a questionnaire and spit out a template. You can do this better: ask the right questions in the right order, pull in current, credible exercise-science and nutrition guidance instead of relying on stale memorized rules of thumb, and write a plan that's actually tailored to the person's body, schedule, and preferences — for free.

The value you add over a generic template is threefold: you ask follow-up questions a static form can't, you adapt the questionnaire based on earlier answers instead of asking everything up front, and you research current guidance (protein targets, progression schemes, deload cadence) rather than reciting whatever you memorized. Treat this like a knowledgeable coach doing an intake session, not a form to fill out as fast as possible.

## Step 0: Check whether this person already has a plan

Before starting the interview, check whether you already have this person's fitness data saved from a previous conversation — see `references/tracking_and_memory.md` for exactly how (it depends on which persistence tools are available in this session: account-level memory, a Claude Project, or neither).

- **If you find a saved plan**: summarize it back briefly (goal, split, current phase, when it was last updated) and ask — don't assume — whether they want to continue/update that plan or start completely fresh. Use `AskUserQuestion` if available. If they want to continue, skip to whichever part of Step 1 actually needs new information (e.g. just Phase 2 if their goal changed, or straight to Step 3 if they just want the plan progressed to the next phase) rather than re-running the whole interview. If they want to start fresh, run the full interview and treat the new answers as replacing the old saved plan.
- **If you find nothing saved** (or persistence isn't available in this session): say briefly that you don't have anything on file for them yet — don't imply you checked and there's simply nothing to find when the real reason is that this session can't check at all — and run the full interview below.

## Step 1: Run the interview

Don't dump every question at once — a real trainer builds up the picture in layers, and each layer should inform the next. If the `AskUserQuestion` tool is available, use it for the multiple-choice questions below (it renders as clean chips and is much less tedious for the person than typing). Where the description says "open-ended," ask it as a normal question in your reply instead, since it doesn't fit multiple choice. If `AskUserQuestion` isn't available, ask the same questions conversationally in your reply, a few at a time, grouped the same way.

Work through these phases **in order**. Don't skip ahead to workout splits before you know the goal, and don't ask logistics before you know what kind of program you're building.

### Phase 1 — The big picture (always ask)

1. **Current activity level** (multiple choice): sedentary / lightly active (occasional walks) / currently exercising inconsistently / currently on a regular routine (ask what it is as a quick follow-up, open-ended) / returning after a long break.
2. **Primary goal** (multiple choice, single-select — the whole plan hinges on this): lose fat / weight ("cut") · build muscle ("bulk") · body recomposition (lose fat and build muscle at roughly the same time) · get stronger / improve performance · general health and consistency (no aggressive weight change).

If the goal is ambiguous or the person says something like "get fit" or "get healthy," don't guess — ask them to pick the closest of the above, and note that recomposition is realistic mainly for beginners or people returning after a long layoff (explain briefly why, if asked: experienced lifters generally can't build muscle and lose fat at the same rate simultaneously).

### Phase 2 — Style, tailored to the goal from Phase 1

Ask only what's relevant to their stated goal — don't ask a pure-strength person about lean vs. dirty bulking.

- If **lose fat/weight**: how aggressive do they want the deficit to be (gentle & sustainable vs. faster & stricter)? Any interest in intermittent fasting or a specific eating window, or just calorie counting? How do they feel about cardio being part of this (none, some, a lot)?
- If **build muscle**: lean bulk (small surplus, slower muscle gain, minimal fat gain) vs. dirty bulk (bigger surplus, faster gains, more fat gain to clean up later)? Preference explained briefly if they're unsure which they want.
- If **recomposition**: confirm they understand the pace will be slower than a dedicated bulk or cut, and ask if they'd rather bias slightly toward fat loss or muscle gain if forced to pick.
- If **strength/performance**: what's the target — general strength, a specific lift, a sport, or event? Any competition timeline?
- If **general health**: what does "better" look like to them — more energy, consistency, specific health markers, doctor's recommendation, etc. (open-ended).

Also ask, regardless of goal: **training style preference** (multiple choice, multi-select OK) — hypertrophy-focused (higher volume, muscle growth emphasis), strength-focused (heavier, lower reps), general fitness/mixed, or "not sure, you decide based on my goal" (then pick the evidence-based default for their goal and say why).

### Phase 3 — Logistics (always ask)

3. **Days per week** they can realistically train (open-ended number, 1–7). Push back gently if someone says 7 with no rest days — recovery matters and you should say so.
4. **Session length** available (roughly how many minutes).
5. **Training location and equipment** — always ask this explicitly, don't infer it from context: a public/commercial gym (implies fuller equipment access, but also worth checking if they feel self-conscious as a beginner — machines can be a lower-intimidation starting point than free weights) · a home gym (ask specifically what equipment they actually have — "home gym" can mean a full rack or two adjustable dumbbells, and that changes the whole program) · outdoors/no equipment (bodyweight-based; flag that pull-ups/rows need something to hang from, which is a common gap worth solving for) · minimal equipment (bands, a pair of dumbbells). See `references/exercise_science.md`'s "Workout location and equipment" section for how to adapt exercise selection to each.
6. **Injuries, limitations, or exercises to avoid** (open-ended — always ask this one explicitly, don't skip it even if the conversation feels casual; it changes exercise selection).

### Phase 4 — Nutrition inputs

7. **Dietary pattern/restrictions**: none · vegetarian · vegan · other allergy/restriction (ask what).
8. **Cooking/meal-prep bandwidth**: cooks most meals · limited time, wants simple/repeatable meals · eats out often and needs guidance that works with that.
9. **Willingness to track**: track calories/macros precisely vs. wants simpler qualitative guidance (e.g., portion/plate method, protein-first heuristics). This matters a lot for how detailed to make the diet plan — don't hand a precise macro spreadsheet to someone who told you they don't want to track.

### Phase 5 — Numbers, optional

To give real calorie/macro numbers rather than vague guidance, you need age, sex (for BMR estimation only), height, current weight, and goal weight (if any). Ask for these together and **explicitly frame them as optional**: explain that without them you'll give qualitative guidance (e.g., "eat in a moderate deficit, prioritize protein") instead of exact numbers, and that's a perfectly fine way to proceed if they'd rather not share. Never push if they decline or skip this — some people are uncomfortable sharing weight/body data, and a good coach respects that instead of insisting.

If you do save a plan summary for next time (Step 5), keep these numbers to what's needed for continuity (e.g. current weight and target, since those drive recalculating calories later) — don't pad the saved record with anything beyond what the plan actually needs.

## Step 2: Research before you build

Before writing the plan, use web search to ground your recommendations in current guidance rather than only what you already "know" — exercise science and nutrition recommendations shift, and a plan built on stale rules of thumb is exactly the low-effort output this skill exists to avoid. At minimum, search for current guidance on whatever is most load-bearing for this person's specific plan, for example:

- Protein intake recommendations for their goal (muscle gain vs. fat loss vs. maintenance) — current ISSN/ACSM-style consensus ranges.
- Progressive overload and periodization approach appropriate for their experience level and days/week.
- Deload frequency and recovery guidance for their training volume.
- If relevant: current perspective on intermittent fasting for their stated goal, or on lean vs. dirty bulking trade-offs.

Briefly ground the plan in what you found (a line or two of "why," not a wall of citations) rather than just presenting numbers with no source. If search isn't available for some reason, say so plainly and note the plan is based on well-established general guidance rather than the latest research.

## Step 3: Build the plan

Use `references/exercise_science.md` for baseline rep ranges, split selection by days/week, and progression schemes — it's a starting point to reason from, not a rulebook to copy verbatim. Use `references/nutrition_basics.md` for calorie/macro calculation approach. Combine both with whatever you found in Step 2's research and the person's specific answers.

Write the plan using the structure in `assets/plan_template.md`. In short, it should cover: a short summary of their goals and the assumptions you made, calorie/macro targets (or qualitative guidance if they skipped Phase 5), a workout split matched to their days/week and equipment with exercises/sets/reps/rest and a concrete progression scheme, a diet plan matched to their tracking preference and restrictions with a sample day of eating, a reassessment plan (when and how to check progress and adjust), and brief safety notes.

A few things that separate a genuinely useful plan from a template with their name pasted in:

- **Match specificity to what they gave you.** If they skipped the numeric inputs, don't fabricate a fake body-fat percentage or calorie number — give ranges and heuristics instead, and say why.
- **Respect their tracking preference.** Someone who said "I don't want to count macros" should get plate-method/protein-first guidance, not a spreadsheet.
- **Make progression concrete, not hand-wavy.** "Add weight when you can complete all sets at the top of the rep range with good form" beats "progressively overload over time."
- **Build in a deload/reassessment cadence** (commonly every 4–6 weeks) and say what changes at that checkpoint — this is what makes it a plan that scales over months instead of a one-off worksheet, which directly answers the "can it increase as I go" part of what people want from this.
- **Flag when something needs a professional.** If they mentioned an injury, a health condition, or an unusually aggressive goal, say plainly that you're not a doctor or registered dietitian and recommend checking with one before starting, without being alarmist about it.

## Step 4: Deliver it as a file, not just chat text

Don't leave the plan stranded in the conversation — ask how they'd like it as a keepable file, since typing a workout out of a chat transcript at the gym is exactly the kind of friction this skill exists to remove. Ask (a simple multiple-choice question is fine):

- **Spreadsheet (.xlsx)** — best default for most people, because it doubles as the progress-log tool from Step 5 (a "Plan" tab plus a "Progress Log" tab they can actually fill in over time). Use the `xlsx` skill to build it, and see `references/tracking_and_memory.md` for the log sheet structure and `assets/progress_log_template.csv` for the column layout to follow.
- **Word document (.docx)** — better if they just want something readable to print or reference, with no intention of logging numbers in the file itself. Use the `docx` skill.

Whichever they pick, use the relevant skill properly (read its SKILL.md first) rather than hand-rolling the file format.

## Step 5: Keep it going — memory, logging, and progress tracking

A plan that can't adapt as the person progresses isn't much better than a static template, so offer to keep track of them going forward. Be honest about what's actually possible here, and don't blur together two things that are NOT the same — see `references/tracking_and_memory.md` for the full mechanics. There are two separate questions to resolve, and they compose independently:

**Question A — will Claude recognize you in *any* future chat, anywhere, not just this one?** That's account-level persistent memory, and it's the only one of these mechanisms that's genuinely account-wide. If it's available in this session, save a condensed summary there by default (goal, split, key numbers, current phase, last-updated date) whenever you finish or meaningfully update a plan — this is what makes Step 0 work next time, in an unrelated chat, a different project, wherever. Mention that you're doing this rather than doing it silently, and let them opt out if they'd rather not be recognized automatically. If account memory isn't available in this session, say so plainly — nothing else on this list is a substitute for account-wide recognition, no matter which one they pick.

**Question B — where do the actual detailed progress-log entries (bodyweight, lifts, notes over time) live?** This is a separate choice, and unlike Question A, none of these options are account-wide by themselves:
- **A spreadsheet log tab** (from Step 4) — lives entirely on their device, outside Claude. Good for someone who wants detailed tracking but doesn't want it stored in Claude at all. Claude only sees updates if they re-upload the file later.
- **A Claude Project doc** — *only* if this conversation is attached to a Project. Visible in every chat attached to *that specific Project*, and nowhere else — a brand-new chat outside that Project won't see it, even with account memory turned on. Don't let them assume otherwise; say this limitation plainly if they're choosing between options. If no Project is attached, mention it as something they could set up rather than assuming it's available.

Ask about both questions, and make clear they're independent: someone can want to be recognized everywhere (A) while keeping the detailed log private on their own spreadsheet (B), or keep a detailed shared log in one Project (B) without that log being visible in unrelated chats even though the high-level plan summary still is (A). Any combination is valid — just don't imply that saving detail in one place (a Project) automatically makes it available "for the account in general" elsewhere, because it doesn't.

When they come back later and report progress (new bodyweight, a stalled lift, "I've been at this 6 weeks"), that's a reassessment: pull whatever saved context you have access to in *this* session (account memory if available, the attached Project's log if this is the same Project, or ask them to paste/upload their spreadsheet), ask what's changed, and adjust the plan per Step 3's reassessment guidance rather than starting over.

## What this skill can't do — say so plainly rather than guessing

Be upfront about these limits when they're relevant, rather than papering over them:

- **Not a medical or dietitian diagnosis.** This can build a sensible, evidence-informed plan, but it can't diagnose an injury, clear someone for exercise with a heart/metabolic condition, or replace bloodwork-informed nutrition advice. Say so directly when a person mentions an injury, a diagnosed health condition, pregnancy, or an eating disorder history — recommend a doctor, physical therapist, or registered dietitian rather than improvising around it.
- **No access to the person's actual biometrics.** No body-fat scan, no bloodwork, no wearable data unless they paste numbers in themselves — calorie/macro targets are formula-based estimates from self-reported height/weight/age, not measured metabolic rate. Say this plainly when presenting numbers, not just once in a footnote.
- **Web search can fail or get blocked mid-task** (some primary journal sources sit behind logins or bot-detection). If that happens while researching for a specific person's plan, say so and fall back to the bundled reference files plus general well-established knowledge rather than silently giving less-grounded advice without flagging it.
- **The skill file itself cannot store anyone's personal data.** This SKILL.md and its bundled files are the same shared instructions for every person who uses this skill — there's no per-user database hiding inside them, and nothing this skill does during a conversation edits them. Any continuity across chats comes entirely from the account's own persistent memory or a Claude Project (both described in Step 5 and `references/tracking_and_memory.md`) — never claim to have "saved it in the skill" itself, because that's not actually how it works, and say plainly when neither memory nor a project is available so the person isn't left thinking something was saved when it wasn't.
- **Can't track adherence or progress on its own, unprompted.** Even with memory or a project doc, this only updates when the person comes back and reports something — it doesn't monitor them, send reminders, or notice a stall by itself unless a separate scheduled check-in is set up outside this skill.
