# How to build with this — the pod's guide

Three ways to work:

- **[Part 1 — Install](#part-1--install)** (once, ~1 minute)
- **[Part 2 — Build a whole story](#part-2--build-a-whole-story-end-to-end)** — one command, three decisions from you
- **[Part 3 — Build part by part](#part-3--build-part-by-part)** — run one stage at a time, which is how you'll work most days
- **[Part 4 — The other tools](#part-4--the-other-tools)** — critics on demand, the linter, the canon, cost control

---

# Part 1 — Install

Open **Settings → Plugins**, then:

1. **Add → Add marketplace**
2. Paste `https://github.com/bijit-create/LBD-Story.git`
3. Install **Pal lbd**, toggle it on

**Check it worked:** type `/` — you should see `/lbd-run` and `/lbd-review`. Open the plugin's page and you should see **3 skills** and **5 agents**.

**Getting updates:** when Bijit pushes a change, an **Update** button appears on the plugin page. Click it. That's how canon lines and fixes reach you.

---

# Part 2 — Build a whole story, end to end

## Before you start: get the input right

This is the step that decides output quality. You need **four** columns per skill from the Content Master:

| Skill Code | SWBAT (Formal) | Child-Friendly | Common Misconception |
|---|---|---|---|
| MT02A02_L01_S07 | SWBAT feel and differentiate flat vs. curved surfaces. | I can say cube has flat, ball has curved surface. | Thinks dice also curved. |
| MT02A02_L01_S08 | SWBAT classify shapes with only flat surfaces. | I can say cube has only flat surfaces. | Includes cone. |
| MT02A02_L01_S09 | SWBAT classify shapes with only curved surfaces. | I can say ball has only curved surface. | Says cylinder. |
| MT02A02_L01_S10 | SWBAT classify shapes with both flat and curved surfaces. | I can say cone has both flat and curved. | Misses cylinder. |

**Where the fourth column lives:** `Content Master Math Grades 1 to 5 CG PAL 2.5.xlsx` → sheet **`Master Curriculum G1-G5`** → column **`Common Misconceptions (Error Stories)`**.

Why it matters: that column is where the child's *before-belief* comes from. Give it, and those misconceptions become the designed errors of the activity — one design move kills all four. Withhold it, and the pipeline guesses what a child already thinks, which is exactly what makes output generic.

Also useful if you have them: the **grade**, the chunk's **Main Teaching Goal**, and what the **previous chunk** already taught.

## Run it

Save your rows to a file (say `A2-skills.md`) and run:

```
/lbd-run "A2-skills.md"
```

Or paste the rows straight after the command. Either works.

## Decision 1 — pick the cut

You get **three different readings** of the same skills. Real example from these four skills:

| | Shift it teaches | Cut | Cost it admits |
|---|---|---|---|
| **A** | "flat/curved is a fixed fact about the shape" → "it depends which part is touching the ground" | ramp + push → behaviour sort → naming pass | Most expensive to build; needs real slide/roll physics |
| **B** | "I decide by whether it looks round" → "count the kinds of surfaces; there are three bins" | flat-card test → two bins fail → third bin | Teaches surface type as fixed to the object — wrong later |
| **C** | "my only words are round / not-round" → "I have words for *parts* and can say how many" | name → count aloud → justify with "because" | Needs audio; penalises shy children for something that isn't maths |

**Read the costs, not the benefits.** Every candidate will sound good in its "what this buys" line. The cost line is where the real information is — one of these admits *"an assessment that simply asks 'does a cone have flat surfaces' will look no better after this than after a cheaper build."* That's the kind of thing you need to know before choosing.

You can pick one, ask for a hybrid ("take A's ramp but B's three-bin ending"), or reject all three and say what's missing.

## Decision 2 — approve the LPs

One LP per chunk. Each comes back with three independent verdicts:

- **mute test** — delete every word from the activity; does a child still learn it?
- **misconception check** — can the child actually *make* each documented error on this screen?
- **fragility check** — is there an art choice that would break or invert the maths?

If two or three critics fail an LP, it rebuilds the activity rather than rewording it. Read the verdicts, approve, or send one back with a reason.

## Decision 3 — pick the world

A menu of 2–3 worlds with premise sketches and honest pros and cons. **It will not choose for you.** After you pick, the reason gets want-tested (remove the activity — do the characters still have a reason to be doing that thing?) and the storyboard gets counted by a script.

## What you end up with

Chunks with shifts · one LP per chunk with verdicts · one story covering **all** the LPs, with a seven-column storyboard · a list of anything a human still has to decide.

---

# Part 3 — Build part by part

**This is how you'll actually work most days.** The full flow is for a fresh LO. Usually you have something already and want one piece done or redone.

Each stage is a skill you can run on its own. Just ask in plain words — the skills are written to pick up on it. If you want to force one, type `/` and pick it from the list.

## A. Chunk only

> "Chunk this LO for me." *(paste the skill rows)*

**You get:** 1–4 chunks, each with a shift (before-belief → after-belief), a verb, anchors, the misconceptions line, and flags.

**Save it.** Copy the output into `A2-chunks.md`. The next stage needs it, and you don't want to regenerate — chunk cuts aren't perfectly repeatable, so a re-run may give you a different cut.

**Want the three-candidate menu without the full flow?** Ask for it:

> "Give me three different readings of this chunk — contingency, taxonomy, and vocabulary-first — using the shift-diverger agent."

## B. LP only

> "Write the LP for this chunk." *(paste one chunk, or point at the file)*

**One chunk in, one LP out.** If you have three chunks, that's three separate runs. Don't ask for all three at once — the skill is built for one, and bundling produces thin LPs.

**Then check it yourself:**

> "Run the mute-test-critic and misconception-critic on that LP."

**If the mute test fails**, the usual cause is the maths object: a still picture where the concept needs something the child *sets* and the world *answers* (a ramp, a balance, a container). Ask for a dynamic object and regenerate — don't try to fix it with better wording.

## C. Story only

> "Write the story for these LPs." *(give it every LP for the teaching goal)*

**Important — bring all the LPs.** One teaching goal = one story = all its activities. Hand over one LP when there are three and you get the wrong reason and two homeless activities. The skill will stop and ask if the count looks short.

It will present the world menu and wait for your pick.

## D. Fix one part of an existing story

You don't have to regenerate a story to change one thing.

> "The reason is lock-shaped — the belt jamming is a chore, not a want. Rewrite Step 4 using engine 1, play produces the phenomenon. Leave the storyboard alone for now."

> "Screens 12–18 have two dialogue lines each. Split them, keep everything else."

> "Re-dress Activity 1 for Village Chronicles instead of Sea Voyage. Maths unchanged."

## E. Grade something without changing it

```
/lbd-review "path/to/anything.md"
```

Works on LPs, storyboards, and hand-made work. **Changes nothing** — it reports.

## Passing work between stages

Keep one folder per teaching goal:

```
MT02A02_L01_A2/
  01-skills.md      ← the four columns from Content Master
  02-chunks.md      ← chunking output
  03-LP1.md         ← one per chunk
  03-LP2.md
  04-story.md       ← the storyboard
```

Then every stage is just: *"here's `02-chunks.md`, write the LP for chunk 1."* Files beat re-pasting, and they beat regenerating.

---

# Part 4 — The other tools

## Call any critic on demand

The five agents work on anything, any time — not just inside `/lbd-run`:

| Ask for | What it does |
|---|---|
| `mute-test-critic` | Strips every word from an activity, judges if it still teaches. Defaults to FAIL. |
| `misconception-critic` | Checks each documented child error is makeable on screen and answered |
| `fragility-critic` | Names the art choice that would break or invert the maths |
| `want-test-critic` | Removes the activity — does anyone still have a reason? |
| `shift-diverger` | One candidate reading from one framing; run several for a menu |

> "Run fragility-critic on this LP before I send it to design."

Use `fragility-critic` **twice** — once on the bare LP, once after story dressing. Dressing is where the maths object actually gets broken.

## The storyboard linter

Counting, not judgement. Run it on any storyboard:

```
python "<plugin>/scripts/lint_storyboard.py" "04-story.md"
```

Checks: one spoken line per scene · 12-word ceiling · no blank cells · screen 1 carries an objective not a question · scene budget (45 for Grades 1–3, 70 for 4–8). Exit clean means clean.

Add `--per-screen` for the stricter reading (one line per *screen* rather than per scene). Try both — it shows you the cost of that rule before you commit to it.

## Feed the canon — this is how it gets better

`canon.md` inside the story skill holds approved exemplars and rejected patterns. **A rule narrows what the model produces; an example moves it.** The canon already carries the Trash Playground hook (approved) and the jammed-conveyor premise (rejected), and both visibly change what comes out.

**When you reject something and say what you wanted instead, that pair is worth a line.** Send it to Bijit:

> Rejected: "the vault won't reseal until every treasure is sealed" — conscription, not a want.
> Instead: they were already playing on the slide; testing the junk is more of the same fun.

He commits it, you click **Update**, and it never happens again for anyone.

**Vague feedback can't become a canon line.** "This feels off" is unusable. "This teaches the label, not the idea" is a permanent fix.

## World consistency across an LO

One LO = one world and one cast, for every story under it. If a story already exists for your LO, the world is decided — say so up front and it'll skip the menu. If you don't know, ask for the shipped-story list; the skill will ask you for it too.

## Keeping the cost down

`/lbd-run` spawns 7–10 agents. That's the price of an independent judge and it uses real quota. Cheaper habits:

- `/lbd-review` costs a fraction of `/lbd-run` — use it far more often
- Run stages separately (Part 3) and only re-run the stage you changed
- Save outputs to files so you never regenerate to get something back
- For a quick one-off, just ask for the thing — no command needed

---

# Known limits — read before you judge it

- **It drafts; you decide.** The goal is to spend your judgement on choosing and rejecting, not on rewriting from scratch.
- **Chunk cuts aren't perfectly repeatable.** Same LO twice can give a different cut. Once you approve one, save it and reuse it — don't re-derive.
- **Two rules disagree** on one dialogue line per *scene* vs per *screen*. Default is per scene; `--per-screen` for the other. Team's call.
- **"Feel" SWBATs need a substitution.** Several SWBATs say "feel and differentiate", and there's no touch on a tablet. The pipeline will substitute something (a ramp, a test-card) and flag it — check you're happy with the substitution.
- **The critics can be over-strict.** They default to failing when uncertain. A FAIL is a prompt to look, not a verdict you must obey. `/lbd-review` has a "not a problem" section for exactly this.

# If something looks wrong

Be specific. *"This activity teaches the label, not the idea"* becomes a canon line and stops recurring. *"This feels off"* cannot.
