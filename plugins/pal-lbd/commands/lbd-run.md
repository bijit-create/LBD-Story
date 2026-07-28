---
description: Run one teaching goal end to end — divergent chunk candidates, LP with three adversarial critics, story with want-test and lint. Stops for the human at three decisions.
argument-hint: <paste the LO's skills, or a path to them> [--framings N] [--per-screen]
---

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

**1b.** Put the candidates side by side in a compact table: framing · the shift (before → after) · number of chunks and the cut · what it buys · what it costs. Do not merge them into a blended recommendation and do not hide the weakest one.

**1c.** State your own recommendation in two sentences, with the reason. Then **stop and ask the human to choose** — they may also pick a hybrid or reject all three.

> **CHECKPOINT 1 — the human picks the cut. Wait for a real answer.**

**1d.** Once chosen, invoke the `digital-chunking` skill to write the final chunk output in its proper format — the shift line, the verb, the topic, the anchors, the misconceptions line, and any flags. The chosen framing supplies the shift; the skill supplies the format and runs its own checks (SWBAT coverage, verb-serves-shift, no verb bent to fit the count).

---

# Stage 2 — One LP per chunk, then three critics vote

Repeat this for **every chunk** the cut produced. One chunk in, one LP out — never bundle.

**2a.** Invoke the `lp-generation` skill on the chunk. It carries the shift into Section 1 and must produce a Section 3 that creates it.

**2b.** Launch **three critics in parallel**, each seeing only the finished LP (and the chunk's misconceptions where relevant):

- `mute-test-critic` — delete every word; does it still teach?
- `misconception-critic` — is every documented child error makeable on this screen and answered?
- `fragility-critic` — name a dressing that would destroy or invert the maths

**2c.** Count the verdicts.

- **All three PASS** → the LP is ready. Report the critics' one-line reasons and move on.
- **One FAIL** → regenerate Section 3 with that critic's `WHAT WOULD FIX IT` attached, then re-run **only that critic**. If it fails twice, escalate to the human with both attempts.
- **Two or three FAIL** → do not patch. Go back to 3a of the LP skill and pick a different maths object. A mute-test failure almost always means the object is a still representation where a dynamic one is needed (the child sets a variable, the world answers with a law).

**2d.** Show the human each LP with its three verdicts.

> **CHECKPOINT 2 — the human approves the LPs, or sends one back. Wait.**

---

# Stage 3 — One story for all the LPs

**3a.** Run the **completeness gate** first: the number of LPs must equal the number of chunks from Stage 1. If any are missing, stop and say so — a story built on a partial set gets the reason wrong and strands the rest.

**3b.** Invoke the `story-progression` skill with **every** LP together. It will present a world menu.

> **CHECKPOINT 3 — the human picks the world. Never auto-proceed on a recommendation.**

**3c.** After the skill writes the reason (its Step 4), launch `want-test-critic` on it. If the want test FAILS, rewrite the reason using its suggestion before writing any screens — a lock-shaped premise is much cheaper to fix now than after 40 scenes exist.

**3d.** Let the skill produce the storyboard. Then **run the linter** on it:

```
python "${CLAUDE_PLUGIN_ROOT}/scripts/lint_storyboard.py" <storyboard.md>
```

Add `--per-screen` if the team's ruling is one dialogue per screen rather than per scene (pass the flag through from `$ARGUMENTS`). Fix every violation it reports and re-run until it exits clean. Do not argue with the linter — it counts, it does not judge.

**3e.** Re-run `fragility-critic` on the dressed activities. Story dressing is where the maths object actually gets broken, so this second pass matters more than the first.

---

# Finish

Report, briefly:

- The chosen shift and why, in one line
- Each LP with its three critic verdicts
- The story's engine type (1–4) and the want-test result
- Linter: clean, or what was fixed
- **Anything a human must still decide** — open curriculum conflicts, cross-chunk pulls, face-count uncertainties

Then offer to write the outputs to files, and suggest any canon line worth banking: if the human rejected something during a checkpoint and said what they wanted instead, that pair belongs in `references/canon.md` of the story skill.

## Cost note

This flow spawns roughly 7–10 agents per teaching goal. That is the price of an independent judge. For a quick single-stage job, invoke the skill directly (`/digital-chunking`, or just ask) instead of running this command.
