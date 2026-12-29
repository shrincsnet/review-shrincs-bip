import unittest

from impl import shrincs


class ReferenceInputLimitsTest(unittest.TestCase):
    """Pins the input limits that the notes' helper scripts must also respect."""

    def test_balanced_depth_limit_is_64(self):
        self.assertEqual(shrincs.BXMSS_MAX_DEPTH, 64)
        self.assertLessEqual(shrincs.BXMSS_MAX_DEPTH, shrincs.FXMSS_INDEX_BITS)

    def test_shapes_are_only_unbalanced_and_balanced(self):
        self.assertEqual(shrincs.FXMSS_SHAPE_UNBALANCED, 0)
        self.assertEqual(shrincs.FXMSS_SHAPE_BALANCED, 1)

    def test_error_types_exist(self):
        self.assertTrue(issubclass(shrincs.InvalidFxmssStructure, shrincs.ShrincsError))
        self.assertTrue(issubclass(shrincs.ContextTooLong, shrincs.ShrincsError))

    def test_wots_c_digits_fit_in_the_digest(self):
        # chain_count * log2(chain size) must not exceed the 128-bit digest by
        # more than the final partial chain.
        self.assertLess(
            shrincs.WOTS_C_CHAIN_COUNT * shrincs.WOTS_C_CHAIN_BITS - 128,
            shrincs.WOTS_C_CHAIN_BITS,
        )


if __name__ == "__main__":
    unittest.main()
