import unittest
from decimal import Decimal, localcontext

from impl.meta.stateless_params import (
  StatelessParameterSet,
  compute_sigma_bhk19,
  donelimit,
  sigma_context,
)


BASE = dict(h=8, d=2, a=2, k=2, log_w=4, qs=4, tsec=128)


class StatelessParamsValidationTests(unittest.TestCase):
  def test_valid_parameters_construct(self):
    StatelessParameterSet(**BASE)
    StatelessParameterSet(**{**BASE, "log_w": 128})

  def test_invalid_parameters_rejected(self):
    bad = [
      {"a": 0}, {"a": -1},
      {"k": 0}, {"k": -1},
      {"log_w": 0}, {"log_w": -4}, {"log_w": 129},
      {"qs": 0}, {"qs": -1},
      {"tsec": 0}, {"tsec": -1},
    ]
    for override in bad:
      with self.subTest(override=override):
        with self.assertRaises(ValueError):
          StatelessParameterSet(**{**BASE, **override})


class SigmaBhk19Tests(unittest.TestCase):
  def test_single_signature_included(self):
    # leaves=2, a=1, k=1, one signature: p=1/2, forgery prob=1/2 -> sigma=1/4
    self.assertEqual(compute_sigma_bhk19(2, 1, 1, 1, 128), Decimal("0.25"))

  def test_single_signature_high_precision(self):
    sigma = compute_sigma_bhk19(2**63, 12, 14, 1, 128)
    with localcontext(sigma_context):
      expected = Decimal(1) / Decimal(2**231)
      self.assertGreater(sigma, 0)
      self.assertLess(abs(sigma / expected - 1), Decimal("1e-50"))

  def test_donelimit_not_rounded_to_one(self):
    with localcontext(sigma_context):
      self.assertLess(donelimit(128), 1)


class SlhDsaMetricsTests(unittest.TestCase):
  def setUp(self):
    self.params = dict(h=63, d=7, a=12, k=14, log_w=4, qs=2**64, tsec=128)

  def test_standalone_signature_size(self):
    slh = StatelessParameterSet(**self.params, indicator_bytes=0, extra_ctx_bytes=0)
    self.assertEqual(slh.signature_size(), 7856)
    self.assertEqual(
      slh.verify_compressions_per_byte(),
      round(slh.verify_compressions_max() / 7856, 3),
    )

  def test_default_framing_adds_indicator_byte(self):
    framed = StatelessParameterSet(**self.params)
    self.assertEqual(framed.indicator_bytes, 1)
    self.assertEqual(framed.extra_ctx_bytes, 16)
    self.assertEqual(framed.signature_size(), 7857)

  def test_meta_reference_size(self):
    from impl.meta import SLH_DSA_128S_SIGNATURE_SIZE
    self.assertEqual(SLH_DSA_128S_SIGNATURE_SIZE, 7856)


if __name__ == "__main__":
  unittest.main()
