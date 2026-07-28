---
name: lp-generation
description: Turn one chunk (output of digital-chunking) into a one-page Learning Progression (LP) — a design spec for a bare-bone Learning by Doing activity (LBD). The LP describes the math, the activity flow, the manipulative, and the error/feedback table — but NOT story, world, or characters (those come in story progression). Trigger phrases — "write the LP for this chunk", "generate an LP", "turn this chunk into a lesson progression", "design the LBD spec", "draft a bare-bone LBD", "make the LP". Also trigger when the user pastes a chunk (verb, topic, description, anchors) and asks what to build next, or has just finished digital-chunking. Use this skill whenever the user mentions LP, lesson progression, or LBD design, even if they don't say "LP" explicitly. Do NOT use for chunking (use digital-chunking), story design, or LBD v2 (the story-dressed version).
---

<!-- writing-rule -->
## Writing rule

**The reader is a stranger, and the vocabulary is not yours to choose.**

Use the curriculum sheet's own words in everything you write for children — the shift, the topic, the rounds, the title, the dialogue. If the sheet says **surface**, write surface. If it says **face**, write face. If it says **corner**, do not write vertex. Never coin a livelier synonym for something the curriculum already names: an invented word reads like a unifying idea and is really a second vocabulary the child must learn, appearing in none of their materials. If the sheet has no word for what you need, flag it rather than inventing one.

In anything a colleague reads, use ordinary English — no internal shorthand (shift, cut, engine, lint, adversarial, fragility, chunk, LP, section numbers, bare skill codes).

Full statement and the real failures behind this: `WRITING.md` at the plugin root.

# LP Generation

## What this skill does

**One chunk in → one LP out.** Run this skill once per chunk. If three chunks need LPs, run the skill three times — one LP per run. Never produce multiple LPs in one run.

You will write a **Learning Progression (LP)** — a one-page plan for a single screen-based learning activity. The activity is called a **Learning by Doing activity (LBD)**.

The LP describes the math, the screen flow, and the responses to wrong answers. It does **not** describe the story, the world, or the characters. Those are added later, in a separate stage.

## What you start with

**One chunk** — a small bundle of skills that someone has already grouped together. The chunk has four parts:

- **Action verb** — what the child does on screen. One of seven: move, group, compare, sort, match, recognise, place.
- **Topic** — what the chunk is about.
- **Description** — what the child does, and why these skills go together.
- **Skill codes** — short identifiers like `MT01A02_L03_S05`.

The description must answer three questions:

1. What does the child do on screen?
2. What specific concept is being taught?
3. Why do these skills belong together?

If any of these is missing, **stop and send the chunk back** to whoever wrote it. Don't try to fill the gap yourself.

## What you produce

A one-page LP with four sections, filled in this order:

| Section | Holds |
|---|---|
| 1. Anchor | The basic facts: action verb, topic, what the child will learn |
| 2. Pedagogical Foundation | Three lines: what the child must already know, what is being taught, what comes next |
| 3. The Bare-bone LBD | The screen design itself (most of the work) |
| 4. World Variables | Placeholders for the story team to fill in later |

## When to read which reference file

The skill below is a walkthrough. The reference files hold the depth — open each one **only when its section sends you to it**.

| Reference file | Open when |
|---|---|
| `references/verbs.md` | You're in Section 1 and need to pick the action verb |
| `references/graphic_organizers.md` | You're in Section 3a and need to pick the frame |
| `references/feedback_rules.md` | You're in Section 3c (error responses) or 3d (hint timings) |
| `references/lbd_framework.md` | You need detail on activity phases, parts, or zoom levels |
| `references/worked_examples.md` | **Always read this first** — three complete LPs in the size/thickness vocabulary area |

**If this is your first LP, read `references/worked_examples.md` end-to-end before doing anything else.** It will show you what a finished LP looks like.

---

# Section 1 — Anchor

Write five things:

- **Skill codes** — copy from the chunk.
- **Topic** — copy from the chunk.
- **The shift** — copy from the chunk, unchanged: *`<what the child believes now>` → `<what they believe after>`*. This is your target. Section 3 has to produce it.
- **Action verb** — pick one of the seven (open `references/verbs.md`).
- **What the child will learn** — one sentence: *"After this LBD, the child can ___."*

If the chunk has no shift, it came from an older run. Write one yourself from the SWBATs before going on — Section 3 cannot be checked without it.

The action verb is what the child does on screen with their finger (sometimes called the **mechanical verb**). What the child will learn is the understanding they take away (sometimes called the **conceptual verb** or **intended learning**). These two can be the same. Sometimes they differ — when they do, write both.

Read `references/verbs.md` for:
- The seven verbs and what they mean.
- How to choose between similar-looking verbs (like "tap", "drag", "count").
- The rule: one verb per LBD, and how to spot when a second verb is sneaking in disguised as something else.
- The exception: activities that split into Parts (Part A, B, C, D) can have a different verb per Part.

---

# Section 2 — Pedagogical Foundation

Three lines:

1. **Prerequisites** — what the child must already know to start.
2. **Concept being taught** — the specific concept this LBD teaches. If the screen shows other examples or opposite examples alongside it, list them too.
3. **Next step** — what skill or concept comes next in the curriculum.

That's the whole section. Three lines.

---

# Section 3 — The Bare-bone LBD

This is most of the work. Four parts: 3a, 3b, 3c, 3d.

## 3a. Math object and frame

Pick two things:

**Math object** (also called a **manipulative**) — the visual thing that teaches the math by its shape or structure. Common examples:
- number line (shape teaches magnitude and order)
- base-10 blocks (sizes teach place value)
- counters (each one is one unit)
- ten-frame (shape teaches groups of ten)
- fraction strips (lengths teach parts of a whole)
- balance scale (shape teaches weight comparison)
- clock face (shape teaches time)
- coins (size/colour teach currency value)

Those are all **still objects** — their *shape* does the teaching. Some concepts are not about shape but about what happens, and a still object cannot carry them. For those, use the second kind:

**Dynamic math object** — the child sets one thing, and the world answers with a law. The concept *is* the link between the two. Examples:
- ramp + which surface is resting on it (contact surface → rolls or slides)
- balance scale + what you put on each pan (mass → tilt)
- container + pouring (volume → level)
- number line + how big a jump you choose (step size → where you land)

Two rules for a dynamic object:
- **Name the variable the child controls, and the law that answers.** "Child chooses which face rests on the ramp; the world answers by rolling or sliding." If you can't write that sentence, it isn't a dynamic object.
- The variable must be the thing the concept is about. In the 3D-shapes case, *orientation* is the variable. Making *which bin* the variable teaches surface-type-as-a-fixed-property — the opposite idea.

**Frame** (also called a **graphic organizer**) — the structured layout the math object sits in. Pick one of the eleven standard frames in `references/graphic_organizers.md`, or write "none" if the math object stands alone.

**Rules:**

1. Use the bare math form only. Don't decorate with story content here — that goes in Section 4.
2. The math object must do the teaching, not the decoration. Two tests — **run the one that fits your object, and always run the mute test:**

   - **Chalkboard test** (still objects). If a teacher drew it on a chalkboard with a pen, would the math still be visible? If only the decoration makes the structure visible, the math is hidden. *Note: a dynamic object cannot be drawn on a chalkboard — rolling has no still picture. Don't fail a dynamic object on this test; use the mute test instead.*
   - **Mute test** (every object, no exceptions). **Delete every spoken and written word from the activity. Does it still teach?** If the child pushes the shape and it visibly rolls, then re-rests it and it visibly slides, they learn with the sound off. If all that's left is objects and unlabelled bins, the words were doing the teaching and the object is not carrying the math. Rebuild it.

   **The mute test asks about the concept, not the vocabulary.** A target word cannot survive being deleted — that is not what is being tested. The question is whether the *distinction the word names* is visible without it: in silence, can the child tell the two cases apart and act differently on them? If yes, the activity passes, and the word is then free to do its real job, which is naming something the child can already see.

   The mute test is the gate. An LP that fails it is not ready, however clean the rest is.
3. Flag the math object as **decoration-sensitive** if any decoration choice in Section 4 might hide the structure. Example: a place-value chart dressed as a row of houses keeps the columns visible (safe). The same chart dressed as scattered beach illustrations loses the columns (problem — flag it).

   **Two traps worth checking by name, because both have been missed in review:**

   - **The shape of a surface, not just its texture.** "No bumps" is not enough. A ramp dressed as a slide, gutter or half-pipe is smooth and shallow and still breaks a sliding activity: a cube resting in a trough bridges on two bottom edges, rocks, and can tumble. When the maths depends on how something rests, constrain the *cross-section* as well as the finish. Conversely, don't over-flag: a felt-covered crate keeps its crisp edges and slides fine, so restrict the flag to silhouette and edge geometry and leave surface finish to the story team.
   - **Never dress an object as the thing it is a counter-example to.** If the activity exists to show that a cube slides, do not dress the cube as a dice — a dice is the object a child knows you *roll*, so the picture argues against the demonstration before it starts. Same trap: a sphere dressed as a panelled football shows seams that look like bounded flat faces on the one object whose surface must read as continuous.
4. T-chart is for TWO categories only. For three or more, write "labelled bins with N categories".
5. If the math object doesn't fit the action verb, pick a different one.

## 3b. Screen flow

Two phases:

**Demo phase** (sometimes called the Tutorial) — the system shows the child what to do. A character on screen performs the action; the world responds; then a voice names what happened.

**Order inside the demo: the world answers before any voice names.** Action → visible result → *then* the word. Not the word first. `"It slid — this surface is flat"` said *before* the child has seen a flat surface slide is instruction wearing an activity's clothes; said *after*, it is a name for something they just watched.

**Words baptize; they never introduce.** Hold the target vocabulary until the child has met the pattern — after they have seen the same object behave two ways, or after two correct predictions. Then the word labels something they already own.

**The child does the judging, not the screen.** This is the failure that hides best, because everything else about the activity can be excellent. Ask of every round: *would a child who holds the wrong belief do anything differently here from a child who holds the right one?* If the answer is no, the round teaches nothing — it just performs the answer.

Two real examples, both from activities that were otherwise well built:

- A shape is pushed down a ramp and the screen sticks a "flat" tag on whichever face was resting. A child certain the dice is curved makes exactly the same two taps as a child who knows better. The tag was the system's judgement, not the child's.
- The child paints each surface and the paint arrives already colour-coded, blue for flat and red for curved. The child counts pieces; the software classifies them.

**The fix is to make the child commit before the world answers.** A prediction tap, a bet, a choice of bin *before* the push, a goal the child has to satisfy by choosing a surface. Then the belief becomes an action on screen — which also makes it reachable by the error table, which is where the curriculum's documented misconceptions get answered. `references/verbs.md` explicitly allows predict → act → watch as **one** activity; it is not a second verb.

**Practice phase** (sometimes called Independent) — the child does it alone. Plan 4 to 10 rounds.

Each round must change at least one of:
- The content (a different number, object, or set)
- The help level (less narration, fewer hints)
- The complexity (more items, faster timing, distractor items added)

**Specify the bridge between phases.** What does the child see between the end of the demo and the start of practice round 1? Pick one: same screen continues, fresh setup appears, or a "now you try" cue.

**For each round, write three things:**

1. What the child sees when the round starts
2. What the child does (the action verb)
3. What changes on the screen as a result

The screen at the end of round N is the screen at the start of round N+1.

**Rules:**

1. The starting screen must show what action is expected — a target to tap, a labelled slot, a question, a missing piece. Test: if the child would need a parent or teacher to say "now do X" to know what to do, the screen has failed.
2. The action must produce a change the child can see, on the same screen — a glow, a snap, a label appearing, a counter moving. Hidden changes don't count.
3. If a round needs the child to practise **two different skills** (like "sort first, then count"), that's actually two activities. Split the LBD.

   **This is about two skills, not two taps.** One loop on one object is a single action, even when it takes several taps. All of these are one activity:
   - predict → act → watch what happens
   - act, then act again on the same object with one setting changed (rest the cone on its base, push; re-rest it on its side, push again)
   - act → the world answers → correct and re-act

   Splitting these apart is what breaks a dynamic object: the child never gets to see the same thing behave two ways, which is the whole lesson. Ask: *is the child practising a second skill, or still working the same one variable?* Only the first is a second LBD.

For activities with more phases (Demo, Guided, Independent, Mixed), or activities split into Parts (Part A, Part B, etc.), or activities that zoom in and out — see `references/lbd_framework.md`.

## 3c. Error and feedback table

Read `references/feedback_rules.md` first.

**Start from the misconceptions the chunk carries.** The chunk's `Misconceptions:` line holds the curriculum's real error stories for these skills ("the child puts the cone with the only-flat shapes because it stands still on its base"). Each one must appear in this table as a wrong action the screen makes possible — if the screen gives the child no way to make the curriculum's own documented mistake, the screen is not testing the thing that goes wrong, and 3b needs rework. If the chunk has no misconception line, ask for the curriculum's "Common Misconceptions (Error Stories)" entries before inventing your own.

Then list every additional wrong action the screen makes possible: picking the wrong one in a two-choice tap; missing a target in a "tap all the X" task; tapping the wrong category in a sort; off-by-one; tapping the middle of a side instead of a corner; reversing "bigger" with "smaller"; and so on. For each, write three things:

| What the child did wrong | What this suggests about their thinking | The kind of response to show |
|---|---|---|

Write the **kind** of response, not the exact words. The LBD designer writes the specific lines round by round.

**Rules:**

1. Repeat the target word. If teaching "thinner", the response says "thinner" again — not "narrower". A synonym is just another unknown word for the child. Use a visual (arrow, animation, side-by-side comparison) to show what "thinner" means.

   **This rule governs the whole LP, not just the feedback lines.** The target words come from the chunk's SWBATs and child-friendly phrasings, and they are the words the child meets in the lesson, on the worksheet and in the test. Use them in the topic, the intended learning, the round descriptions, the LP's own title — everywhere. Do not coin a livelier synonym for a thing the curriculum already names: if the sheet says **surface**, write surface; if it says **face**, write face; if it says **corner**, do not write vertex. An invented word reads as a unifying idea and is really a second vocabulary the child has to learn, present in none of their materials. If the curriculum's words genuinely cannot express the design, flag it rather than inventing one.
2. Refer only to objects on the current screen. Don't say "fits in your hand" or "like one page" — those don't generalise to every object.
3. For words about size, length, weight, area, or capacity: in the first rounds, the difference between objects must be at least 2× (the "big" item is at least twice the "small" one) AND the objects must be the same kind (don't compare a small elephant to a big mouse).
4. Capture only wrong actions the child takes on screen. Deeper math misunderstandings need a separate research-backed library — not in this section.

## 3d. Hint timings (when the child gets stuck)

For inactivity, not wrong answers. **Never auto-complete the answer** — the child must remain the one who acts.

**In the LP output, write only two things:**

1. *"Standard hint ladder applies."* — and nothing else about the standard ladder. Do not restate the 5s/10s/2-errors/3-errors timings. They live in `references/feedback_rules.md`. Copy-pasting them in every LP wastes the LBD designer's time.
2. **Conceptual hint at 2 errors** — one line, written for this LBD.

That's the entire Section 3d output. Two lines.

---

# Section 4 — World Variables

Things this LP does NOT decide. List them as placeholders for the story team:

- **Math object dressing** — how the math object will look in the world (counters as marbles? as candies? as coins?)
- **Frame dressing** — how the frame will look (place-value chart as train carriages? as shelf bins?)
- **Characters** — names for the instructor and the reasoner (the framework calls these the "instructor character" and "reasoner character"; see `references/lbd_framework.md`)
- **Story trigger** — the story moment that opens this activity
- **Story exit** — the story moment that closes it
- **World rules** — theme constraints ("must use food", "must be fantasy")

Don't fill these in. The story team does.

---

# Checklist before writing the LP

- **Shift copied into Section 1, and Section 3 produces it?** Say in one line how the activity turns the before-belief into the after-belief.
- **Only the curriculum's vocabulary?** Scan the whole LP — title, topic, intended learning, rounds, feedback — for any word naming a maths thing that does not appear in the chunk's SWBATs or child-friendly lines. If you find one, replace it with the sheet's word or flag that the sheet lacks a word for it.
- **Does the child do the judging?** For each documented misconception, name the round and the action where a child holding that belief would visibly do something different. If you cannot name one, the screen is performing the answer — go back to 3b.
- **Is every documented misconception reachable?** Watch for *omission* errors ("misses the cylinder") in particular: a round that hands over one object and demands one placement can never express leaving something out. Omission needs a round showing several objects with a **Done** button, so that finishing without acting is possible.
- **Mute test passed?** Words deleted, the activity still teaches.
- **World answers before any voice names, and target words held until the pattern is met?**
- One action verb only?
- One-sentence "what the child will learn" written (no "and" joining two cognitive actions)?
- Action verb and concept written separately if they differ?
- All four sections present?
- Section 2 has Prerequisites / Concept being taught / Next step?
- Math object from a standard list (or flagged)?
- Frame from the canonical 11 (or "none", or flagged)?
- Math object marked decoration-sensitive if any dressing could hide it?
- T-chart used only when there are exactly 2 categories?
- 4 to 10 rounds planned?
- Each round has: starting screen → action → result?
- Demo-to-practice bridge specified?
- Feedback refers only to what's on screen?
- Target words repeated in feedback, not replaced with synonyms?
- For size/length/weight/area/capacity: at least 2× contrast and same-kind objects in early rounds?
- Hint timings use the standard; conceptual hint after 2 errors is written?
- World variables named but not filled?
- Fits on one page?

When all checks pass, write the LP.

---

# The LP must stand on its own — but don't restate the references

Two rules that work together:

**Include everything LP-specific.** The LBD designer will read the LP and nothing else — they won't open the chunk or the master skill list. The LP must contain every decision specific to this one chunk.

A section is complete if the LBD designer can act on it without asking: *"Which shape?"*, *"Which number?"*, *"What does the child see?"*, *"What does the feedback say?"*. If any of those questions remain unanswered, **rewrite the section before moving on**. Don't push the gap downstream.

**Don't restate the references.** Anything that is the same for every LBD — the seven action verbs, the eleven frames, the standard hint ladder, the five jobs of good feedback — lives in the reference files. Do NOT copy any of it into the LP output. The LBD designer reads each reference once; they don't need it pasted into every LP. Restated content is noise that hides the LP-specific decisions.

In short: write the LP-specific content fully; point to the reference files for everything standard.

**Good (the LBD designer can build from this):**
> Demo — child sees one hexagon with corners unmarked. Child taps each corner. Each tapped corner glows; counter ticks 1 → 6; the label "Hexagon — 6 vertices" appears.

**Bad — too thin (the LBD designer would have to invent the details):**
> Demo — child taps the corners.

**Bad — restates the reference (noise that hides the LP-specific content):**
> Hint ladder — use the standard hint ladder in references/feedback_rules.md (5s pulse → 10s ghost demo → conceptual hint at 2 errors → 3-error tutorial fallback). Conceptual hint at 2 errors: …
>
> Just say: *"Standard hint ladder applies."* Then write the conceptual hint at 2 errors. Nothing else.

---

# When sections need to loop back

Parts 3a, 3b, 3c bounce on each other:

- The action verb doesn't fit the math object → go back to 3a and pick a different math object.
- The screen flow shows the wrong verb is in use → go back to Section 1 and pick a different verb.
- The error feedback shows the starting screen of a round is unclear → go back to 3b and fix that round.

The design is settled when 3a, 3b, and 3c all agree.

---

# Final output

A one-page LP for **the one chunk** you started with. Four sections. This becomes **LBD v1** — the bare-bone version. The story team picks up Section 4 (the World Variables) and turns LBD v1 into **LBD v2**, the final shippable version.

If more chunks need LPs, run the skill again with the next chunk. **One run = one chunk = one LP.** Never bundle multiple chunks into one run.
