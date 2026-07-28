# How to use this — for the pod

## 0. One-time setup (5 minutes)

You need **Claude Code**. Any of these works:
- claude.ai/code (in the browser — nothing to install)
- the desktop app
- the CLI in a terminal

It is not available in ordinary claude.ai chat, because chat cannot run the critic agents.

Then run these two, once:

```
/plugin marketplace add https://github.com/bijit-create/LBD-Story.git
```
```
/plugin install pal-lbd@convegenius-pal
```

Check it worked: type `/` and you should see **`/lbd-run`** and **`/lbd-review`**.

---

## 1. Try it on something you already have (do this first)

Before running anything new, point it at work that already exists — a storyboard or LP you or someone else made, even by hand:

```
/lbd-review "path/to/your-storyboard.md"
```

It changes nothing. It reports what the critics catch. Ten minutes, and you will know whether the critics are finding real problems or being fussy.

**Good first target:** one of the July storyboards. If the critics flag the things you already knew were wrong with it, they are working.

---

## 2. Get your input ready

This is the step people skip, and it is the one that decides output quality. You need **four** columns per skill — the fourth is the one that gets forgotten:

| Skill Code | SWBAT (Formal) | Child-Friendly | Common Misconception |
|---|---|---|---|
| MT02A02_L01_S07 | SWBAT feel and differentiate flat vs. curved surfaces. | I can say cube has flat, ball has curved surface. | Thinks dice also curved. |
| MT02A02_L01_S08 | SWBAT classify shapes with only flat surfaces. | I can say cube has only flat surfaces. | Includes cone. |

**Where the misconception column lives:** `Content Master Math Grades 1 to 5 CG PAL 2.5.xlsx` → sheet **`Master Curriculum G1-G5`** → column **`Common Misconceptions (Error Stories)`**.

Why it matters: that column is where the child's *before-belief* comes from. Without it the pipeline has to guess what a child already thinks, and guessing is exactly what makes output generic. With it, the misconceptions become the designed errors of the activity.

Two ways to hand it over: paste the rows straight into the chat, or save them to a file and pass the path.

---

## 3. Run one teaching goal

```
/lbd-run <paste your skill rows here, or a path to them>
```

It runs three stages and **stops for you three times**. These are decisions, not confirmations — it will wait.

### Checkpoint 1 — pick the cut

You get **three different readings** of the same skills, each with a shift (what changes in the child's head), the chunks that follow, what it buys, and **what it costs**. For example, one candidate might teach that surface type depends on how a shape is resting; another might teach the three-bin classification straight. They are genuinely different products.

Read the costs, not just the benefits. Pick one, ask for a hybrid, or reject all three and say why.

### Checkpoint 2 — approve the LPs

One LP per chunk. Each arrives with three independent verdicts:

- **mute test** — delete every word from the activity; does a child still learn it?
- **misconception check** — can the child actually make each documented error on this screen?
- **fragility check** — is there an art choice that would break or invert the maths?

If two or three critics fail an LP, it rebuilds the activity rather than patching the wording. Read the verdicts and approve, or send one back.

### Checkpoint 3 — pick the world

A menu of 2–3 worlds with premise sketches and honest pros and cons. **It will not choose for you.** After you pick, the reason gets tested (remove the activity — do the characters still have a reason to be doing that thing?) and the storyboard gets checked by a script that counts dialogue lines and words.

---

## 4. What you get

- Chunks, each naming the change in the child's head
- One LP per chunk, with three critic verdicts attached
- One story covering **all** the LPs, with a seven-column storyboard
- A list of anything a human still has to decide — curriculum conflicts, uncertain face counts, cross-chunk questions

---

## 5. When *not* to use `/lbd-run`

The full flow spawns roughly 7–10 agents. That is the price of having an independent judge, and it uses real quota.

For a quick single job — "chunk this one LO", "write me an LP for this chunk" — just ask for it in plain words, or use the skill directly. The skills work on their own; the flow is for when you want the checking.

---

## 6. Make it better every time you use it

**When you reject something and say what you wanted instead, that pair is worth keeping.** Tell Bijit, and it gets added to `canon.md` inside the story skill.

This is not admin — it is the mechanism. A rule only narrows what the model produces; an example moves it. The canon already carries the Trash Playground hook (approved) and the jammed-conveyor premise (rejected), and both visibly change what comes out. Every review you do can add one line and improve everyone's copy permanently.

---

## Known limits — worth knowing before you judge it

- **It drafts; you decide.** It is not trying to replace your judgement, it is trying to spend it on choosing instead of rewriting.
- **Chunk cuts are not yet perfectly repeatable.** Running the same LO twice can produce a different cut. Once you approve a cut, keep it — do not re-derive it.
- **Two rules disagree on one point:** one dialogue line per *scene* versus per *screen*. The default is per scene. Add `--per-screen` to `/lbd-run` or `/lbd-review` if the team decides otherwise.

## If something looks wrong

Say so specifically — "this activity teaches the label, not the idea" beats "this feels off". The specific version becomes a canon line and stops it happening again. The vague version cannot.
