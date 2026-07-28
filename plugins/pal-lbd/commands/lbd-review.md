---
description: Check work you already have — an activity plan, a storyboard, even something written by hand. Tells you what is wrong with it and changes nothing.
argument-hint: <path to the file you want checked> [--per-screen]
---

Grade existing work. **Change nothing** — you are reporting, not fixing.

Read the artifact in `$ARGUMENTS` and decide what it is.

## If it is an LP (has Sections 1–4, a maths object, an error table)

Launch in parallel, each seeing only the LP:

- `mute-test-critic`
- `misconception-critic`
- `fragility-critic`

## If it is a storyboard or a story (screens, scenes, a premise)

- Launch `want-test-critic` on the premise and opening screens
- Launch `fragility-critic` on the dressed activities
- Run the linter:
  ```
  python "${CLAUDE_PLUGIN_ROOT}/scripts/lint_storyboard.py" <path>
  ```
  Pass `--per-screen` through if it appears in `$ARGUMENTS`.

## If it is both (a story with LP inserts)

Run everything, and check one extra thing yourself: **is the LP's Section 3 unchanged inside the story?** Same numbers, same rounds, same taps. If the story altered the maths, that is the most serious finding available and it goes first.

## Report

```
ARTIFACT: <what it is>
VERDICTS: <critic> PASS|FAIL — <one line each>
LINTER: clean | <n> violations
MUST FIX: <numbered, worst first>
WORTH FIXING: <numbered>
NOT A PROBLEM: <anything a critic flagged that you judge is fine, with why —
  critics default to failing when uncertain, so some findings are noise>
```

Be blunt and short. This command exists to give a number, not reassurance.

**Use it on the July outputs too.** Grading the pipeline's old work with the current critics tells you whether the skills actually improved or whether the critics are just lenient — and that comparison is worth more than any single new run.
