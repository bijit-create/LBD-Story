---
name: digital-chunking
description: Group micro-skills from one Learning Objective into 1–4 teachable chunks. Each chunk gets one verb (move, group, compare, sort, match, recognise, place) and a list of skills that belong together. Trigger phrases — "auto-bucket these skills", "bucket this LO", "sub-group this chunk", "split into chunks", "group these skills", "how should these skills be grouped", "run step 0". Also trigger when the user pastes skill codes with SWBATs and child-friendly phrasings, or has just locked a Skill Block. Output records verb, topic, member skills (with role labels for combined ones), origin, and reason per chunk; flags set-aside skills and missing wrap-up groups. Do NOT use for chunking proper (use pal-chunking), activity design, story choice, or LBD interactions.
---

<!-- writing-rule -->
## Writing rule

**The reader is a stranger, and the vocabulary is not yours to choose.**

Use the curriculum sheet's own words in everything you write for children — the shift, the topic, the rounds, the title, the dialogue. If the sheet says **surface**, write surface. If it says **face**, write face. If it says **corner**, do not write vertex. Never coin a livelier synonym for something the curriculum already names: an invented word reads like a unifying idea and is really a second vocabulary the child must learn, appearing in none of their materials. If the sheet has no word for what you need, flag it rather than inventing one.

In anything a colleague reads, use ordinary English — no internal shorthand (shift, cut, engine, lint, adversarial, fragility, chunk, LP, section numbers, bare skill codes).

Full statement and the real failures behind this: `WRITING.md` at the plugin root.

# Digital Chunking

## What this does

Takes a list of micro-skills from one Learning Objective and groups them into 1–4 teachable chunks. Each chunk has one verb describing what the child does on screen, and the skills that belong together.

## What you start with

A list of skills. Each skill has:

- A skill code (like `MT01A03_L02_S05`)
- A SWBAT (Students Will Be Able To — the formal sentence about what the child can do)
- A child-friendly sentence (a simple version a child would understand, like "I can tell which toy is big and which is small")
- Often, a **common misconception** from the curriculum sheet's "Common Misconceptions (Error Stories)" column (like "Thinks dice also curved"). If the input you were given doesn't include this column, ask for it — it is in the Content Master, and it is where the before-belief for Step 0 comes from.

## What you end with

A list of groups. We call each group a **chunk**. Each chunk has:

- **The shift** — what the child believes before, and what they believe after. This is the chunk's Main Teaching Goal.
- **One verb** — the thing the child does on screen, chosen to *produce* the shift
- A short list of skills that belong together

Everything downstream reads the shift first: the LP has to build an experience that produces it, and the story has to make the child want it.

## The verbs you can use

Choose the verb for each skill from this list. These seven are the only ones allowed:

- **move** — child drags or pushes something across the screen
- **group** — child collects things into a pile or container
- **compare** — child looks at two things side by side and picks one (which is bigger, longer, heavier)
- **sort** — child puts things into different boxes based on a property
- **match** — child pairs one thing with another (a coin with its value, a toy with its model)
- **recognise** — child sees something and identifies it (taps the cube, names the line)
- **place** — child drags something into a specific labelled spot (a cube into a cube-shaped hole)

If a skill doesn't fit any of these, write it down and check with someone. Don't invent new verbs.

---

## The steps

### Step 0 — Write the shift before you choose any verb

For each idea you can see in the SWBATs, write two lines:

- **Before** — what a child of this grade believes walking in. Write a *belief*, not an absence. "Round things always roll and flat things never do" is a belief. "Does not know about surfaces" is not a belief — it says what the child lacks, not what the child thinks.
- **After** — what they believe walking out, in words a child could say. "It depends on how you put it down."

Write both lines plainly. See **How to write it** below before you write them.

Where to find the *before*, in order:

1. **The curriculum's own misconception column.** Each skill usually carries one ("Thinks dice also curved", "Includes cone", "Says cylinder"). These are three-word shorthand — expand each into the full belief behind it: "Thinks dice also curved" expands to "the child decides round-or-flat from the shape's overall look, so a dice with printed dots reads as not-flat." Read them first; infer only where the column is blank.
2. The "catch the mistake" skills in the input, which name real errors.
3. The gap between what the SWBAT says and what a 7-year-old would guess.

**Kinds of shift.** Prefer the first when the material supports one:

| Kind | Example |
|---|---|
| **Schema-shift** — the child's model of how something works changes | "A shape rolls because it is round" → "A shape rolls when a curved surface is touching the ground" |
| **Capability-shift** — the child can do something they couldn't | can't count past 20 → can |
| **Notation-shift** — the child can read or write the symbol for something they already do | shares fairly → writes `12 ÷ 3` |
| **Fluency-shift** — reliable and fast where it was slow | counts on from 7 without recounting |

"The same idea with bigger numbers" is **not** a shift — that is one chunk getting harder inside itself.

If you cannot name a *before*, you probably have a procedure rather than a concept. Say so on the `Flag:` line and carry on.

**The shift serves the SWBAT — it never replaces it.** The SWBAT decides *what* the child must end up able to do. The shift decides *how they get there*. If your shift would leave a SWBAT untaught, the shift is wrong — rewrite it. Where a SWBAT's stated method would work against the shift, keep the SWBAT, sequence the shift first, and note it on the `Flag:` line so the curriculum team can see it.

> **Worked case — MT02A02_L01.** The SWBATs say "classify 3D shapes by surface type." Verb-first reads that as `sort` and builds three bins (Flat / Curved / Both). Three bins teach the child that a shape's surface type never changes — a cone belongs in the Both bin and stays there. But a cone slides when it rests on its flat base and rolls when it rests on its curved side. Shift-first names that: what the shape does depends on which surface is touching the ground. The classifying SWBAT is still taught, as the wrap-up chunk, after the child can tell flat surfaces from curved ones. Nothing is dropped. Only the order changes.

### Step 1 — Choose the verb that produces the shift

Read the SWBAT for each skill. Then ask: **what would the child have to do for the before-belief to fail?** Pick the verb from the list above that does that.

A few examples to anchor:

- "Identify a cube" → **recognise** (child sees the cube and says what it is)
- "Drag the cube into the cube-shaped hole" → **place**
- "Roll the ball on the table" → **move**
- "Tell which pencil is longer" → **compare**
- "Put sticks into long and short piles" → **sort**
- "Pair this coin with its rupee value" → **match**

Write the verb beside each skill code.

**One caution.** Sorting is usually a *wrap-up*, not a teaching move — a child can only sort by a property once they can already tell that property apart. If your shift is about learning the property itself, `sort` is the wrong verb for this chunk; it belongs to a later one.

**Never change a verb to make the arithmetic work.** The verb is chosen by one question only: what would make the before-belief fail? If the right verb creates a rough join at Step 6, or pushes you past four chunks at Step 9, **keep the verb** and report the problem. A chunk whose verb was bent to smooth a transition or hit a count teaches the wrong action, and no later stage can undo it.

### Step 2 — Put skills together that share a verb and a topic

Two skills go in the same group when both are true:

- They have the same verb
- They are about the same topic (coins, notes, 3D shapes, lines, lengths, weights, and so on)

If the verbs are different, the skills go in different groups.
If the topics are different, the skills usually go in different groups.

**One exception.** When several skills all teach the *same idea* across different examples — like "count edges of a cube," "count edges of a cuboid," "count edges of a sphere" — put them in one group. The idea is the same. Only the example changes.

### Step 3 — Combine smaller skills into bigger ones

Some skills are smaller pieces of bigger skills. If a smaller skill can happen on the same screen as a bigger skill — as part of the same activity — put it inside the bigger skill's group.

Two common cases:

1. **Naming or reading the symbol goes with seeing the thing.**
   - Big skill: "Recognise a ₹1 coin."
   - Smaller skills: "Name the coin," "Read the ₹ symbol."
   - In one activity, the child taps the coin, the system says "one rupee," the symbol "₹1" appears. All three skills are exercised on one screen. Combine the smaller two into the big skill's group.

2. **Doing the action goes with identifying the action.**
   - Big skill: "Identify objects that roll."
   - Smaller skill: "Demonstrate rolling on a table."
   - In one activity, the child taps the ball, watches it roll, and learns to identify rolling. The doing is part of the recognising. Combine.

Don't combine when the smaller skill needs its own separate activity — when it would need a different screen with a different action the child must do.

After combining, note for each combined skill which "role" it now plays in its new group (naming role, action role, symbol-reading role, and so on).

### Step 4 — Set aside skills that don't need their own group

Some skills are too small or too specific to anchor their own activity. They still get used — but only as feedback when the child gets something wrong. Look for these:

- **"Catch the mistake" skills.** Examples: "Identify when someone shows the wrong coin." These work better as feedback messages ("Oops, that's a ₹2 coin, not a ₹1 coin") than as their own activity.
- **Very narrow skills** that can't fill a full activity on their own.
- **Skills that can't be taught through hands → eyes → words** (the child first does it with their hands, then sees a picture of it, then reads or hears a name for it). If the skill is too thin to support all three, set it aside.

Write down each skill you set aside, with one line saying why.

### Step 5 — Count the groups you have left

After Step 3 (combining) and Step 4 (setting aside), count the groups that remain. That number is your starting count for how many chunks you'll produce.

### Step 6 — Check whether the child can move smoothly from one group to the next

Put the groups in the order they would be taught. For each pair of groups that sit next to each other, ask: can the child move from this group to the next without getting confused?

The transition is smooth when:

- Both groups use the same verb (only the topic changes), OR
- Both groups are about the same topic (only the verb changes)

The transition has a bump when:

- The verb changes AND the topic changes — the child meets a new action on a new topic with nothing in common with what came before

Mark each transition as smooth or bumpy.

### Step 7 — Add a connecting group only if Step 6 found a bump

If Step 6 found a bump between two groups, you need a small group between them that eases the change. This connecting group:

- Uses a verb different from both its neighbours
- Helps the child cross from the verb and topic on one side to the verb and topic on the other
- May include a small skill you make up (not from the input list). When you do this, mark it clearly as "made up to connect groups."

If Step 6 found no bumps, skip this step.

### Step 8 — Add a wrap-up group if needed

If you have more than one group, check whether any of them already brings everything together at the end. If none does, you may need to add a final group that asks the child to use the earlier skills together.

- If one of the input skills already plays this role (a skill that says "match the real object to the model," "classify objects across categories," or similar), let it anchor the wrap-up group. No need to make anything up.
- If no such skill exists but the bundle clearly needs a wrap-up, write down "wrap-up missing" and surface it. Don't invent one silently.

### Step 9 — Check your work

Run through this checklist. If any check fails, fix the problem before writing your output.

- **Shift check.** Every chunk has a shift written as before → after, in a child's words. No chunk's shift is "the same idea with bigger numbers."
- **Verb-serves-shift check.** For each chunk you can say in one line how the verb produces the shift. If you can't, the verb is wrong — go back to Step 1.
- **Every SWBAT still taught.** The shift changed the route, not the destination. Any SWBAT the shift argues against is kept, sequenced, and noted on the `Flag:` line — never silently dropped.
- **Count check.** You have 4 chunks or fewer. If you have more, go back to Step 3 and combine more, or Step 4 and set aside more. **If you are combining only to hit the number, stop** — write "this LO needs N chunks" and give the reason instead. Grouping by count rather than by pedagogical logic is the named failure mode of this step.
- **No verb was bent to fit.** Check each verb against its shift one last time. If any verb was chosen to smooth a Step 6 join, avoid a Step 7 connector, or stay under the count cap, put the right verb back and report the overflow. The cap is soft; the verb is not.
- **Verb check.** Each chunk has exactly one verb from the seven-verb list.
- **No skill is forgotten.** Every input skill has a recorded place — either anchored to a chunk, combined into another skill's chunk (with role noted), or set aside (with reason).
- **No new content.** No chunk introduces an operation or topic that the input SWBATs didn't include.
- **Made-up skills flagged.** Any small skill you invented in Step 7 is clearly marked "made up to connect groups."

When all checks pass, write out the chunk list.

---

## How to write it — plain and concrete

Everything you write here is read by people who were not in the room: the LP designer, then the story writer, then the illustrator. They cannot ask you what you meant. A line that can be read two ways will be read the wrong way by someone.

**Rules for every line you write:**

1. **Full sentences, one idea each.** Not fragments strung together with dashes.
2. **No metaphor, no wordplay, no clever phrasing.** "Pointy bits are just how shapes look" reads nicely and means something different to each reader. "Every shape has corners" means one thing.
3. **Name the real objects and the real numbers.** Write "a cube has 8 corners, a cone has 1, a ball has none" — not "a shape can have 8, or 1, or none."
4. **No shorthand the reader has to unpack.** Do not write "load-bearing", "the absence case", "the crux", "the special case". Say what happens and say what goes wrong.
5. **Write beliefs as sentences a child could say out loud.** If a Grade 2 child could not say the sentence, rewrite it.

6. **Use the curriculum's own words. Never invent a better one.** The SWBAT column and the child-friendly column already contain the exact vocabulary this child will meet — in the lesson, on the worksheet, in the test, from the teacher. If the sheet says **surface**, write surface. If it says **face**, write face. If it says **corner**, do not write vertex.

   A vivid invented word feels like good design and is not. It is a word the child has to learn twice, that appears nowhere else in their materials, and that no teacher will use when the child asks a question.

   > **Real failure.** A run of this LO invented *"pieces of skin"* for surfaces, because it wanted one image covering both halves of the goal, and then carried it through four chunks, every shift, and the activity title — *"Where one piece of a shape's skin ends."* The sheet said "surface" and "face" throughout. Nothing was gained and a whole vocabulary was imposed.

   When you genuinely need to distinguish *the whole outside* from *one bounded part of it*, the curriculum has already done that: **surface** is what a part is made of, flat or curved, and **face** is one whole part you can cover. "A face is one surface of the shape" needs no invention.

   If you truly cannot express the idea in the sheet's words, that is a finding — write it on the `Flag:` line and say which word is missing. Do not quietly coin one.

**The shift — bad and good:**

> **Bad:** "every shape has corners — pointy bits are just how shapes look" → "a corner is where edges meet; a shape can have 8, or 1, or none"

> **Good:** "Every shape has corners. All shapes have some." → "A corner is the sharp point where two edges meet. A cube has 8 corners. A cone has 1. A ball has none at all."

**A flag is an instruction to a person, not a note to yourself.** Give it three parts: **what to do**, **which skills it applies to**, and **what breaks if it is ignored.**

> **Bad:** Flag: within-chunk sequence is load-bearing — if the zero and apex cases come first, there is no expectation left to break.

> **Good:** Flag: The order inside this chunk is fixed. Teach S21 and S22 first (cube and cuboid, 8 corners each). Then teach S23 (sphere and cylinder, 0 corners). Then teach S24 (cone, 1 corner). Reason: the child has to expect 8 corners before meeting a shape that has none. If S23 or S24 is taught first, this chunk becomes four separate facts to memorise instead of one idea.

---

## Output format

Produce one statement per chunk in this form:

**Chunk N — Shift:** `<what the child believes now>` → `<what they believe after>`
**Chunk N (verb):** topic — what the child does, why these skills belong together. Anchors: `<skill codes>`.
**Chunk N — Misconceptions:** `<skill code>: <the curriculum's misconception, expanded into a full sentence>` — one per skill that has one.

The pieces:

- **`Shift`** — the chunk's Main Teaching Goal: the change in the child's head, before → after, in a child's words. **Write this first; the verb follows from it.**
- **`Misconceptions`** — the curriculum's error stories for this chunk's skills, each expanded from shorthand into a full sentence a stranger can act on. The LP designer builds the error/feedback table (Section 3c) directly from these — the chunk must carry them because downstream stages never go back to the master sheet.
- **`Chunk N (verb)`** — chunk number, with the anchor verb in parentheses
- **`topic`** — the idea the chunk teaches
- **`— what the child does, why these skills belong together`** — one breath: the activity and the reason
- **`Anchors: <codes>`** — the skill codes the chunk is built around, at the end

If skills were combined into the chunk with a role (Step 3), note them in the body, e.g., `(S15 combined as division-fact layer)` or `(S31, S33, S35 combined as action layer)`.

If a chunk was made up to connect groups (Step 7), add `Origin: made up to connect groups.` at the end of that chunk's statement.

After the chunk statements, list anything set aside or flagged:

- **Set aside:** `<skill code> — <one-line reason>` for each set-aside skill (one line, semicolons between)
- **Flag:** `<issue> — <explanation>` (e.g., "wrap-up missing — no input skill consolidates the chunks")

### Minimal output skeleton

```
Chunk 1 — Shift: <before-belief> → <after-belief>
Chunk 1 (<verb>): <topic> — <what child does, why these skills belong>. Anchors: <codes>.

Chunk 2 — Shift: <before-belief> → <after-belief>
Chunk 2 (<verb>): <topic> — <what child does, why these skills belong>. Anchors: <codes>.

Set aside: <code> — <reason>; <code> — <reason>.
Flag: <issue> — <explanation>.
```

Filled in:

```
Chunk 1 — Shift: "Round things always roll. Flat things always slide.
                  It depends on what the object is."
                → "It depends on which surface is touching the ground.
                   The same cone slides on its flat base and rolls on
                   its curved side."
Chunk 1 (move): how 3D shapes move on a surface — the child puts a shape at the
  top of a ramp and pushes it, then turns the cone and the cylinder onto their
  other surface and pushes again. Seeing one object do two different things is
  what changes the child's belief. Anchors: MS07, MS08, MS09, MS10.
Chunk 1 — Misconceptions: MS07: the child judges round-or-flat from the shape's
  overall look, so a dice with printed dots reads as not-flat. MS08: the child
  puts the cone with the only-flat shapes because it stands still on its base.
  MS09: the child calls the cylinder only-curved because its side is curved.
  MS10: the child misses that the cylinder has both, because its flat ends are
  small compared to its curved side.

Flag: MS07-MS10 say "classify 3D shapes by surface type". Do not build a
  three-bin sort as the teaching activity for this chunk. Reason: bins teach
  that a shape's surface type never changes, but a cone slides on its base and
  rolls on its side. Keep the SWBAT and teach it as the wrap-up chunk, after
  the child can tell a flat surface from a curved one.
```

---

## The chunk must be self-contained

Downstream stages (LP generation, then LBD design) work from the chunk alone — they do not go back to the master sheet to look up the individual SWBATs. This means the chunk's description has to carry enough content on its own for someone to understand what the child should learn, what they should do, and why the skills group together.

Anchors (skill codes) are identifiers for tracking, not pointers for content lookup. The substance lives in the `topic` and the `what the child does, why these skills belong` body of the statement.

If the description is too thin to support downstream design without a SWBAT lookup, the description needs rewriting at the auto-bucketing step — not pushed onto the LP designer to fill the gap.

Good (self-contained):
> Chunk 1 (recognise): Size words in their plain form — big/small and thick/thin — child looks at an object and names the size word that fits; same idea applied to two vocabulary pairs. Anchors: S01, S04.

Bad (too thin; pushes work downstream):
> Chunk 1 (recognise): Size words. Anchors: S01, S04.

---

## Worked examples

Four end-to-end walkthroughs live in `references/worked_examples.md`. Read them when:

- You're unsure how to handle the Step 2 "same idea, different examples" exception — see **Example 1** (edges on 3D shapes).
- You're trying to decide whether a smaller skill should combine into a bigger one — see **Example 3** (money: naming + symbol-reading) and **Example 4** (rolling/sliding: action layer).
- You're not sure when a skill should be set aside vs. anchor its own chunk — see **Example 3** (catch-the-mistake skills as feedback) and **Example 4** (wrap-up via a sort skill).
- You can't tell whether the bundle needs a wrap-up chunk — see **Example 2** (wrap-up already in input) vs. **Example 3** (wrap-up missing, flag it).

Always read at least one example whose shape matches the bundle you're working on before producing your output.
