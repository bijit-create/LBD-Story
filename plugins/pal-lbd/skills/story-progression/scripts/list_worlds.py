#!/usr/bin/env python3
"""
list_worlds.py — quick reference for Step 2 (choosing the world).

Prints the seven built worlds with: the kind of NEED each can manufacture,
the LOOK its props give (which decides whether a fragile maths object survives),
its reasoner/foil duo, and its hard "never" rules.

Use this to shortlist worlds, then read the full brief for the chosen one in
references/world_bibles.md before committing.

Usage:
    python scripts/list_worlds.py
"""

WORLDS = [
    {
        "name": "City 2050",
        "need": "a city system stopped working and must be set right by clear thinking",
        "look": "crisp tech props, modular buildings, tiles/panels, scan-reveals-the-problem",
        "duo": "Ira (reasoner) + Byte (scanner/foil) + Prof Duster (helper)",
        "never": "no magic, no villains, no urgency, dysfunction not destruction",
        "good_for": "fragile shapes needing crisp straight edges / sharp corners (polygons, tiles)",
    },
    {
        "name": "Gogo & Friends",
        "need": "magic alone can't solve it — Gogo frames, the child does the maths (gated doors)",
        "look": "palace/bazaar/treasure props, ladoos, coins, gems, gated doors",
        "duo": "Kabir (reasoner/doer) + Tara + Gogo (guide/instrument)",
        "never": "no modern objects; magic only via Gogo",
        "good_for": "quest spines where each gate is one activity",
    },
    {
        "name": "Jungle Jamboree",
        "need": "an everyday jungle need — sharing, feeding, fixing, together",
        "look": "bananas, fruits, drums, baskets, vines; nature-as-objects",
        "duo": "Monty/Gopu (doer) + Noori (wise owl helper) + Madhu",
        "never": "never magical; family not hierarchy; nothing urgent; not preachy",
        "good_for": "counting/grouping/sharing with natural objects; size-vs-age via animals",
    },
    {
        "name": "Magic Storybook",
        "need": "a real-home snag -> book portal -> solve in Treat Town -> apply back home",
        "look": "candy/treat props; real-room props; the book as launch device",
        "duo": "Madhav (reasoner) + Aanya (doer) + Mr. Sweet Tooth (guide/translator)",
        "never": "teleport+book trigger mandatory; magic only in Treat Town; no villains",
        "good_for": "stories that mirror a real-world problem in a playful form",
    },
    {
        "name": "Mysteria",
        "need": "a spooky-playful mystery; magic is unpredictable — solve by thinking, never force",
        "look": "doors, scrolls, potions, mirrors; 'power/more' = bigger number; perpetual night",
        "duo": "Agni (reasoner) + Neel (foil) + Maya/Wizard; Mr. Giggles = problem-source",
        "never": "not horror; no urgency; never solved by force",
        "good_for": "compare/more-or-less framed as power; single activity wrapped in lots of story",
    },
    {
        "name": "Village (Apnapur)",
        "need": "an everyday village problem — shared care; adults guide, don't solve",
        "look": "village props, market goods, farm/canal, household items, festival lamps",
        "duo": "Pari (reasoner) + Aaru (foil who blurts the wrong guess) + adults; Gudiya the goat",
        "never": "adults guide not solve; no villains; the joke is the misunderstanding, never the person",
        "good_for": "real human/relational maths (age, sharing) where the foil voices a common misconception",
    },
    {
        "name": "Sea Voyage",
        "need": "self-inflicted everyday chaos — notice the pattern, restore order",
        "look": "sea props, shells, ship-mall goods, cafe items",
        "duo": "Neeli (reasoner) + Pikoo (foil) + per-location helpers",
        "never": "no villains; chaos self-inflicted; maths is never named; rewards are achievements",
        "good_for": "pattern/order tasks where you don't want the maths named out loud",
    },
]


def main():
    for w in WORLDS:
        print("=" * 72)
        print(w["name"].upper())
        print("-" * 72)
        print(f"  NEED it can make : {w['need']}")
        print(f"  LOOK / props     : {w['look']}")
        print(f"  DUO              : {w['duo']}")
        print(f"  NEVER (hard rule): {w['never']}")
        print(f"  GOOD FOR         : {w['good_for']}")
    print("=" * 72)
    print("Test 1: can its NEED demand this maths?   Test 2: does its LOOK keep the")
    print("maths object readable (the LP's fragility flag)?  Test 2 beats Test 1.")
    print("Then read the full brief in references/world_bibles.md before committing.")


if __name__ == "__main__":
    main()
