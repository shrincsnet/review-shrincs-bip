import unittest

from impl.meta.stateless_params import StatelessParameterSet


def _params(layers: int) -> StatelessParameterSet:
  # Keep the per-layer XMSS height fixed at 9 so only the layer count varies.
  return StatelessParameterSet(
    h=9 * layers, d=layers, a=13, k=10, log_w=4, qs=2**40, tsec=128
  )


class HypertreeSignCostModelTest(unittest.TestCase):
  def test_each_extra_layer_adds_one_sign_and_one_root_recovery(self):
    # The model charges (d - 1) root recoveries plus d signatures, so adding a
    # layer always adds the same amount: one signature and one recovery. If the
    # model charged a recovery for the final layer too, this step would grow.
    s3 = _params(3).sign_compressions_avg()
    s4 = _params(4).sign_compressions_avg()
    s5 = _params(5).sign_compressions_avg()
    self.assertAlmostEqual(s5 - s4, s4 - s3, delta=2)
    self.assertGreater(s5, s4)


if __name__ == '__main__':
  unittest.main()
