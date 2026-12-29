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

    def test_slow_changes_do_not_count_as_a_hold(self):
        pixels = cut.WIDTH*cut.HEIGHT
        data = b"".join(bytes([50+j])*pixels for j in range(150))
        self.assertEqual(cut.visual(io.BytesIO(data), 150)["still"], [])


if __name__ == "__main__":
    unittest.main()
