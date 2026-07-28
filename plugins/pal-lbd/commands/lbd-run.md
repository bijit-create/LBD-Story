---
description: Build a whole storybook from one Learning Objective's skills. Paste the skill rows and it groups them, designs an activity for each group, and writes a story around them — pausing three times to let you choose.
argument-hint: <paste the skill rows, or a file path> [--framings N] [--per-screen]
---

<!-- writing-rule -->
## Writing rule

**The reader is a stranger, and the vocabulary is not yours to choose.**

Everything you show a person must read plainly to someone who has no other document open and cannot ask you a question. No internal shorthand — not shift, cut, reading, framing, engine, graft, lint, adversarial, fragility, verdict, LP, chunk, section numbers, or a bare skill code without its meaning. Full sentences, one idea each. Name the real objects and the real numbers. Every option in a menu must make sense read completely alone.

Where you write words a child will hear or read, use the curriculum sheet's own vocabulary — surface, face, corner, flat, curved — never a synonym you preferred.

Full statement and the real failures behind this: `WRITING.md` at the plugin root.

You are running the PAL LBD pipeline for **one teaching goal**. Three stages, three human decisions. Do not skip a checkpoint and do not decide on the human's behalf.

Input is in `$ARGUMENTS` — either pasted skill rows or a path to read. Each skill should have: skill code, SWBAT, child-friendly phrasing, and the curriculum's **Common Misconceptions** entry.

**If the misconceptions column is missing, ask for it before starting.** It is in the Content Master (`Master Curriculum G1-G5` sheet, column `Common Misconceptions (Error Stories)`) and it is where the before-belief comes from. Do not infer misconceptions when the real ones exist.

---

# Stage 1 — Diverge on the shift, then the human cuts

**1a.** Launch **three `shift-diverger` agents in parallel** (or `--framings N` of them). Assign each a different framing, one per agent. Default trio:

- `CONTINGENCY`
- `TAXONOMY`
- one of `VOCABULARY-FIRST` / `PROCEDURE-TO-REASON` / `PREREQUISITE-GAP`, whichever the SWBATs most invite

Give every agent the same input: the full skill list with SWBATs, child-friendly lines, and misconceptions. Tell each one its framing and nothing about the others.

**1b.** Show the candidates side by side in a table, using plain headings: "What the child does on screen", "What the child ends up understanding", "What this gives you", "What it costs".

**1c.** Now ask the person to choose. **Every option must make sense read completely on its own.**

This is the rule people get wrong here. Your question may be rendered as a dropdown picker, where each option appears **alone**, with no table above it and nothing to scroll back to. So an option like *"C as it stands — same paint mechanic, no graft, keeps the reading as its author committed to it"* is unreadable: there is no C on screen, "the reading" means nothing, and nobody knows what a graft is.

**Each `shift-diverger` hands you a `FOR THE MENU` block written for exactly this purpose. Use it as-is.** Do not paraphrase it, do not compress it, and do not merge two candidates' blocks into one option unless the person asked for a mixture. If a block breaks the rules below, send it back to that agent rather than rewriting it yourself.

The template those blocks follow, for reference:

```
Label (max ~6 words): what the CHILD DOES on screen — a real action, in plain words
Description, exactly three sentences in this order:
  1. "The child <does what, on what, and what the screen does back>."
  2. "They end up understanding: '<the idea, in words a Grade 2 child would say>'."
  3. "Cost: <the honest downside, in plain words>."
```

Hard rules for the option text:

- **Never use a letter or number to name a candidate.** Not "A", not "C + the dice from A", not "candidate 2". Name it by the action.
- **No internal vocabulary.** Banned: shift, cut, reading, framing, engine, graft, portable, anchors, LP, chunk, taxonomy, contingency.
- **No skill codes without their meaning.** Not "wants S27 pulled forward" — write "it works better if we borrow the rolling-and-sliding skill from a later group, which is your call".
- **Use the real objects.** Say "dice, ball, tin, party hat, brick", not "the pieces".
- **Say the number.** "The ball has 1 curved face, the cone has 2, the tin has 3" beats "makes ball=1 / cone=2 / cylinder=3".

Worked example — **bad**, taken from a real run:

> **C + the dice from A (Recommended)** — Build "Paint the pieces": one rule — count the separate pieces of skin — answers all nine skills, and makes ball=1 / cone=2 / cylinder=3 things the child watches happen rather than facts announced. Accepts teaching the three sorting skills last, against the curriculum's stated order.

The same option, **good**:

> **Paint each surface a colour** — The child taps each surface of a shape and it fills with colour, so a cube ends up with 6 patches, a ball with 1, and a party hat with 2. They end up understanding: *"I can count the surfaces on a shape, and some of them are flat and some are curved."* Cost: the child sorts shapes into groups only at the very end, which is a later order than the curriculum sheet lists.

If you are recommending one, put it first and add "(recommended)" to the label — nothing else. The reason for the recommendation goes in your message above the question, not inside the option.

> **STOP — you choose.** Ask: *"Which of these should we build? You can also mix two, or tell me none of them work and why."* Then wait for a real answer. Do not proceed on a guess.

**1d.** Once chosen, invoke the `digital-chunking` skill to write the final chunk output in its proper format — the shift line, the verb, the topic, the anchors, the misconceptions line, and any flags. The chosen framing supplies the shift; the skill supplies the format and runs its own checks (SWBAT coverage, verb-serves-shift, no verb bent to fit the count).

---

# Stage 2 — One LP per chunk, then three critics vote

Repeat this for **every chunk** the cut produced. One chunk in, one LP out — never bundle.

**2a.** Invoke the `lp-generation` skill on the chunk. It carries the shift into Section 1 and must produce a Section 3 that creates it.

**2b.** Launch **three checkers in parallel**, each seeing only the finished LP (and the chunk's misconceptions where relevant). When you report their results, describe what each one checked in plain words — not by its agent name:

- `mute-test-critic` → *"would a child still learn this with the sound off?"*
- `misconception-critic` → *"can a child actually make the mistakes the curriculum expects, and does the activity answer them?"*
- `fragility-critic` → *"is there an art choice that would ruin the maths?"*

**2c.** Count the verdicts.

- **All three PASS** → the LP is ready. Report the critics' one-line reasons and move on.
- **One FAIL** → regenerate Section 3 with that critic's `WHAT WOULD FIX IT` attached, then re-run **only that critic**. If it fails twice, escalate to the human with both attempts.
- **Two or three FAIL** → do not patch. Go back to 3a of the LP skill and pick a different maths object. A mute-test failure almost always means the object is a still representation where a dynamic one is needed (the child sets a variable, the world answers with a law).

**2d.** Show each activity plan with its three results, each written as a plain sentence.

Describe each activity by **what the child does and what the screen does back** — "the child pushes each shape down a slope and watches whether it slides or rolls" — not by its skill codes or section numbers. Then report the checks as findings a colleague could act on: *"With the sound off a child still learns this, because sliding and rolling look different."* Not *"mute test: PASS."*

> **STOP — you approve.** Ask: *"Here is the activity for each part, and what the three checks found. Shall I go on to the story, or redo one of these?"* If you offer options, each one must name the activity by what the child does — never "LP 1" or "chunk 2". Then wait.

---

# Stage 3 — One story for all the LPs

**3a.** Run the **completeness gate** first: the number of LPs must equal the number of chunks from Stage 1. If any are missing, stop and say so — a story built on a partial set gets the reason wrong and strands the rest.

**3b.** Invoke the `story-progression` skill with **every** LP together. It will present a world menu.

> **STOP — you pick the world.** Ask: *"Which world should this story live in?"*
>
> Each option must stand alone, same template as Stage 1: **label** = the world's name · **description**, three sentences: (1) what happens in the story, naming the characters — *"Neeli and Pikoo are racing to hear a new song when laughter pulls them to the Trash Playground."* (2) why it suits this activity — *"The junk there is hard and sharp-edged, so a dice still looks like a dice."* (3) *"Cost: ..."* in plain words. Never write "fragility", "the need test", or "engine 1" inside an option.
>
> Never carry on from your own recommendation.

**3c.** After the skill writes the reason for the maths (its Step 4), launch `want-test-critic` on it. If it fails, rewrite the reason using its suggestion **before writing any screens** — a story where the characters are just fixing a broken machine is far cheaper to fix now than after 40 scenes exist.

**3d.** Let the skill produce the storyboard. Then **run the linter** on it:

```
python "${CLAUDE_PLUGIN_ROOT}/scripts/lint_storyboard.py" <storyboard.md>
```

Add `--per-screen` if the team's ruling is one dialogue per screen rather than per scene (pass the flag through from `$ARGUMENTS`). Fix every violation it reports and re-run until it exits clean. Do not argue with the linter — it counts, it does not judge.

**3e.** Re-run `fragility-critic` on the dressed activities. Story dressing is where the maths object actually gets broken, so this second pass matters more than the first.

---

# Finish

Report briefly, **in plain words a colleague could read cold.** No internal names — do not write "engine 1", "the shift", "3c", "fragility flag" or an agent's name. Say what happened:

- What the child ends up understanding, and why you chose that route — one line
- Each activity, and what the three checks found, one sentence each
- Why the characters want to do the maths, and whether that held up
- Whether the storyboard passed the counting check, or what you fixed
- **Anything a person still has to decide** — a curriculum entry that looks wrong, a number worth confirming, a skill that would work better in a different group

Then offer to write the outputs to files, and suggest any canon line worth banking: if the human rejected something during a checkpoint and said what they wanted instead, that pair belongs in `references/canon.md` of the story skill.

## Cost note

This flow spawns roughly 7–10 agents per teaching goal. That is the price of an independent judge. For a quick single-stage job, invoke the skill directly (`/digital-chunking`, or just ask) instead of running this command.
