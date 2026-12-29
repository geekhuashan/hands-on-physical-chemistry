"""Offline edge cases for review_cut. No recordings or episode files."""
import io
import unittest

import numpy as np

import review_cut as cut


class ReviewTest(unittest.TestCase):
    def test_intervals_include_both_edges(self):
        self.assertEqual(cut.ranges([1, 1, 0, 1, 0, 1, 1], 10, .2),
                         [[0., .2], [.5, .7]])
        self.assertEqual(cut.ranges([], 30, 1.), [])

    def test_cues_cross_a_minute_and_use_the_right_separator(self):
        r = [dict(start=59.98, cues=[[.02, 1, "换条件"]])]
        self.assertEqual(cut.caption_text(r, True), "WEBVTT\n\n1\n00:01:00.000 --> 00:01:00.980\n换条件\n\n")
        self.assertEqual(cut.caption_text(r, False), "1\n00:01:00,000 --> 00:01:00,980\n换条件\n\n")

    def test_frames_and_cue_bounds(self):
        plan = dict(chapters=[[1, "开头"]])
        rows = [dict(start=0., frames=60, id=1, cues=[[.1, 1., "a"], [1., 2., "b"]])]
        self.assertEqual(cut.check_rows(plan, rows), (60, 2))
        rows[0]["cues"][1][0] = .8
        with self.assertRaises(ValueError):
            cut.check_rows(plan, rows)

    def test_all_frames_are_needed(self):
        src = np.full((cut.HEIGHT, cut.WIDTH), 35, dtype="u1")
        data = src.tobytes()
        for invalid in [data[:-1], data+b"x"]:
            with self.assertRaises(ValueError):
                cut.visual(io.BytesIO(invalid), 1)
        movie = b"\0"*len(data) + data*140
        result = cut.visual(io.BytesIO(movie), 141)
        self.assertEqual(result["black"], [[0, .033]])
        self.assertEqual(result["still"], [[.067, 4.7]])

    def test_gold_cap_distinguishes_real_stroke_and_transient(self):
        crop = np.zeros((36, 24, 76, 3), dtype=np.uint8)
        crop[:5, 9:15, 12:18] = [255, 196, 94]    # Short transition
        crop[6:12, 9:15, 12:18] = [255, 196, 94]  # Six frames
        crop[12:20, 9:15, 12:] = [255, 196, 94]   # Actual underline
        crop[20:25, 9:15, 12:18] = [206, 210, 250]
        crop[25:, 9:15, 12:18] = [255, 196, 94]
        self.assertEqual(cut.gold_dot_spans(crop.tobytes(), 90, 126),
                         [[3.2, 3.4], [3.833, 4.2]])
        crop[:] = [9, 35, 58]
        self.assertEqual(cut.gold_dot_spans(crop.tobytes(), 90, 126), [])

    def test_gold_cap_rejects_bad_geometry_or_incomplete_data(self):
        with self.assertRaises(ValueError):
            cut.close_card_pass(None, 0, 1, [1280, 720])
        with self.assertRaises(ValueError):
            cut.gold_dot_spans(bytes(76*24*3-1), 90, 91)

    def test_slow_changes_do_not_count_as_a_hold(self):
        pixels = cut.WIDTH*cut.HEIGHT
        data = b"".join(bytes([50+j])*pixels for j in range(150))
        self.assertEqual(cut.visual(io.BytesIO(data), 150)["still"], [])


if __name__ == "__main__":
    unittest.main()
