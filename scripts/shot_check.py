#!/usr/bin/env python3
"""Validate a Cinematic Shot Direction shot-list CSV.

Checks (see SKILL.md §2, §3, §7):
  1. All 15 required columns are present.
  2. No duplicate (part, shot) rows.
  3. timecode is mm:ss and never goes backwards inside a part.
  4. format is 9:16 or 16:9.
  5. distance is one of the 7 values.
  6. lens_height is one of floor / waist / chest / eye / above-eye.
  7. angle is one of straight / low / high / dutch.
  8. movement is one of the 8 values (one camera idea per shot).
  9. A move (movement != locked) must have a trigger, and a speed
     of slow / medium / fast. A locked shot must have no speed.
 10. A move must change the frame (end_frame != start_frame);
     a locked shot must not (end_frame == start_frame).
 11. working_sentence must be filled (the sentence comes first).
 12. axis_side is one of left / right / center.
 13. light is filled (warning only).

Usage:
    python3 scripts/shot_check.py <shot-list.csv> [shot-list2.csv ...]

Exit code 0 = no errors (warnings allowed), 1 = errors found.
Standard library only.
"""

import csv
import re
import sys
from collections import defaultdict

REQUIRED_COLUMNS = [
    "part", "shot", "timecode", "format", "working_sentence",
    "distance", "lens_height", "angle", "movement", "trigger",
    "speed", "start_frame", "end_frame", "light", "axis_side",
]

VALID_FORMATS = {"9:16", "16:9"}

VALID_DISTANCES = {
    "extreme-wide", "wide", "medium-wide", "medium",
    "medium-close", "close-up", "extreme-close-up",
}

VALID_LENS_HEIGHTS = {"floor", "waist", "chest", "eye", "above-eye"}

VALID_ANGLES = {"straight", "low", "high", "dutch"}

VALID_MOVEMENTS = {
    "locked", "push-in", "pull-out", "pan-left", "pan-right",
    "tilt-up", "tilt-down", "tracking",
}

VALID_SPEEDS = {"slow", "medium", "fast"}

VALID_AXIS_SIDES = {"left", "right", "center"}

TIMECODE_RE = re.compile(r"^(\d{2}):([0-5]\d)$")


def parse_timecode(value, where, errors):
    """Return seconds since part start, or None (and record an error)."""
    m = TIMECODE_RE.match((value or "").strip())
    if not m:
        errors.append(f"{where}: bad timecode {value!r} (want mm:ss)")
        return None
    return int(m.group(1)) * 60 + int(m.group(2))


def check_file(path, errors, warnings):
    """Validate one CSV file. Returns (rows_checked,)."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            errors.append(f"{path}: empty file (no header row)")
            return 0
        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            errors.append(f"{path}: missing columns: {', '.join(missing)}")
            return 0
        rows = list(reader)

    seen_shots = set()
    last_timecode = defaultdict(lambda: None)

    for i, row in enumerate(rows):
        where = f"{path}:{i + 2} (part {row.get('part')}, shot {row.get('shot')})"
        part = (row.get("part") or "").strip()
        shot = (row.get("shot") or "").strip()

        # 2. No duplicate (part, shot).
        key = (part, shot)
        if key in seen_shots:
            errors.append(f"{where}: duplicate (part, shot) {key}")
        seen_shots.add(key)

        # 3. Timecode mm:ss, never backwards inside a part.
        tc = parse_timecode(row.get("timecode"), where, errors)
        if tc is not None and part:
            prev = last_timecode[part]
            if prev is not None and tc < prev:
                errors.append(
                    f"{where}: timecode goes backwards in part {part}"
                )
            last_timecode[part] = tc

        # 4. Format.
        if (row.get("format") or "").strip() not in VALID_FORMATS:
            errors.append(
                f"{where}: bad format {row.get('format')!r} (want 9:16 or 16:9)"
            )

        # 5. Distance.
        if (row.get("distance") or "").strip() not in VALID_DISTANCES:
            errors.append(
                f"{where}: bad distance {row.get('distance')!r} "
                f"(want one of {', '.join(sorted(VALID_DISTANCES))})"
            )

        # 6. Lens height.
        if (row.get("lens_height") or "").strip() not in VALID_LENS_HEIGHTS:
            errors.append(
                f"{where}: bad lens_height {row.get('lens_height')!r} "
                f"(want one of {', '.join(sorted(VALID_LENS_HEIGHTS))})"
            )

        # 7. Angle.
        if (row.get("angle") or "").strip() not in VALID_ANGLES:
            errors.append(
                f"{where}: bad angle {row.get('angle')!r} "
                f"(want one of {', '.join(sorted(VALID_ANGLES))})"
            )

        # 8. Movement.
        movement = (row.get("movement") or "").strip()
        if movement not in VALID_MOVEMENTS:
            errors.append(
                f"{where}: bad movement {movement!r} "
                f"(want one of {', '.join(sorted(VALID_MOVEMENTS))})"
            )
            movement = None

        # 9. Trigger + speed rules.
        trigger = (row.get("trigger") or "").strip()
        speed = (row.get("speed") or "").strip()
        if movement == "locked":
            if speed:
                errors.append(
                    f"{where}: locked shot must have no speed (got {speed!r})"
                )
        elif movement:
            if not trigger:
                errors.append(
                    f"{where}: movement {movement!r} has no trigger "
                    "(a move without a trigger does not exist yet)"
                )
            if speed not in VALID_SPEEDS:
                errors.append(
                    f"{where}: movement {movement!r} needs a speed "
                    f"(want one of {', '.join(sorted(VALID_SPEEDS))})"
                )

        # 10. A move must change the frame; a locked shot must not.
        start = (row.get("start_frame") or "").strip()
        end = (row.get("end_frame") or "").strip()
        if movement == "locked":
            if start and end and start != end:
                errors.append(
                    f"{where}: locked shot changes frame "
                    "(start_frame != end_frame — lock the camera or write a move)"
                )
        elif movement:
            if start and end and start == end:
                errors.append(
                    f"{where}: movement {movement!r} does not change the frame "
                    "(start_frame == end_frame — delete the move or lock the camera)"
                )

        # 11. Working sentence must be filled.
        if not (row.get("working_sentence") or "").strip():
            errors.append(
                f"{where}: working_sentence is empty "
                "(write the sentence before choosing the camera)"
            )

        # 12. Axis side.
        if (row.get("axis_side") or "").strip() not in VALID_AXIS_SIDES:
            errors.append(
                f"{where}: bad axis_side {row.get('axis_side')!r} "
                "(want left / right / center)"
            )

        # 13. Light filled (warning only).
        if not (row.get("light") or "").strip():
            warnings.append(f"{where}: light is empty (write the light in every shot)")

    return len(rows)


def main(argv):
    if len(argv) < 2:
        print("usage: shot_check.py <shot-list.csv> [shot-list2.csv ...]",
              file=sys.stderr)
        return 2
    errors, warnings = [], []
    total = 0
    for path in argv[1:]:
        try:
            total += check_file(path, errors, warnings)
        except FileNotFoundError:
            errors.append(f"{path}: file not found")
        except OSError as exc:
            errors.append(f"{path}: cannot read ({exc})")
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(f"checked {total} row(s): {len(errors)} error(s), "
          f"{len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
