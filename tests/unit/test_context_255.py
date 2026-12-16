import unittest
from binascii import unhexlify
from unittest import mock

from impl import shrincs

# UXMSS depth 6 secret key (same key used by the signature vectors).
SECKEY = unhexlify(
  "9808b8a20a3985fe718939c9346d8965"
  "d46620508f040f53774de8070795a061"
  "759a6b5e090187b5ec68cd47e03b7339"
  "b001fdf281e15e0cdf8f43c54ebc8a96"
  "0006"
  "08aaad9493ab2c607c3c3addfa746b6b"
)

MESSAGE = b"hello"
CTX_255 = bytes(i % 256 for i in range(255))
CTX_256 = CTX_255 + b"\x00"


class TestContext255(unittest.TestCase):
  @classmethod
  def setUpClass(cls):
    cls.pubkey = shrincs.shrincs_pubkey_from_seckey(SECKEY)

  def test_stateful_255_byte_context(self):
    sig = shrincs.shrincs_sign(MESSAGE, CTX_255, SECKEY, 0, None)
    self.assertNotIsInstance(sig, shrincs.Err)
    self.assertTrue(shrincs.shrincs_verify(MESSAGE, sig, CTX_255, self.pubkey))
    self.assertFalse(shrincs.shrincs_verify(MESSAGE, sig, CTX_255[:-1], self.pubkey))
    self.assertFalse(shrincs.shrincs_verify(MESSAGE, sig, CTX_256, self.pubkey))

  def test_stateless_255_byte_context(self):
    sig = shrincs.shrincs_sign(MESSAGE, CTX_255, SECKEY, None, None)
    self.assertNotIsInstance(sig, shrincs.Err)
    self.assertTrue(shrincs.shrincs_verify(MESSAGE, sig, CTX_255, self.pubkey))
    self.assertFalse(shrincs.shrincs_verify(MESSAGE, sig, CTX_255[:-1], self.pubkey))
    self.assertFalse(shrincs.shrincs_verify(MESSAGE, sig, CTX_256, self.pubkey))

  def test_256_byte_context_refused_by_sign(self):
    for state_ctr in (0, None):
      res = shrincs.shrincs_sign(MESSAGE, CTX_256, SECKEY, state_ctr, None)
      self.assertIsInstance(res, shrincs.Err)
      self.assertIsInstance(res.error, shrincs.ContextTooLong)


class TestBalancedDepthLimits(unittest.TestCase):
  SEED = bytes(range(48))

  def test_balanced_depths_above_limit_refused(self):
    for depth in range(shrincs.BXMSS_MAX_DEPTH + 1, 256):
      res = shrincs.shrincs_keygen(
        self.SEED, bytes([shrincs.FXMSS_SHAPE_BALANCED, depth])
      )
      self.assertIsInstance(res, shrincs.Err, f"depth {depth}")
      self.assertIsInstance(res.error, shrincs.InvalidFxmssStructure, f"depth {depth}")

  def test_balanced_depth_64_accepted(self):
    # A full depth-64 tree is far too large to compute, so stub the FXMSS node.
    with mock.patch.object(shrincs, "fxmss_node", lambda *a, **k: bytes(16)):
      res = shrincs.shrincs_keygen(
        self.SEED,
        bytes([shrincs.FXMSS_SHAPE_BALANCED, shrincs.BXMSS_MAX_DEPTH]),
      )
    self.assertNotIsInstance(res, shrincs.Err)


if __name__ == "__main__":
  unittest.main()
