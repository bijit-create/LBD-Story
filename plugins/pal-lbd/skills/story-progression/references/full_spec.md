# Story Generation — Process Spec (World × LP → Story)

*The step that turns a built world plus a teaching goal's set of LPs into a story with embedded LBDs.*
*Pipeline position: digital-chunking → lp-generation → **story generation (this step)** → design/dev handoff.*

---

## 1. What this step does

You start with two things that already exist:

- **A world** — one of the seven built Story Worlds, fully specified in its **World Bible.** A World Bible has seven fields:

  | Field | What it is | Example |
  |---|---|---|
  | **Essence** | The world's one-line theme / core feeling. Every story must honour it. | "Thinking together is the real magic" (Gogo); "mission-driven responsibility" (City 2050) |
  | **Rules & Limitations** | The hard limits — what can **never** happen in this world. | No villains; nothing urgent; never magical; magic only through Gogo |
  | **Key Locations** | The recurring settings a story can open in, and the source of the props you dress the maths in. | Palace Hall, Greenhouse, Spooky House, Fruit Stall |
  | **Characters** | The cast and how each behaves — appearance, traits, dialogue style, catchphrases. Supplies the reasoner, foil, helper, and problem-source. | Kabir, Tara, Gogo; Agni, Neel, the Wizard |
  | **Beats** | The world's usual story skeleton — the ordered narrative moments, including where the LBD slots in. | "Problem discovery → Gogo appears → … → LBD → funny exit" |
  | **Palette** | The world's signature colours, plus the functional colours for buttons/UI. | Earthy gold/rust/deep-purple (Gogo); cool blue night (Mysteria) |
  | **Sound** | The world's background music and its character / sound-effect cues. | Desert + genie theme (Gogo); creaks, bats, owls (Mysteria) |
- **A teaching goal's LPs** — every Learning Progression for the chunks of one teaching goal. (A teaching goal is a sub-unit of an LO; the larger LO spans several teaching goals / several stories.) Each LP is the bare-bone LBD (LBD v1) for one chunk/micro-skill, with its World Variables (Section 4) left blank.

You produce **one story** that embeds those LBDs in narrative, fills every LP's World Variables, and hands off to design/dev.

**The unit is fixed: one story = one teaching goal = its chunk-LBDs, sequenced in pedagogical order.**

The hierarchy is **LO ⊃ teaching goals ⊃ chunk-LBDs**: an LO is large and is delivered across several stories; each story carries one teaching goal; each teaching goal is one coherent progression, and its chunk-LBDs are that progression's steps. (Example: the Gogo Toy Room — equal groups → repeated addition → multiplication — is one teaching goal of three chunk-LBDs, only a slice of the larger multiplication LO.)

So the story's job is to motivate, sequence, and dress those LBDs — it is the connective tissue between them, not a free-standing narrative that happens to contain math.

**Inputs**
- Chosen world (World Bible).
- The teaching-goal statement + its micro-skills/chunks (one slice of a larger LO).
- The set of LPs (one per chunk), each with Sections 1–3 complete and Section 4 blank.

**Output**
- One story (storyboard table *or* storybook + LBD handoffs — see §6), with every LP's Section 4 filled and the LBDs slotted in.

---

## 2. The core principle — layer, don't blend

World and LP do **not** get mixed into one creative soup. They occupy **different layers**, and the production format keeps them in different columns:

| Layer | Source | Where it lives in the storyboard |
|---|---|---|
| **Skin** — characters, setting, props, dialogue, tone, animation | The **world** | *Scene Description, Visual Assets, Narration/Dialogue, OST* (left columns) |
| **Mechanics** — the manipulative, the demo→practice rounds, the error/feedback, answer options | The **LP** (Section 3) | *Interactivity, Feedback & Scaffolding* (right columns) |
| **Bridge** | Both | *On-Screen Text* |

So the job is **fill-in, not invention**: take the LP's Section 3 verbatim into the mechanics columns, and use the world to fill Section 4 (the World Variables) into the skin columns. Keep the math exactly as the LP specifies; change only its dressing.

---

## 3. The seven-step process

### Step 1 — Confirm the teaching goal and order the chunks
Identify the **one teaching goal** this story carries (a slice of the larger LO), and gather all LPs for its chunks. Then order them.

**The ordering logic (taken from the stories studied):**
1. **Prerequisite before what depends on it** — you count before you compare; you make equal groups before you add them; you recognise a ten before you make a ten.
2. **Smaller / simpler range before larger** — count to 10 before count to 20.
3. **Do-it-physically before write-it-as-a-symbol** — act out the quantity, then show the number, then the symbol (more / less / =).
4. **General case before special case** — compare by the tens digit first, then handle the harder "tens are equal, look at the ones" case.

Two real orderings:
- *Count & compare to 20*: count→10 → count→20 → match the numeral → compare more/less → equal sets.
- *Recall & count to 20*: recall 1–9 → 0 as "nothing" → spot a ten → make a ten.

This order is the story's spine. Then decide the **layout** (see §4): either give each chunk its own activity (e.g. the three walls = three Acts), or let all the chunks share one activity that gets harder each round (e.g. the maze of doors). Both work — pick whichever fits the story.

### Step 2 — Choose the world's motivating premise (the engine)
The world's core premise must *manufacture a natural need* for the teaching goal's math. This is the single most important creative move.
- **Fantasy/magic worlds** → a magic-limitation: *"magic alone can't fix this — you must do the math."* The math becomes a **gate** (refill the wall, open the door, free the Wizard). Magic transports and frames, but never solves.
- **Realistic worlds** → an everyday social need: fair sharing, festival prep, "who has more?", a small mishap.

Write one sentence: *"In this world, the child must [target skill] because [world reason]."*

### Step 3 — Cast the roles (per story, not per world)
Every story runs on the world's **competent-reasoner + foil** duo, plus optional helper/mentor and a problem-source. Casting is decided **per story** — the same world can swap who's the hero.

| Role | Function | Examples seen |
|---|---|---|
| **Doer (embodied by the user)** | The child role-plays *as* this character and performs the taps/drags. Can switch scene to scene. | Tara, Kabir, "as Maale"/"as Gopu" |
| **Reasoner** | Calm, competent; frames the logic, scaffolds, points to what matters. | Kabir, Gopu, Agni, Neeli, Pari |
| **Foil** | Anxious or impulsive; **voices the learner's confusion or makes the wrong move out loud** — this is how the LP's misconception becomes dialogue. | Neel ("More power? How do we know?"), Tara (rushes), Pikoo, Aaru |
| **Helper/Mentor** *(optional)* | Appears when stuck; delivers the conceptual hint. Often the world's magical/wise figure. Omit if not needed. | Gogo, Noori, Maya, Mr. Sweet Tooth, Prof Duster |
| **Problem-source** *(world-dependent)* | Triggers the disruption. | Mr. Giggles, an accident, a cracked drum, a domino slip |

Use the World Bible's character names as the canonical target. (Shipped stories drift — Maale/Gopu vs the bible's Monty/Jhumru — but new stories should use bible names.)

### Step 4 — Dress each LP's manipulative and frame (fill Section 4)
For every LP, convert Section 3's bare math object + frame into world props, using the World Bible's Key Locations and palette.

- **Math object dressing** — counters→gems / bananas / ladoos / coins; the manipulative becomes a world object. **Structure must survive** (the LP's decoration-sensitive flag governs this): a ten-frame stays a grid even when it's a "coin frame"; equal-group slots stay visible even on a "magic wall."
- **Frame dressing** — the graphic organizer becomes a world structure: wall sections, baskets, gated doors, coin frames. Use the bibles' "keep the centre clean for activities" provision — the manipulative sits in a cleared focal zone.
- A test (from lp-generation): *if a teacher drew this on a chalkboard, would the math still be visible?* If only the decoration makes the structure readable, re-dress it.
- Dressing may **add a compatible sub-mechanic** if it doesn't fight the math (e.g. coloured gems adding a "red-with-red" sort on top of equal-grouping) — but never one that obscures the target concept.

### Step 5 — Build the narrative skeleton (motivate → solve → restore)
This is the constant deep structure across all worlds — *not* the World Bible's literal beat list (bibles are loose guidance; fidelity varies). Lay the story out as:

1. **Open in the everyday/calm** at a Key Location (establish world, tone, the duo).
2. **Disruption** — the problem surfaces (accident, magic glitch, Giggles, a plea, a mishap). The foil typically triggers or first notices it.
3. **Motivate the need** — frame why the math must be done (the engine from Step 2).
4. **For each chunk, in order:**
   a. *(Optional) demo/training mini-beat* — a guided "you do one, I do the rest / 9 and 1 more makes 10" gradual-release moment.
   b. **The LBD** for that chunk (Section 3, dressed). Success **unlocks** the next step (gate opens, wall glows, basket fills).
5. **Restore + celebrate** — the world returns to flow; the opening problem is resolved (Tara healed, magic back, monkeys fed, Wizard freed).
6. **Tonal close** — world-identity flourish: a song, "Ho-ho!", a comic callback (Mysteria's "I forgot I could do that!"), confetti. Math-neutral.

You can borrow the World Bible's beats for the world's usual tone and the kinds of events it tends to use, and the order they usually happen in — but the skeleton above is what every story actually follows.

### Step 6 — Join each setup to its LBD, and keep it getting harder
- **The join (where the story hands over to the activity).** Try to make the switch happen *inside the story* rather than as an abrupt cut — let the world object turn into the activity. In Mysteria the two door-numbers "float forward and grow larger… and settle into the activity layout." End every setup with a clear way in: an inline tap/drag, or a **Button** ("Let's count the dots!") that opens the LBD.
- **Keep the difficulty climbing** across chunks and rounds — bigger quantities, bigger groups, and a step up in how the maths is shown (count → compare → equal; equal groups → repeated addition → multiplication). The conceptual order from Step 1 already sets this direction; just make sure each new LBD is a notch harder than the last.

### Step 7 — Voice the feedback and hints from the LP
Take the LP's Section 3c (error table) and 3d (hints) and **render them as character dialogue + on-screen feedback**, keeping the LP's rules:
- Keep the **target word** (don't swap "thinner" for "narrower"); refer only to **on-screen objects**.
- Make ✅/❌ gentle and world-toned: sparkle + chime on correct; bounce-back + funny sound + "Oops! Try again" on wrong; pulse/nudge on inactivity.
- The **conceptual hint at 2 errors** is spoken by the cast's reasoner or helper ("Try again — each part needs three gems"; "Count again — five groups of four").

---

## 4. Layout — how many LBDs?

The teaching goal's chunks can be laid out two ways. Choose per story:

| Layout | When | Example |
|---|---|---|
| **Separate Act-LBDs** | Chunks are distinct skills that each deserve their own activity; supports a journey/quest or a multi-stop setting. | Gogo Toy Room (3 walls), Jungle Fruit Festival (count/compare/equal Acts), Kabir's Journey (4 gated LBDs) |
| **Round-progression in one LBD** | The sub-skills are facets of one comparison/operation; a single mechanic with escalating rounds covers them. | Mysteria Doors of Power (tens → ones → symbols as maze-door rounds) |

The **narrative-to-LBD ratio is free**: Mysteria wraps a single LBD in ~40 story screens; Jungle's Fair is lean. Both ship.

---

## 5. Per-world casting & dressing quick reference

Use the World Bible for full detail; this is the at-a-glance fill-in.

| World | Engine (why math is needed) | Duo (reasoner / foil) + helper | Dressing palette for manipulatives & gates | Non-negotiable rules |
|---|---|---|---|---|
| **City 2050** | Tech dysfunction to set right — clear thinking, never force | Ira / (Byte as scanner) + Prof Duster | City props, modular buildings, market goods; "scan reveals the problem" | No magic, no villains, no urgency, "dysfunction not destruction" |
| **Gogo & Friends** | Magic alone can't solve it — Gogo's magic frames, the child does the math | Kabir / Tara + Gogo (instrument) | Palace/bazaar/treasure props, ladoos, coins, gems, gated doors | No modern objects; magic via Gogo; (bible: "Gogo never gives answers" — see §7) |
| **Jungle Jamboree** | Everyday jungle need — sharing, feeding, fixing, together | Gopu / Maale (+ Tina) + Noori (optional) | Bananas, fruits, drums, baskets, vines; nature-as-objects | Never magical; family not hierarchy; nothing urgent; not preachy |
| **Magic Storybook** | Real-world snag → book portal → solve inside Treat Town → apply back | Madhav / Aanya + Mr. Sweet Tooth (guide/translator); Magicbook portal | Candy/treat props; real-room props; book as launch device | Teleport+book trigger mandatory; magic only in Treat Town; no villains |
| **Mysteria** | Spooky mystery, magic unpredictable — solve by thinking, never force | Agni / Neel + Maya / Wizard; Mr. Giggles = problem-source | Doors, scrolls, potions, mirrors; "power/more" = bigger number | Not horror; perpetual night; no urgency; problems never solved by force |
| **Village (Apnapur)** | Everyday village problem — shared care; adults guide, don't solve | Pari / Aaru + adults/fillers; Gudiya the goat | Village props, market goods, farm/canal, household items | Adults guide not solve; no villains; joke is the misunderstanding, never the person |
| **Sea Voyage** | Self-inflicted everyday chaos — notice the pattern, restore order | Neeli / Pikoo + per-location helpers | Sea props, shells, ship-mall goods, café items | No villains; chaos self-inflicted; **math never named**; rewards are achievements |

---

## 6. Output format

Two valid formats; pick to match your design/dev handoff.

**A. Integrated storyboard table** — one sheet, one row per scene. Columns separate world from LP:
`Act | Scene | Scene Description | Visual Assets | Narration/Dialogue | On-Screen Text | Interactivity | Feedback & Scaffolding` (+ optional `Reference File`).
LBD rows are marked `LBD n` where the activity slots in. Best when interaction is woven through the narrative.

**B. Storybook + LBD handoffs** — prose screens with a header (`Grade / LO / Skill / Micro-skills`), each Act ending in a **Button** that launches an externally-specified LBD (`LBD n Handoff`). Best when the LBDs are built as separate modules.

Either way: **header binds the story to Grade / LO / Skill Code**; the LBD is a **modular insert**, not bespoke per story.

---

## 7. Bible-vs-practice notes (watch-outs)

- **Beat fidelity varies.** Bible-aligned content (Mysteria, newer Jungle) follows the World Bible beats closely; older Gogo storybooks use their own quest structure. Follow the §5 deep skeleton always; treat the bible's beat list as the world's usual tone and events, not a fixed script. New stories *should* align to the bible.
- **"Gogo never gives answers" is aspirational.** In shipped Gogo stories, Gogo teaches (introduces 5×4, says "9 and 1 more makes 10"). Decide your standard: if the bible rule is binding, push the teaching to the *reasoner* (Kabir) and keep Gogo to hints + transformation.
- **Character names drift.** Use bible names (Monty/Jhumru/Tez), not shipped variants (Maale/Gopu/Tina).
- **Glow/UI magic ≠ story magic.** "Never magical" worlds still use glow/sparkle as interface cues; that's fine. Don't let UI glow imply real magic inside a realistic world.

---

## 8. Pre-ship checklist

- [ ] One story = one teaching goal; all the goal's chunk-LPs are present and in pedagogical order.
- [ ] World premise manufactures a natural need for *this* teaching goal's math (Step 2 sentence written).
- [ ] Roles cast: doer (embodied), reasoner, foil; helper/problem-source as needed.
- [ ] The foil voices the learner's confusion/error somewhere before each LBD.
- [ ] Every LP's Section 4 filled: manipulative dressing, frame dressing, characters, story trigger, story exit, world rules.
- [ ] Manipulative structure survives the dressing (chalkboard test); sits in a cleared focal zone.
- [ ] Each LP's Section 3 math is preserved exactly (no math changed, only skin).
- [ ] Narrative skeleton present: calm → disruption → motivate → (demo→LBD per chunk) → restore → tonal close.
- [ ] Each LBD has a launch point (inline interaction or Button); the hand-over happens inside the story where possible.
- [ ] Difficulty climbs across chunks and rounds (bigger quantities, harder representation).
- [ ] Feedback voiced from the LP: target words kept, on-screen only, gentle ✅/❌, 2-error conceptual hint by reasoner/helper.
- [ ] World hard rules honoured (no villains/urgency/force; world-specific bans); flourishes are math-neutral.
- [ ] Header binds Grade / LO / Skill Code; LBDs are modular inserts.

---

## 9. One-line summary

**For one teaching goal (a slice of the larger LO): sequence its chunk-LPs in teaching order, let the world's premise manufacture the need for that math, cast the world's reasoner+foil duo, dress each LP's bare manipulative into world props without breaking its structure, and string the LBDs on a calm → disruption → motivate → solve-per-chunk → restore skeleton — keeping the math (LP) and the skin (world) in separate layers throughout.**
