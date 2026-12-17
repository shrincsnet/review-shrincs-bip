import unittest

from tools import gen_test_vectors as gen


def _structure(inp):
  # The two bytes after the 64-byte seed material encode shape and depth.
  return inp.seckey[64:66]


class VectorInputCoverageTest(unittest.TestCase):
  def test_hedged_stateless_row(self):
    self.assertTrue(any(
      i.state_ctr is None and i.opt_rand is not None
      for i in gen.SIGNATURES_VALID_TEST_VEC_INPUTS
    ))

  def test_non_empty_ctx_on_both_paths(self):
    inputs = gen.SIGNATURES_VALID_TEST_VEC_INPUTS
    self.assertTrue(any(i.ctx and i.state_ctr is None for i in inputs))
    self.assertTrue(any(i.ctx and i.state_ctr is not None for i in inputs))

  def test_balanced_boundaries(self):
    inputs = gen.SIGNATURES_VALID_TEST_VEC_INPUTS
    def counters(structure):
      return {i.state_ctr for i in inputs if _structure(i) == structure}
    self.assertTrue({0, 31} <= counters(b"\x01\x05"))
    self.assertTrue({0, 255} <= counters(b"\x01\x08"))

  def test_large_grinding_counter_row(self):
    self.assertTrue(any(
      i.message == b"msg-60" and i.state_ctr == 0 and _structure(i) == b"\x01\x05"
      for i in gen.SIGNATURES_VALID_TEST_VEC_INPUTS
    ))

  def test_balanced_depth_9_keygen_row(self):
    self.assertTrue(any(
      i.balanced and i.depth == 9 for i in gen.KEYGEN_TEST_VEC_INPUTS
    ))
    self.assertFalse(any(i.depth >= 17 and i.balanced for i in gen.KEYGEN_TEST_VEC_INPUTS))


if __name__ == "__main__":
  unittest.main()
