#!/usr/bin/env python3
"""
Deterministic linter for a seven-column PAL storyboard table.

The craft rules are counting problems, not judgment calls. Count them here
instead of asking a model to eyeball them.

Usage:
    python lint_storyboard.py <storyboard.md> [--per-screen] [--max-words N]

Checks:
  1. One spoken line per scene   (--per-screen: one per screen instead)
  2. Word count per spoken line  (default ceiling 12)
  3. Screen 1 carries a concrete objective, not an open question
  4. No blank cells (use None / (No OST for Narrator) / -)
  5. Scene count within the grade budget (45 for G1-3, 70 for G4-8)

Exit code 0 = clean, 1 = violations found.
"""
import re
import sys
from pathlib import Path

SPEAKER = re.compile(r"\[([^\]]+)\]\s*:\s*(.+?)(?=\[[^\]]+\]\s*:|$)", re.S)
WORD = re.compile(r"[A-Za-z0-9'’\-]+")


def parse_rows(text):
    """Return list of dicts for markdown table rows that look like storyboard rows."""
    rows = []
    header = None
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            low = [c.lower() for c in cells]
            if any("scene" in c for c in low) and any("voice" in c for c in low):
                header = cells
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if len(cells) < len(header) - 1:
            continue
        rows.append(dict(zip(header, cells)))
    return header, rows


def col(row, *needles):
    for k, v in row.items():
        kl = k.lower()
        if all(n in kl for n in needles):
            return v
    return ""


def spoken_lines(vo_cell):
    """Extract (speaker, text) pairs from a Voice Over cell."""
    cell = vo_cell.replace("<br>", " ").replace("<br/>", " ")
    found = SPEAKER.findall(cell)
    out = []
    for spk, txt in found:
        txt = txt.strip().strip("/").strip()
        txt = re.sub(r"\s+", " ", txt)
        if txt:
            out.append((spk.strip(), txt))
    if not found:
        bare = re.sub(r"\s+", " ", cell).strip()
        if bare and bare.lower() not in {"none", "-", "–", "n/a", ""}:
            out.append(("(untagged)", bare))
    return out


def wc(text):
    body = re.sub(r'^[\'"“”]+|[\'"“”]+$', "", text.strip())
    return len(WORD.findall(body))


def main():
    args = [a for a in sys.argv[1:]]
    if not args:
        print(__doc__)
        return 2
    per_screen = "--per-screen" in args
    max_words = 12
    if "--max-words" in args:
        try:
            max_words = int(args[args.index("--max-words") + 1])
        except (IndexError, ValueError):
            print("--max-words needs a number")
            return 2
    path = Path(next(a for a in args if not a.startswith("--") and not a.isdigit()))
    if not path.exists():
        print(f"not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    header, rows = parse_rows(text)
    if not rows:
        print("No seven-column storyboard table found. Expected a markdown table "
              "with 'Scene' and 'Voice Over' columns.")
        return 2

    violations = []
    scene_count = 0
    lines_by_screen = {}
    current_screen = ""
    first_screen_lines = []

    for row in rows:
        screen = col(row, "screen") or current_screen
        if col(row, "screen"):
            current_screen = col(row, "screen")
        scene = col(row, "scene") and not col(row, "scene", "desc")
        scene_id = ""
        for k, v in row.items():
            kl = k.lower()
            if kl.strip() == "scene" or (kl.startswith("scene") and "desc" not in kl):
                scene_id = v
                break
        vo = col(row, "voice")
        ost = col(row, "screen", "text") or col(row, "on-screen")
        inter = col(row, "interaction")

        if "ACTIVITY" in (screen + scene_id).upper():
            continue
        if scene_id and scene_id not in {"—", "-", "–", ""}:
            scene_count += 1

        lines = spoken_lines(vo)
        lines_by_screen.setdefault(current_screen, []).extend(lines)
        if len(lines_by_screen) == 1:
            first_screen_lines.extend(lines)

        if not per_screen and len(lines) > 1:
            violations.append(
                f"scene {scene_id or '?'}: {len(lines)} spoken lines in one scene "
                f"({', '.join('[' + s + ']' for s, _ in lines)}) — split the scene")

        for spk, txt in lines:
            n = wc(txt)
            if n > max_words:
                violations.append(
                    f"scene {scene_id or '?'}: [{spk}] line is {n} words "
                    f"(ceiling {max_words}) — split the dialogue: \"{txt[:60]}...\"")

        for label, val in (("Voice Over", vo), ("On-Screen Text", ost),
                           ("User Interaction", inter)):
            if val.strip() == "":
                violations.append(
                    f"scene {scene_id or '?'}: {label} cell is blank — "
                    f"write None / (No OST for Narrator) / -")

    if per_screen:
        for screen, lines in lines_by_screen.items():
            if len(lines) > 1:
                violations.append(
                    f"screen '{screen or '?'}': {len(lines)} spoken lines across its "
                    f"scenes — split the screen")

    if first_screen_lines:
        # The OPENING line is the one that must carry the objective.
        opening_speaker, opening = first_screen_lines[0]
        if "?" in opening:
            violations.append(
                f"screen 1 opens on a question ([{opening_speaker}] \"{opening[:60]}\") "
                f"— the first line must carry a concrete objective: somewhere to go, "
                f"something to get, someone to meet")
        if opening_speaker.lower().startswith("narrator"):
            violations.append(
                f"screen 1 opens on narration — give a character the objective out loud")
        # A whole first screen with no character line at all is also a miss.
        if all(s.lower().startswith("narrator") for s, _ in first_screen_lines):
            violations.append(
                "screen 1 has only narration across every scene — no character wants "
                "anything yet")
    else:
        violations.append("screen 1 has no spoken line")

    print(f"Storyboard: {path.name}")
    print(f"Scenes counted: {scene_count}  "
          f"(budget: 45 for Grades 1-3, 70 for Grades 4-8)")
    print(f"Rule: one spoken line per {'screen' if per_screen else 'scene'}; "
          f"ceiling {max_words} words\n")

    if scene_count > 70:
        violations.append(f"scene count {scene_count} exceeds every grade budget")
    elif scene_count > 45:
        print(f"NOTE: {scene_count} scenes — over the Grade 1-3 budget of 45. "
              f"Fine for Grades 4-8.\n")

    if not violations:
        print("CLEAN - no violations.")
        return 0

    print(f"{len(violations)} violation(s):\n")
    for i, v in enumerate(violations, 1):
        print(f"  {i}. {v}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
