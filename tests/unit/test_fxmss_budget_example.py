import unittest

from impl.shrincs import BXMSS_MAX_DEPTH


class FxmssBudgetExampleTest(unittest.TestCase):
  """Checks the numbers used in the one-minute FXMSS key-generation example."""

  LEAVES = 115_000_000

  def largest_fitting_depth(self) -> int:
    depth = 0
    while 2**(depth + 1) <= self.LEAVES:
      depth += 1
    return depth

  def test_largest_prescribed_balanced_depth(self):
    depth = self.largest_fitting_depth()
    self.assertEqual(depth, 26)
    self.assertLessEqual(depth, BXMSS_MAX_DEPTH)
    self.assertEqual(2**depth, 67_108_864)
    # The next depth would need more leaves than the example generates.
    self.assertGreater(2**(depth + 1), self.LEAVES)

  def test_signature_budget_duration(self):
    days = 2**26 / 5 / 86400
    self.assertAlmostEqual(days, 155.3, places=1)

  def test_consistent_rate_units(self):
    per_minute = self.LEAVES
    per_second = per_minute / 60
    per_hour = per_minute * 60
    self.assertAlmostEqual(per_second, 1_916_666.67, places=2)
    self.assertEqual(per_hour, 6_900_000_000)
    self.assertAlmostEqual(per_hour / 3600, per_second, places=6)


if __name__ == "__main__":
  unittest.main()
