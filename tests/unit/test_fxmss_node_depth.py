import inspect
import unittest

from impl import shrincs


def _build_kwargs(depth):
  kwargs = {}
  for name in inspect.signature(shrincs._fxmss_node_impl).parameters:
    if name == "tree_depth":
      kwargs[name] = depth
    elif "seed" in name:
      kwargs[name] = bytes(16)
    elif "height" in name:
      kwargs[name] = 255
    else:
      kwargs[name] = 0
  return kwargs


class FxmssNodeDepthTest(unittest.TestCase):
  def test_depth_zero_is_rejected(self):
    self.assertIn("tree_depth", inspect.signature(shrincs._fxmss_node_impl).parameters)
    with self.assertRaises(AssertionError):
      shrincs.fxmss_node(**_build_kwargs(0))


if __name__ == "__main__":
  unittest.main()
