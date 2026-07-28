# Story — *The Mosaic Wall* (City 2050)

**Format:** Storybook + LBD handoffs (Spec §6, Format B)
**World:** City 2050 — Ira & Byte keep the city running; calm responsibility, never magic, never urgent.

---

## Header (binds story → curriculum)

| Field | Value |
|---|---|
| **Grade** | 3 |
| **LO** | MT03A02_L01 — Recognise polygons by their parts (sides and vertices) |
| **Skill codes** | Sides: S19, S20 (straight-sides), S21 (no-sides contrast) · Vertices: S22, S23 (vertex = where two sides meet) |
| **Teaching goal (this story)** | Recognise the parts of a polygon — count straight sides to name a shape and tell a polygon from a circle (Act 1); count corners and know a vertex is where two sides meet (Act 2) |
| **Chunk-LBDs** | LBD-1 (recognise sides) → LBD-2 (recognise vertices) |
| **Layout** | Two separate Act-LBDs (Spec §4) — distinct skills, each with its own counter, name-slot, and hint ladder |

---

## Story design record (Steps 1–3)

**Chunk order (Step 1).** Sides before vertices — prerequisite, and unusually tight here: LBD-2's definition ("a vertex is where two sides meet") only resolves once "side" already exists from LBD-1. LBD-1's circle no-sides contrast stays folded inside Act 1.

**Engine sentence (Step 2).** *In City 2050, the child must recognise polygons by counting their sides and corners because the panels of the City Square's mosaic wall have popped out of their slots — and each panel only drops back into place when it is correctly named by its number of straight sides (Act 1), then locked in by confirming its corners (Act 2). The round dish among them has no sides to count, so it is not a panel and must be set aside.* No magic, no danger — the wall has simply stopped working, and clear counting sets it right.

**Cast (Step 3).**

| Role | Character | Job in this story |
|---|---|---|
| Doer (embodied by child) | the player, working at the wall console | performs every tap/count |
| Reasoner | **Ira** | frames the logic, models the first count, gives the conceptual hint |
| Foil | **Byte** | the literal scanner-robot; **over-reacts and miscounts out loud** — voices the LP's errors (double-counts a side, taps the round dish, in Act 2 counts sides when asked for corners) |
| Helper | **Professor Duster** | forgetful genius; pops up with a gadget that re-traces a side or a corner when the player is stuck |
| Problem-source | the mosaic wall's diagnostic glitch, found by Byte's scan |

**Schema-fragility guard (Steps 4 & World rules).** The panels are flat geometric tiles with hard, machine-cut edges and sharp corners — City 2050's modular look does this naturally. No bevelling, no rounding "for cuteness." The circle contrast is a round signal-dish, visibly curved, with no countable edge. UI glow is allowed (interface cue), but nothing in the wall is ever magical.

---

# STORYBOOK

> Screens are prose. World-skin lives in the narration; the math (LP mechanics) lives only inside the LBD handoffs that the Buttons launch.

### Screen 1 — Open (calm, City Square)
Morning light over City 2050. Ira and Byte stroll into the City Square, where a huge **mosaic wall** of coloured panels usually shows the city's map. Ira's necklace gives a soft glow — a job has come in. "Looks quiet enough," she says.

### Screen 2 — Byte scans (disruption)
Byte rolls up to the wall and runs a scan. *Bzzt.* Half the panels have popped out of their slots and are floating loose in front of the wall; the map is broken into blank grey holes. "SYSTEM FAULT," Byte announces, a little too loudly. "Panels everywhere! Should I push them all back fast?"

### Screen 3 — Motivate the need
"No pushing," says Ira calmly. "Each slot only takes the right *shape* of panel. The wall sorts a shape by **how many straight sides it has** — that's how it knows the panel's name. If we count the sides on each loose panel, the wall will know where it belongs." Byte's scanner blinks: "Counting. I can count. Probably."

### Screen 4 — Demo mini-beat (gradual release)
Ira lifts the first loose panel — a five-sided one — and holds it up. "Watch. I touch each straight side once." She traces them: one… two… three… four… five. "Five straight sides — the wall calls this a *pentagon*." A grey slot lights up and the panel clicks home. "Now you try the rest. Tap each straight side, then the wall names the shape."

### Screen 5 — Hand-over to Act 1
The wall console slides forward and the loose panels settle into a counting layout — one panel at a time, a side-counter beside it, an empty name-slot. (Byte mutters, "I'll help count," which is exactly what we're worried about.)

> **▶ Button: "Count the sides — fix the wall!"** → launches **LBD-1 Handoff** (below)

### Screen 6 — Act 1 resolves
Panel after panel clicks back into the wall as the player names each by its sides — and the round signal-dish is set aside, because it has no sides to count and is not a panel at all. The city map is taking shape again. Byte scans: "Shapes correct. But the panels are only *resting* in their slots — not locked."

### Screen 7 — Motivate Act 2
Ira nods. "To lock a panel, the wall checks its **corners** — every place where two sides meet. Count the corners on each panel and the wall bolts it down for good." Byte: "Corners. Right. Those are the… straight bits?" Ira: "Those are the sides, Byte. A corner is where two sides *meet*."

### Screen 8 — Hand-over to Act 2
The console reappears; each panel shows up with its corners unmarked and a corner-counter beside it.

> **▶ Button: "Count the corners — lock them in!"** → launches **LBD-2 Handoff** (below)

### Screen 9 — Restore
Every panel locks with a soft *clunk*. The mosaic wall lights up whole again — the full city map glowing across the Square.

### Screen 10 — Close (quiet, world-signature)
Byte runs a last scan. "System restored. Map online." No fireworks — just Ira giving Byte a small high-five as the two head home. "Good counting," she says. "I counted *some* of it," Byte admits. End.

---

# LBD-1 HANDOFF — Recognise Sides of Polygons

*Modular insert. Mechanics are LP LBD-1, Section 3, unchanged. Section 4 below is filled with City 2050 skin.*

### Mechanics (from LP — preserved exactly)
- **Operation:** tap-to-count. Child taps each straight side once; counter ticks; the side-count names the shape.
- **Hands→eyes→words:** tap a side (E) → side highlights straight + counter ticks (I) → side count names the shape, spoken/displayed (S).
- **Rounds (~6):** R1 pentagon (sides far apart, slow counter); R2–4 triangle / hexagon / octagon (count varies so naming depends on counting, not recall); R5–6 polygon-vs-dish on one screen ("Which one is the panel?"), R6 using the octagon so "lots of straight sides" still reads as different from "one curved edge."
- **Difficulty climb:** side-count rises across rounds; contrast rounds interleaved.

### Section 4 — World Variables (filled)
| Variable | Fill |
|---|---|
| **Manipulative dressing** | Each polygon is a flat **mosaic wall-panel** with hard machine-cut straight edges, one panel per round (pentagon anchor; triangle/hexagon/octagon across rounds). Sides stay visibly straight and separately tappable. The circle contrast is a round **signal-dish**, visibly curved, no countable edge. |
| **Graphic-organizer dressing** | The side-counter is the **wall console read-out** ("Sides: __"); the name-slot is the **empty wall slot** that lights and accepts the panel when the count resolves. Single-panel focus stays; console sits in a cleared focal zone. |
| **Characters** | Ira (asks, names the shape, models R1). Byte (the foil — see feedback below). |
| **Story trigger** | "Each slot only takes the right shape; the wall names a shape by its straight sides — count them so each panel knows where it belongs." |
| **Story exit** | Panels named and clicked into slots; round dish set aside as "not a panel." Transition to locking the corners (LBD-2). |
| **World constraints** | Panels = crisp straight-edged tiles (City 2050 modular look — no bevel, no rounding). At least one clearly curved no-sides object (the signal-dish) present for the contrast. Schema-fragility flag: if a panel's corners are rounded or its sides curved for style, the straight-side definition collapses — keep edges crisp and straight. UI glow allowed; no magic. |

### Feedback & hints — voiced (LP 3c/3d, target words kept)
- **Double-taps a side (over-counts):** counted sides stay lit; console read-out doesn't advance. Byte: "I already counted that one!" Ira: "Right — find a straight side that isn't glowing yet."
- **Misses a side / stops early:** the uncounted side pulses. Ira: "There's one more straight side here — count it too."
- **Taps inside the panel or on a corner:** counter doesn't tick. Ira: "A side is the straight edge between two corners. Look —" [nearest straight edge sweeps along its length].
- **Taps the signal-dish when asked for the panel:** dish wobbles, VO re-asks. Ira: "A panel has straight sides. The dish is curved — no sides to count. Look —" [panel's sides flash straight one by one; dish's edge traces as one smooth curve].
- **Idle 5s:** one side pulses as a model. Ira: "Start here — tap this straight side."
- **Conceptual hint at 2 errors:** Ira taps one clear side and traces it: "This is one side — a straight edge from this corner to that corner. Count each straight side once, all the way around." On contrast rounds she traces the dish's edge as one unbroken curve: "No corners, no straight sides — so it's not a panel." (If still stuck, Professor Duster's gadget re-traces the edge.)
- **Correct:** each counted side lights straight + console ticks + soft chime; on completion the panel clicks into its slot with a confirmation cue. Ira: "Five straight sides — a pentagon!" Contrast rounds: picking the panel glows it and slots it. Ira: "Yes — straight sides, so it's the panel."

---

# LBD-2 HANDOFF — Recognise Vertices of Polygons

*Modular insert. Mechanics are LP LBD-2, Section 3, unchanged. Section 4 below is filled with City 2050 skin. Runs right after LBD-1, so the carry-over error (counting sides when asked for corners) is voiced by Byte up front.*

### Mechanics (from LP — preserved exactly)
- **Operation:** tap-to-count. Child taps each corner once; the two sides meeting there light up; counter ticks.
- **Hands→eyes→words:** tap a corner (E) → corner glows + its two sides light into a meeting point (I) → "vertex / corner" named and the count spoken (S).
- **Rounds (~6):** R1 hexagon (corners well spaced, slow counter, two-sides-meet animation on every tap); R2–4 triangle / pentagon / octagon (vertex count varies — count, don't recall; meeting-sides flash continues); R5–6 corners spaced tightly (octagon) so careful one-tap-per-corner scanning is needed.
- **Difficulty climb:** vertex-count rises; corner spacing tightens.

### Section 4 — World Variables (filled)
| Variable | Fill |
|---|---|
| **Manipulative dressing** | The same flat **wall-panels**, one per round (hexagon anchor; triangle/pentagon/octagon across rounds), corners initially unmarked. Each corner is a clear, separately tappable point where two straight edges visibly meet. |
| **Graphic-organizer dressing** | The corner-counter is the **wall console "Corners: __"** read-out; on completion the panel **bolts/locks** into its slot. Single-panel focus stays; console in a cleared focal zone. |
| **Characters** | Ira (asks, names the count, models the two-sides-meet definition). Byte (foil — voices the side-vs-corner carry-over). |
| **Story trigger** | "To lock a panel, the wall checks its corners — every place where two sides meet. Count the corners and the wall bolts it down." |
| **Story exit** | All panels' corners counted and bolted; mosaic wall whole. Transition onward (classifying polygons / angles). |
| **World constraints** | Corners must stay sharp and the two meeting sides visible at each. Schema-fragility flag: if the dressing bevels or blobs the corners, the vertex definition collapses — keep corners sharp and the junction visible. No magic. |

### Feedback & hints — voiced (LP 3c/3d, target words kept)
- **Double-taps a corner (over-counts):** counted corners keep a dot; counter doesn't advance. Byte: "Counted that corner already!" Ira: "Find a corner without a dot."
- **Misses a corner / stops early:** uncounted corner pulses. Ira: "There's one more corner here — two sides meet at it. Count it too."
- **Taps the middle of a side, not the corner:** counter doesn't tick. Ira: "A vertex is the corner where two sides meet — not the middle of a side. Look —" [nearest corner's two sides flash and converge to the dot].
- **Counts sides instead of corners (carry-over from LBD-1):** Byte does this out loud first — "Sides! I'm counting the straight sides again!" Ira: "Last time we counted sides — the straight edges. Now we count corners — where two sides meet. Watch —" [one corner highlights as the junction of its two sides].
- **Idle 5s:** one corner pulses as a model. Ira: "Start here — tap this corner where two sides meet."
- **Conceptual hint at 2 errors:** Ira taps one clear corner and lights its two sides into the junction: "This is a vertex — the corner where these two sides meet. Tap each corner once, all the way around." (Professor Duster's gadget re-flashes the junction if still stuck.)
- **Correct:** each counted corner glows + its two sides flash their meeting + console ticks + soft chime; on completion the count is named and the panel locks. Ira: "Six corners — six vertices. A hexagon, locked in!"

---

## Pre-ship checklist (Spec §8)

- [x] One story = one teaching goal; both chunk-LPs present, in pedagogical order (sides → vertices).
- [x] World premise manufactures a natural need for *this* math (Step-2 engine sentence written).
- [x] Roles cast: doer (embodied player), reasoner (Ira), foil (Byte); helper (Prof Duster) + problem-source (wall glitch).
- [x] The foil voices the learner's confusion/error before/inside each LBD (Byte over-counts; taps the dish; counts sides in Act 2).
- [x] Every LP Section 4 filled: manipulative dressing, frame dressing, characters, story trigger, story exit, world rules.
- [x] Manipulative structure survives the dressing (chalkboard test — crisp straight edges, sharp corners); sits in a cleared focal zone.
- [x] Each LP Section 3 math preserved exactly (only skin changed).
- [x] Narrative skeleton: calm → disruption → motivate → (demo→LBD per chunk) → restore → quiet close.
- [x] Each LBD has a launch Button; hand-over happens inside the story (console slides forward, panels settle into layout).
- [x] Difficulty climbs across rounds (pentagon→octagon; sides→corners; spacing tightens).
- [x] Feedback voiced from the LP: target words kept ("side", "straight", "vertex", "corner", "curved"); on-screen objects only; gentle ✅/❌; 2-error conceptual hint by Ira/Duster.
- [x] World hard rules honoured: no magic, no villains, no urgency, nothing destroyed; flourishes math-neutral; UI glow ≠ story magic.
- [x] Header binds Grade / LO / Skill codes; LBDs are modular inserts.
