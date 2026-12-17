import unittest

from impl import shrincs


class StatelessSignatureLengthTest(unittest.TestCase):
  def test_stateless_signature_size_is_fixed(self):
    self.assertEqual(shrincs.SPHX_SIGNATURE_SIZE, 5776)

  def test_total_stateless_length_includes_indicator_byte(self):
    self.assertEqual(shrincs.SHRINCS_SL_SIGNATURE_SIZE, 1 + 5776)

  def test_stateful_signatures_are_shorter_than_stateless(self):
    self.assertLess(
      shrincs.SHRINCS_SF_SIGNATURE_SIZE_MAX, shrincs.SHRINCS_SL_SIGNATURE_SIZE
    )


if __name__ == '__main__':
  unittest.main()
