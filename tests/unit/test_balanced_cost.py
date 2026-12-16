import unittest
from fractions import Fraction

from impl.meta.stateful_params import StatefulParameterSet
from impl.shrincs import BXMSS_MAX_DEPTH, WOTS_C_CHAIN_BITS


class BalancedCostTest(unittest.TestCase):
  def setUp(self):
    self.params = StatefulParameterSet(log_w=WOTS_C_CHAIN_BITS)

  def test_expected_attempts_is_exact_fraction(self):
    attempts = self.params.expected_grinding_attempts_exact()
    self.assertIsInstance(attempts, Fraction)
    self.assertGreater(attempts, 1)
    self.assertEqual(float(attempts), self.params.expected_grinding_attempts())

  def test_balanced_signing_cost_not_above_keygen_cost(self):
    for depth in range(1, BXMSS_MAX_DEPTH + 1):
      with self.subTest(depth=depth):
        sign = self.params.bxmss_sign_compressions(depth)
        keygen = self.params.bxmss_keygen_compressions(depth)
        self.assertIsInstance(sign, int)
        self.assertLessEqual(sign, keygen)


if __name__ == "__main__":
  unittest.main()
