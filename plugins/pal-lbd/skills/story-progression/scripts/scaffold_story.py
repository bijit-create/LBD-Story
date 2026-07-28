#!/usr/bin/env python3
"""
scaffold_story.py — emit an empty story skeleton so the format is consistent
every time, instead of being re-remembered by hand.

It prints, for the chosen output format:
  - the curriculum header block (component a),
  - the narrative skeleton with one screen per beat (component g),
  - a setup -> button -> activity -> result hand-over block per activity (h),
  - the pre-ship checklist (Spec section 8).

The creative work (world, reason, dressing, dialogue) is filled in by hand;
this only fixes the structure and the six-column scene table.

Usage:
    python scripts/scaffold_story.py --activities 2 --format storybook
    python scripts/scaffold_story.py --activities 3 --format storyboard
"""
import argparse

COLUMNS = "Scene No. | Scene Description | Visual Assets Needed | Voice Over | On-Screen Text | User Interaction"

CHECKLIST = [
    "One story = one teaching goal; all chunk-LPs present, in pedagogical order.",
    "The reason motivates the TYPE and the AMOUNT of maths on screen (not just the type).",
    "The world's look survives every LP's fragility flag (chalkboard test passes).",
    "Section 3 maths preserved exactly; only Section 4 (World Variables) filled.",
    "The foil voices the learner's likely error before each activity.",
    "Skeleton present: calm -> disruption -> motivate -> (demo -> activity per chunk) -> restore -> close.",
    "Each activity has a setup, a labelled button, and a result/unlock; difficulty climbs.",
    "Feedback voiced from the LP: target words kept, on-screen only, 2-error hint by reasoner/helper.",
    "World 'never' rules honoured; flourishes are maths-neutral.",
    "Locations and props are ones the world actually has.",
    "Header binds Grade / LO / Skill codes; activities are modular inserts.",
]


def header_block():
    return (
        "## Header (binds story -> curriculum)\n"
        "| Field | Value |\n|---|---|\n"
        "| Grade | <grade> |\n"
        "| LO | <code> - <name> |\n"
        "| Skill codes | <codes + one-word each> |\n"
        "| Teaching goal | <one plain sentence> |\n"
        "| Chunk-LBDs | Activity 1 -> Activity 2 -> ... |\n"
        "| Layout | separate Act-activities  /  one activity, harder rounds |\n"
    )


def handover_block(n, fmt):
    if fmt == "storyboard":
        return (
            f"\n### Activity {n} — hand-over\n"
            f"{COLUMNS}\n"
            f"x.0 | SETUP: a character explains the in-world rule | <visual> | <narrator?> | <character line> | auto\n"
            f"x.1 | BUTTON | button: \"<curiosity hook>\" | - | - | click launches Activity {n}\n"
            f"--- ACTIVITY {n} (LP LBD, dropped in unchanged) ---\n"
            f"y.0 | RESULT: praise + unlock (door opens / wall heals) | <visual> | <narrator?> | <praise line> | auto\n"
        )
    return (
        f"\n### Hand-over to Activity {n}\n"
        f"- **Setup screen** — a character explains the in-world rule (what to do and why it works).\n"
        f"- **> Button:** \"<curiosity hook>\"  -> launches **Activity {n} (LBD insert)**\n"
        f"- **Result screen** — praise + the unlock; leads to the next step.\n"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--activities", type=int, default=2)
    ap.add_argument("--format", choices=["storybook", "storyboard"], default="storybook")
    a = ap.parse_args()

    print(f"# Story — <title> (<World>)\n")
    print(f"**Format:** {a.format}   |   **World:** <world>\n")
    print(header_block())
    print("\n**Engine sentence (the reason):** In <world>, the child must <maths> "
          "because <world reason>. (Check: does this cover the AMOUNT of maths, not just the type?)\n")
    print("**Cast:** doer=<embodied> · reasoner=<name> · foil=<name, voices the crux error> "
          "· helper=<name> · problem-source=<what>\n")

    print("\n# STORYBOOK\n" if a.format == "storybook" else "\n# STORYBOARD\n")
    if a.format == "storyboard":
        print("(One row per scene; one beat per scene; screens end on a button scene.)\n")
        print(COLUMNS)
    skeleton = [
        "OPEN — calm everyday at a key location (establish world, tone, cast)",
        "DISRUPTION — the problem surfaces (foil usually triggers/notices it)",
        "MOTIVATE — make the reason plain (the engine sentence, in-world)",
    ]
    for line in skeleton:
        print(f"  - {line}")
    for n in range(1, a.activities + 1):
        print(f"  - DEMO (optional) — guided 'I do one, you do the rest' for Activity {n}")
        print(handover_block(n, a.format))
    print("  - RESTORE — the opening problem is resolved")
    print("  - CLOSE — world-identity flourish, maths-neutral\n")

    print("\n## Pre-ship checklist (Spec section 8)")
    for c in CHECKLIST:
        print(f"- [ ] {c}")


if __name__ == "__main__":
    main()
