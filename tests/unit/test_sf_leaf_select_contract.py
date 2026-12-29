import inspect
import unittest

from impl import shrincs


class SfLeafSelectContractTest(unittest.TestCase):
    def test_reference_function_exists_with_expected_parameters(self):
        self.assertTrue(callable(shrincs.shrincs_sf_leaf_select))
        params = list(inspect.signature(shrincs.shrincs_sf_leaf_select).parameters)
        self.assertEqual(len(params), 2)


if __name__ == "__main__":
    unittest.main()
