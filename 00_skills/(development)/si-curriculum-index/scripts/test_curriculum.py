import unittest

import coverage
import rubric


class RubricTest(unittest.TestCase):
    def test_all_checks_score_ten(self):
        result = rubric.score({name: True for name in rubric.CHECKS})
        self.assertEqual(result["score"], 10.0)
        self.assertTrue(result["accepted"])

    def test_one_miss_is_below_9_8(self):
        checks = {name: True for name in rubric.CHECKS}
        checks["test_honesty"] = False
        result = rubric.score(checks)
        self.assertEqual(result["score"], 9.0)
        self.assertFalse(result["accepted"])
        self.assertEqual(result["reason"], "below-threshold")

    def test_wrong_shape_is_rejected(self):
        result = rubric.score({"correctness": True})
        self.assertEqual(result["score"], 0.0)
        self.assertFalse(result["accepted"])
        self.assertEqual(result["reason"], "shape")

    def test_non_bool_is_an_error(self):
        checks = {name: True for name in rubric.CHECKS}
        checks["cohesion"] = 1
        with self.assertRaises(TypeError):
            rubric.score(checks)


class CoverageTest(unittest.TestCase):
    def test_diagram_maps_every_pill(self):
        result = coverage.check_coverage()
        self.assertEqual(result["errors"], [], result["errors"])
        self.assertEqual(result["items"], 38)
        self.assertTrue(result["ok"])


if __name__ == "__main__":
    unittest.main()
