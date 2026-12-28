import unittest

from impl.meta.stateless_params import StatelessParameterSet
from impl.meta.stateful_params import StatefulParameterSet


def _stateless(tsec=128):
  return StatelessParameterSet(h=45, d=5, a=13, k=10, log_w=4, qs=2**40, tsec=tsec)


class StatelessMessageLengthTests(unittest.TestCase):
  def test_defaults_match_explicit_values(self):
    p = _stateless()
    self.assertEqual(p.verify_compressions_max(),
                     p.verify_compressions_max(msg_len=32, ctx_len=0))
    self.assertEqual(p.sign_compressions_avg(),
                     p.sign_compressions_avg(msg_len=32, ctx_len=0))

  def test_threshold_at_54_bytes(self):
    p = _stateless()
    base = p.verify_compressions_max()
    # ctx + msg = 53 bytes still fits in the same two inner blocks.
    self.assertEqual(p.verify_compressions_max(msg_len=32, ctx_len=21), base)
    # ctx + msg = 54 bytes spills into a third block.
    self.assertEqual(p.verify_compressions_max(msg_len=32, ctx_len=22), base + 1)

  def test_max_context_adds_four_compressions(self):
    p = _stateless()
    self.assertEqual(p.verify_compressions_min(msg_len=32, ctx_len=255),
                     p.verify_compressions_min() + 4)
    self.assertEqual(p.verify_compressions_avg(msg_len=32, ctx_len=255),
                     p.verify_compressions_avg() + 4)

  def test_rejects_unsupported_tsec(self):
    for tsec in (192, 256, 64):
      with self.assertRaises(ValueError):
        _stateless(tsec=tsec)
    _stateless(tsec=128)


class StatefulMessageLengthTests(unittest.TestCase):
  def test_threshold_at_45_bytes(self):
    p = StatefulParameterSet(4)
    base = p.verify_compressions(1)
    self.assertEqual(p.verify_compressions(1, msg_len=32, ctx_len=0), base)
    self.assertEqual(p.verify_compressions(1, msg_len=32, ctx_len=12), base)
    self.assertEqual(p.verify_compressions(1, msg_len=32, ctx_len=13), base + 1)

  def test_max_context_adds_four_compressions(self):
    p = StatefulParameterSet(4)
    self.assertEqual(p.verify_compressions(1, msg_len=32, ctx_len=255),
                     p.verify_compressions(1) + 4)


if __name__ == "__main__":
  unittest.main()
