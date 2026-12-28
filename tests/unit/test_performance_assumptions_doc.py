import pathlib
import unittest

DOC = pathlib.Path(__file__).resolve().parents[2] / "docs" / "performance-assumptions.md"


class PerformanceAssumptionsDocTest(unittest.TestCase):
    def setUp(self):
        self.text = DOC.read_text(encoding="utf-8")

    def test_states_cached_midstate_assumption(self):
        self.assertIn("cached", self.text)
        self.assertIn("pk_seed", self.text)
        self.assertIn("optional optimisation", self.text)

    def test_states_constant_sum_domain(self):
        self.assertIn("255-509", self.text)
        self.assertIn("constant sum", self.text)
        self.assertIn("root comparison", self.text)

    def test_early_rejection_cost_is_below_range_minimum(self):
        message_hash_compressions = 4
        grind_hash_compressions = 1
        early_rejection = message_hash_compressions + grind_hash_compressions
        self.assertEqual(early_rejection, 5)
        self.assertLess(early_rejection, 255)
        self.assertIn("about 5 compressions", self.text)


if __name__ == "__main__":
    unittest.main()
