# ConveGenius PAL — LBD pipeline plugin

Turns a Learning Objective's micro-skills into a shippable storybook of Learning-by-Doing activities for primary maths.

## What's in it

**Three skills** — the pipeline stages:

| Skill | In → Out |
|---|---|
| `digital-chunking` | micro-skills → 1–4 chunks, each naming **the change in the child's head** (before-belief → after-belief), with the verb chosen to produce it |
| `lp-generation` | one chunk → one LP (the activity), gated by the **mute test**: delete every word, does it still teach? |
| `story-progression` | **all** LPs of one teaching goal → one story, **want-first**, seven-column storyboard |

**Five agents** — the reason this is a plugin and not just skills. A skill asking itself "did I pass?" always passes; these are separate judges with no stake in the outcome:

| Agent | Job |
|---|---|
| `shift-diverger` | Argues ONE framing of what the skills should change. Run 3 in parallel for genuinely different candidate cuts. |
| `mute-test-critic` | Deletes every word; fails the LP if the words were doing the teaching. Defaults to FAIL. |
| `misconception-critic` | Checks each misconception the curriculum documents is actually makeable on the screen. |
| `fragility-critic` | Hunts the dressing choice that would **invert** the maths (a bumpy ramp makes the cube tumble — teaching the opposite). |
| `want-test-critic` | Removes the activity: do the characters still have a reason? Catches lock-shaped premises. |

**Two commands**

- `/lbd-run` — one teaching goal end to end, with three human checkpoints
- `/lbd-review` — grade existing work, change nothing (works on hand-made artifacts too)

**One script** — `scripts/lint_storyboard.py`. The craft rules are counting problems, not judgment calls: one line per scene, 12-word ceiling, no blank cells, screen 1 carries an objective not a question, scene budget. Exit 0 = clean.

## Install

```
/plugin marketplace add <this-repo-url>
/plugin install pal-lbd@convegenius-pal
```

Then `/lbd-run` with an LO's skills pasted in.

**→ Full build guide for the team: [USAGE.md](USAGE.md)** — install, build a whole story, build part by part, and the other tools.

Requires Claude Code (CLI, desktop, or claude.ai/code). Runs on your Claude subscription — no API key.

**→ How everything here is written: [WRITING.md](plugins/pal-lbd/WRITING.md)** — one principle, applied to both the words children read and the words colleagues read.

## Input format

Skills need four things. The fourth is the one people forget:

| Skill Code | SWBAT (Formal) | Child-Friendly | Common Misconception |
|---|---|---|---|
| MT02A02_L01_S07 | SWBAT feel and differentiate flat vs. curved surfaces. | I can say cube has flat, ball has curved surface. | Thinks dice also curved. |

The misconception column is in the Content Master, sheet `Master Curriculum G1-G5`, column `Common Misconceptions (Error Stories)`. It is where the before-belief comes from — the pipeline is much weaker without it.

## The design decisions behind this, in short

- **Shift before verb.** Reading the SWBAT first gives you its stated procedure. "Classify by surface type" → `sort` → three bins → and bins teach that surface type is a fixed property of the object, which is the opposite of the idea. Writing the shift first gives you a ramp.
- **SWBAT wins.** The shift decides the route, never the destination. Every SWBAT still gets taught; conflicts get re-sequenced and flagged, never dropped.
- **Words baptize, they never introduce.** The world answers first; vocabulary names what the child has already seen.
- **Want before lock.** Four engines, preferred in order: play produces the phenomenon → a want with an obstacle → ownership → a lock. Four worlds all producing jammed machinery is what a lock-first instruction does.
- **Exemplars over rules.** `story-progression/references/canon.md` holds approved exemplars and rejected pairs from real reviews. A rule trims the output; an exemplar moves it. Every time a reviewer says "not this — this instead," that pair goes in the canon and re-bundle.

## Maintenance

Loose files are the source; the bundle is the release. After editing any skill, re-bundle before sharing, or teammates keep installing the stale version.
