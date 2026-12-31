import unittest
from decimal import Decimal

from impl.meta.stateless_params import (
  compute_sigma,
  forgeryprob,
  qhitprob,
)


class ForgeryProbPrecisionTests(unittest.TestCase):
  def test_positive_for_large_fors_height(self):
    for a in (94, 95, 100, 200):
      self.assertGreater(forgeryprob(a, 1, 1), 0, a)
      self.assertGreater(forgeryprob(a, 5, 2), 0, a)

  def test_single_signature_single_tree_is_exact(self):
    a = 100
    value = forgeryprob(a, 1, 1)
    self.assertLess(abs(value * Decimal(2**a) - 1), Decimal(10) ** -50)

  def test_matches_compute_sigma_for_one_signature(self):
    # With one leaf and one signature, sigma is exactly (1/2**a)**k.
    a, k = 100, 3
    expected = compute_sigma(1, a, k, 1, 128)
    actual = forgeryprob(a, 1, k)
    self.assertGreater(expected, 0)
    self.assertLess(abs(actual / expected - 1), Decimal(10) ** -30)

  def test_zero_trees_is_one(self):
    self.assertEqual(forgeryprob(10, 3, 0), 1)


class QhitProbUnderflowTests(unittest.TestCase):
  LEAVES = 1024
  QS = 2_600_000_000  # qs / leaves is about 2.5e6, past the default Emin

  def test_zero_hits_does_not_underflow(self):
    value = qhitprob(self.LEAVES, self.QS, 0)
    self.assertGreater(value, 0)
    # About 10**-1.1e6, well below the default exponent floor of -999999.
    self.assertLess(value.adjusted(), -1_000_000)
    self.assertGreater(value.adjusted(), -1_200_000)

  def test_ratio_of_adjacent_terms(self):
    zero = qhitprob(self.LEAVES, self.QS, 0)
    one = qhitprob(self.LEAVES, self.QS, 1)
    expected = self.QS / (self.LEAVES - 1)
    self.assertGreater(one, 0)
    self.assertLess(abs(float(one / zero) / expected - 1), 1e-3)

  def test_small_parameters_still_sum_to_one(self):
    total = sum(qhitprob(8, 20, r) for r in range(21))
    self.assertLess(abs(total - 1), Decimal(10) ** -20)


if __name__ == "__main__":
  unittest.main()
