"""Tests for scripts/shot_check.py (Cinematic Shot Direction v1).

Run from the skill folder:
    python3 -m unittest discover -s scripts/tests -v
Standard library only.
"""

import csv
import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import shot_check

HEADER = shot_check.REQUIRED_COLUMNS


def good_row(**overrides):
    row = {
        "part": "1",
        "shot": "01",
        "timecode": "00:00",
        "format": "9:16",
        "working_sentence": "See the yard, feel dread.",
        "distance": "wide",
        "lens_height": "chest",
        "angle": "straight",
        "movement": "locked",
        "trigger": "",
        "speed": "",
        "start_frame": "Wide: yard, house, tree",
        "end_frame": "Wide: yard, house, tree",
        "light": "Moon rim + one lit window",
        "axis_side": "right",
    }
    row.update(overrides)
    return row


def write_csv(rows):
    f = tempfile.NamedTemporaryFile(
        "w", suffix=".csv", delete=False, newline="", encoding="utf-8"
    )
    w = csv.DictWriter(f, fieldnames=HEADER)
    w.writeheader()
    for r in rows:
        w.writerow(r)
    f.close()
    return f.name


def check(rows):
    path = write_csv(rows)
    try:
        errors, warnings = [], []
        shot_check.check_file(path, errors, warnings)
        return errors, warnings
    finally:
        os.unlink(path)


class TestGoodLists(unittest.TestCase):
    def test_template_csv_passes(self):
        template = os.path.join(
            os.path.dirname(__file__), "..", "..", "templates",
            "SHOT_LIST_TEMPLATE.csv",
        )
        errors, warnings = [], []
        n = shot_check.check_file(template, errors, warnings)
        self.assertEqual(n, 3)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_single_locked_row_passes(self):
        errors, _ = check([good_row()])
        self.assertEqual(errors, [])

    def test_push_in_with_trigger_and_frame_change_passes(self):
        errors, _ = check([good_row(
            movement="push-in", trigger="Narration says the word",
            speed="slow",
            start_frame="Medium: tree and Agus",
            end_frame="Tree fills 60% of frame",
        )])
        self.assertEqual(errors, [])


class TestBadLists(unittest.TestCase):
    def test_missing_column(self):
        path = write_csv([good_row()])
        try:
            with open(path, encoding="utf-8") as f:
                text = f.read()
            text = text.replace(",axis_side", "")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            errors, _ = [], []
            shot_check.check_file(path, errors, _)
            self.assertTrue(any("missing columns" in e for e in errors))
        finally:
            os.unlink(path)

    def test_duplicate_shot(self):
        errors, _ = check([good_row(), good_row()])
        self.assertTrue(any("duplicate" in e for e in errors))

    def test_bad_timecode(self):
        errors, _ = check([good_row(timecode="0:00")])
        self.assertTrue(any("bad timecode" in e for e in errors))

    def test_timecode_backwards(self):
        errors, _ = check([
            good_row(shot="01", timecode="01:00"),
            good_row(shot="02", timecode="00:30"),
        ])
        self.assertTrue(any("backwards" in e for e in errors))

    def test_move_without_trigger(self):
        errors, _ = check([good_row(
            movement="push-in", trigger="", speed="slow",
            start_frame="Medium: tree", end_frame="Tree fills frame",
        )])
        self.assertTrue(any("no trigger" in e for e in errors))

    def test_locked_with_speed(self):
        errors, _ = check([good_row(movement="locked", speed="slow")])
        self.assertTrue(any("no speed" in e for e in errors))

    def test_move_that_does_not_change_frame(self):
        errors, _ = check([good_row(
            movement="push-in", trigger="The word", speed="slow",
            start_frame="Same frame", end_frame="Same frame",
        )])
        self.assertTrue(any("does not change the frame" in e for e in errors))

    def test_locked_that_changes_frame(self):
        errors, _ = check([good_row(
            start_frame="Wide: yard", end_frame="Close: face",
        )])
        self.assertTrue(any("locked shot changes frame" in e for e in errors))

    def test_empty_working_sentence(self):
        errors, _ = check([good_row(working_sentence="")])
        self.assertTrue(any("working_sentence is empty" in e for e in errors))

    def test_bad_distance_and_height_and_angle(self):
        errors, _ = check([good_row(
            distance="kinda-far", lens_height="knee", angle="diagonal",
        )])
        self.assertEqual(len([e for e in errors if "bad distance" in e]), 1)
        self.assertEqual(len([e for e in errors if "bad lens_height" in e]), 1)
        self.assertEqual(len([e for e in errors if "bad angle" in e]), 1)

    def test_bad_format_and_axis(self):
        errors, _ = check([good_row(format="4:3", axis_side="behind")])
        self.assertTrue(any("bad format" in e for e in errors))
        self.assertTrue(any("bad axis_side" in e for e in errors))

    def test_empty_light_is_warning_only(self):
        errors, warnings = check([good_row(light="")])
        self.assertEqual(errors, [])
        self.assertTrue(any("light is empty" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
