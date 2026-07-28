# The Seven Verbs — Reference

These are the seven operations a child can perform on screen in an LBD. Pick **exactly one** per LBD.

## The list

| Verb | What the child does on screen | Best fit for |
|---|---|---|
| **move** | Drags or pushes something across the screen | Repositioning, animating, advancing along a path |
| **group** | Collects things into a pile or container | Forming sets, combining items, totalling |
| **compare** | Looks at two things side-by-side and picks one | Direct comparison — which is bigger, longer, heavier |
| **sort** | Puts things into different bins by a property | Classification into categories |
| **match** | Pairs one thing with another | Coin with its value, real object with its 3D model, fraction with its division fact |
| **recognise** | Sees and identifies | Tap the cube, name the line, label by category |
| **place** | Drags into a specific labelled slot | Number-line position, shape-shaped hole, digit into a sum cell |

## Rules for picking a verb

### One verb per LBD

Each LBD anchors on **exactly one** verb. If the child genuinely needs to do two distinct things, that's two LBDs, not one.

### Mechanical verb vs conceptual verb

The seven-verb list is for the **mechanical verb** — what the child *literally does* on screen.

The **conceptual verb** — what the child is *learning to do in their head* — can be different. The LP should note both clearly.

Examples where they diverge:

| LBD | Mechanical verb (action) | Conceptual verb (learning) |
|---|---|---|
| Equal Groups | place (drag gem to slot) | group (form equal groups) |
| 3-digit Addition (Parts A/B) | group / place / pack | add (column addition with regrouping) |
| Longy & Roundy Match-then-Label | match (silhouette to object) | recognise (attribute identification) |

### If no verb fits

If a skill genuinely doesn't fit any of the seven verbs, stop and flag it. Don't invent a new verb. The list of seven is fixed because downstream LBD design depends on it.

### When two verbs sneak in disguised as one

Sometimes a second on-screen action is described as "just a gesture" or "an extra layer" to keep the activity at one verb. That's wrong.

**Test:** does the second action have its own starting screen, its own visible result, its own wrong-answer responses?

If yes — it's a second verb hiding in plain sight. Two verbs = two activities. Split them.

**The exception: one loop on one object.** The test above is meant to catch a second *thinking action*. It also catches the steps of a single loop, and there it gives the wrong answer. Predicting what this object will do, then doing it and watching what happens, is one action. So is acting, watching the world answer, and acting again on the same object with one setting changed.

**Second test — run it whenever the first test fires: does the second action still mean anything if you delete the first?** Counting still means something without the sorting that came before it, so counting is a real second verb. Predicting "will this roll?" means nothing without the push that answers it, so predicting is not a second verb — it is the first half of one loop.

Do not split a predict → act → watch loop. Splitting it removes the child's expectation, and the child's expectation is the only thing the result can contradict.

Common examples:

| The designer says | What's actually going on |
|---|---|
| "Tap-to-count is just a gesture, not a verb" | Counting has its own screen state, its own loop, its own errors (skipped one, counted twice). It's the verb `recognise` (each tap identifies one more thing). |
| "Drag-to-pack is just a finishing touch on the addition activity" | Packing has its own action and its own wrong-answer state (wrong amount packed). It's the verb `group`. |
| "Slide-to-record is a small layer at the end" | Recording produces a new screen state with its own error mode (digit in wrong cell). It's the verb `place`. |

The trick to spot: *tap, drag, slide* are real gestures — the literal motion of a finger. But *tap-to-count, drag-to-pack, slide-to-record* are **not** gestures — they have a thinking part (counting, packing, recording) and map to a verb on the list.

### Spotting two verbs in the "what the child will learn" sentence

If the one-sentence intended learning has the word "and" between two thinking actions — "sort **and** count", "match **and** label", "build **and** compare" — the chunk is asking for two activities at once. Stop and split.

If a chunk bundles two verbs (for example, sort + count), push back to whoever made the chunk. Don't dissolve the second verb into a "layer" to make the bundle work.

### The exception: activities split into Parts

Some activities are deliberately split into multiple Parts (Part A, Part B, Part C, etc.) where each Part removes a layer of help. Across Parts, the verb can change.

Example: a 3-digit Addition activity uses `group` in Parts A and B (building numbers with base-10 blocks), then `place` in Parts C and D (typing digits into a sum). Each Part has its own one verb. This is allowed.

The rule still holds: **each Part anchors on one verb**. The activity-as-a-whole can have multiple Parts, but each Part is single-verb.

For the full structure of activities split into Parts, see `lbd_framework.md`.

## How to choose between verbs that seem close

| If you're tempted by… | Check this | Pick this instead |
|---|---|---|
| "tap" (not on the list) | Tap is a *gesture*, not a verb. What math is the child doing with the tap? | recognise (if identifying), place (if dropping in a slot), sort (if categorizing) |
| "drag" (not on the list) | Drag is a *gesture*. What's the math? | move (if just shifting position), place (if going to a specific slot), sort (if going to a category bin), group (if forming a pile) |
| "count" (not on the list) | Count isn't a child-action on its own — it's an outcome | The mechanism producing the count: usually group, place, or recognise |
| "build" (not on the list) | Build implies multiple actions | If it's literally adding pieces one at a time, that's group or place repeated |
| "draw" (not on the list) | Drawing is moving a stylus | move (with a trail) — though pure drawing is rarely the mechanical verb of a math LBD |

## Verb + manipulative pairings that work well

| Verb | Common manipulatives |
|---|---|
| move | objects on a path, tokens between zones |
| group | counters into a container, base-10 unit cubes |
| compare | two objects side-by-side, two bars or rods |
| sort | mixed objects + multiple labelled bins |
| match | one of a kind on each side |
| recognise | one or more objects + label buttons |
| place | object + a single specific labelled slot or number-line position |
