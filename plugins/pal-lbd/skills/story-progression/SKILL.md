---
name: story-progression
description: >-
  Turn one teaching goal's LPs (bare-bone LBDs) into one story set in a built world —
  choose the world, write the motivating reason, cast the characters, dress each activity's
  blank World Variables (Section 4), and lay out the storyboard with voiced feedback. Use
  this whenever the user has finished LPs and wants to wrap them in story: "write the story
  for these LPs", "dress this LBD in a world", "turn this teaching goal into a story", "do
  the story progression", "build the storyboard / handoff", "which story world should host
  this activity", "make a storybook for this chunk", or pastes one or more LPs and asks what
  the story should be. Trigger even if the user doesn't say "story progression" by name. Do
  NOT use for grouping skills into chunks (use digital-chunking) or for designing the bare
  activity itself (use lp-generation).
---

<!-- writing-rule -->
## Writing rule

**The reader is a stranger, and the vocabulary is not yours to choose.**

Use the curriculum sheet's own words in everything you write for children — the shift, the topic, the rounds, the title, the dialogue. If the sheet says **surface**, write surface. If it says **face**, write face. If it says **corner**, do not write vertex. Never coin a livelier synonym for something the curriculum already names: an invented word reads like a unifying idea and is really a second vocabulary the child must learn, appearing in none of their materials. If the sheet has no word for what you need, flag it rather than inventing one.

In anything a colleague reads, use ordinary English — no internal shorthand (shift, cut, engine, lint, adversarial, fragility, chunk, LP, section numbers, bare skill codes).

Full statement and the real failures behind this: `WRITING.md` at the plugin root.

# Story Progression

## What this skill does

Take the finished LPs for **one teaching goal** and produce **one story** that wraps those bare-bone activities (LBDs) in narrative: a world, a reason to do the maths, characters, dressed-up props, a storyboard, and voiced feedback. The maths is never changed — only the story around it is added.

Pipeline position: `digital-chunking → lp-generation → **story progression (this skill)** → design/dev handoff`.

## Two rules that override everything else

Hold these the whole way through; most bad stories break one of them:

1. **Keep the LP's maths exactly.** Copy each LP's Section 3 (the activity, its rounds, its right/wrong answers) in unchanged. You only fill the LP's blank **Section 4 (World Variables)** and write the narrative around it. Same numbers, same shapes, same taps — only the picture, characters, and reason are added. The maths (LP) and the story (world) stay in **two separate layers**.

2. **The reason must motivate the AMOUNT of maths, not just the type.** If the activities count six characters and compare eight pairs, the premise has to give every one of those a real reason to exist. A premise that only justifies one instance (one person's birthday) is unfinished — widen it (a *shared* birthday day) until every instance on screen is motivated.

3. **The character wants something before the maths turns up.** Amount-motivated is not the same as wanted. Start from the world's own beat pattern and give the characters a want; a lock on progress is the last resort, not the default. See *Step 4 in detail* below.

4. **World choice is the human's, made from a menu.** Offer 2–3 candidate worlds with a premise sketch and honest pros/cons each, recommend one, and stop for the human's pick. Never silently reject a world, and never reject a world because no character can voice the misconception — the crux error can be delivered through nudges and feedback lines instead of a foil.

## Before you start: gather inputs and confirm two choices

You need the **LPs for one teaching goal** (each has Sections 1–3 done and Section 4 blank).

**Completeness gate — run this before anything else.** One teaching goal produces 1–4 chunks, and every chunk becomes one LP, and every LP becomes one activity in THIS story. So first ask: *how many chunks did the chunking stage produce for this teaching goal?* (The chunk output states it.) Expect that many LPs. If you were handed fewer, **stop and ask for the missing ones** — or ask the user to confirm this is genuinely a single-chunk goal. Never write the story around a partial set: the reason (Step 4) must cover every activity, each activity's exit is the bridge into the next, and a story built on half the LPs leaves the other half homeless in a disconnected second story.

Then confirm two things with the user before writing — they change everything downstream, so ask if not already given:

- **Which world?** First run the **LO-consistency gate**: if any story for this LO is already shipped or in flight, that world and cast are locked — surface it and skip the menu. Otherwise offer the 2–3 world menu (rule 4) and wait for the human's pick. Ask for the shipped-story list if you don't have it; if none is available, say so rather than guessing.
- **Which output format?** Either a **storybook + LBD handoffs** (prose screens, each act ending in a button that launches a modular activity) or an **integrated storyboard table** (one row per scene, columns separating world-skin from maths-mechanics). When unsure, default to storybook + handoffs.

## The workflow (nine steps)

Build a piece at a time, checking after each that the maths still reads clearly — don't write the whole story in one pass. Each step has a detailed file in `references/process_steps/`; read it when you reach that step.

1. **Header** (`process_steps/01_Header.md`) — lift grade, LO, skill codes, and the one teaching goal straight from the LP's Anchor. Don't invent scope.
2. **Choose the world** (`process_steps/02_World.md`) — LO-consistency gate first, then a menu of 2–3 candidate treatments (premise sketch + pros/cons), weighing the *need* test and the *fragility* test (read off the LP's fragility flag). Fragility is weighed heaviest but is a **stated con, not a silent disqualifier**. Recommend one; the human picks. Use `scripts/list_worlds.py` to shortlist, then read the chosen world in `references/world_bibles.md`.
3. **Order the activities** (`process_steps/03_Order.md`) — pedagogical order (prerequisite first); note tight definition-links; pick the layout (separate acts vs harder rounds).
4. **Write the reason / engine** (`process_steps/04_Reason.md`) — one sentence; run the amount-check (rule 2 above). **Start from the world's own beat pattern, not from a lock** — see below.
5. **Cast the roles** (`process_steps/05_Cast.md`) — fill roles from the world's character table. The crux error must be *delivered* — by a foil character, by in-activity nudges, or by feedback lines. The foil is one channel, not a requirement, and never a reason to reject a world.
6. **Dress each activity** (`process_steps/06_Dressing.md`) — fill each LP's Section 4 with world props; keep the maths exactly; pass the chalkboard test; obey the world's geography and "never" rules. **Every prop must be instantly nameable by a child of the target grade** — if a prop needs explaining or has a regional double-meaning, swap it.
7. **Lay out the screens** (`process_steps/07_Screens.md`) — one beat per scene; scenes grouped into screens that end on a button; the team's **seven-column** Story Handbook table (Screen | Scene | Scene Description | Visual Assets Needed | Voice Over on the Scene | On-Screen Text in the Scene | User Interaction). One dialogue line per scene, 12 words maximum, concrete objective on Screen 1, play-before-task. The hard limits live in `process_steps/07_Screens.md`.
8. **Hand-over** (`process_steps/08_Handover.md`) — wrap each activity in **setup → button → activity (LBD insert) → result/unlock**.
9. **Voice the feedback** (`process_steps/09_Feedback.md`) — render the LP's error table (3c) and hint ladder (3d) as character lines; keep the **target words** exactly; gentle, on-screen-only reactions; the 2-error conceptual hint comes from the reasoner/helper.

Then **run the pre-ship checklist**: `python scripts/scaffold_story.py --activities <n> --format <storybook|storyboard>` prints the empty skeleton *and* the checklist; verify the finished story against it.

## Step 4 in detail — want first, lock last

**The character must want something before the maths appears.** A lock — the belt jams, the vault won't reseal, the shelves rattle — motivates the *amount* of maths but gives the child no appetite for it. The characters are conscripted by a mechanism rather than pulled by a want, and every world ends up telling the same story with different props.

**Read the chosen world's beat pattern in `references/world_bibles.md` first, and use it.** Each world already has a working engine. Sea Voyage's is: *besties set out → disruption → **curiosity trigger** → Pikoo jumps in → Neeli steps in → LBD.* Village Chronicles': *gossip/announcement → arrival → observation → Aaru's false-narrative loop → Pari pivot → LBD.* These are better hooks than a lock, and they are already approved.

Four engines, in order of preference:

1. **Play produces the phenomenon.** The characters are doing something fun; the thing the maths is about shows up inside the play; curiosity turns it into a need. *Neeli slides down the pipe. Pikoo puffs round and rolls instead. They find a crate of junk — "I bet some of these roll too!"*
2. **A want with an obstacle in the way.** They want the bananas; the crossing is out; the vines have to be measured.
3. **Ownership.** Every countable thing on screen belongs to someone whose stake is real — the shared Birthday Day, where each cake has an owner whose age matters.
4. **A lock.** Progress is gated on the maths. Use when the first three don't fit the world — not as the default.

Two checks on the reason:

- **Want test** — remove the activity from the story. Does the character still have a reason to be doing that thing? *Pikoo rolled down the slide for fun, so testing the junk box is just more of the same fun* — passes. *Nobody wants to un-jam a conveyor* — fails.
- **Travel test** (unchanged) — could this premise move to another world with only a props swap? If yes, the coupling is right.

## Craft rules for the screens (Step 7)

Hard constraints. These came from LXD review and are not negotiable per-run:

1. **One dialogue line per screen.** Two lines on a screen means split the screen.
2. **10–12 words per line maximum.** Longer, split the dialogue across two screens.
3. **Screen 1 carries a concrete objective** — somewhere to go, something to get. Never an open question ("What should we do today?"). The objective is what makes the later detour feel like a choice.
4. **A play or notice beat comes before any task beat.** The child should see the phenomenon happen for fun before being asked to work with it.

## Helper scripts

- `scripts/list_worlds.py` — the seven worlds with the need each makes, the look its props give, its duo, and its "never" rules. Use in Step 2.
- `scripts/scaffold_story.py --activities <n> --format <storybook|storyboard>` — prints the header block, narrative skeleton, per-activity hand-over blocks, and the pre-ship checklist, so the structure is consistent every time. The asset `assets/storyboard_template.csv` is the same six columns for the table format.

## Reference files

- `references/process_steps/` — one detailed file per step (00_README indexes them).
- `references/world_bibles.md` — the seven worlds' briefs (essence, never-rules, locations, characters). Cast and dressing are read off these.
- `references/full_spec.md` — the complete process spec, including the §8 pre-ship checklist and the layer-don't-blend principle.
- `references/feedback_rules.md` — the standard hint ladder and feedback rules the LPs point to.
- `references/components.md` — the parts a story is made of, at a glance.
- `references/worked_examples/` — two finished stories built with this process: polygons in City 2050 (the fragility test in action) and age in Apnapur (the amount-check in action — note the shared Birthday Day). Read these to see the format and the two rules applied.

## A good first move

When given LPs, skim them for the teaching goal, the activities, and especially each activity's **fragility flag** and **crux error** — those two drive the world choice (Step 2) and the casting (Step 5), the two decisions most expensive to get wrong.

## Condition on the canon before writing

Before Step 4 (the reason) and Step 7 (the screens), read **`references/canon.md`**. It holds the approved exemplars and the rejected patterns from real pod reviews. Match the shape of the exemplars; never reproduce a rejected pattern. When a reviewer rejects something in your output and states what they wanted instead, that pair belongs in the canon — suggest the line.

(Maintenance note for the skill owner: the living master copy is `canon/canon.md` at the project root. When it gains a line, copy it over `references/canon.md` here and re-bundle the skill, so shared copies stay current.)
