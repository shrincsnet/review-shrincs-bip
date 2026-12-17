import hashlib
import hmac
import unittest

from impl import shrincs


def _reference(key: bytes, message: bytes) -> bytes:
  """First 16 bytes of HMAC-SHA256, computed with the standard library."""
  return hmac.new(key, message, hashlib.sha256).digest()[:16]


PK_SEED = bytes(range(16))
OPT_RAND = bytes(range(16, 32))
MESSAGE = b"hello"

KEY_A = bytes(range(0xA0, 0xB0))
KEY_B = bytes([KEY_A[0] ^ 0x01]) + KEY_A[1:]    # differs only in the first byte
KEY_C = KEY_A[:-1] + bytes([KEY_A[-1] ^ 0x80])  # differs only in the last byte
KEY_D = bytes(range(0x10, 0x20))                # unrelated key


class RandomizerKeyChangeTests(unittest.TestCase):
  def test_stateless_randomizer_key_changes_with_same_public_seed(self):
    # Nine calls; the public seed and message stay fixed, only the key changes.
    keys = [KEY_A, KEY_B, KEY_A, KEY_C, KEY_B, KEY_D, KEY_A, KEY_D, KEY_C]
    previous_key = None
    previous_out = None
    for key in keys:
      out = shrincs.PRF_msg_sl(key, OPT_RAND, MESSAGE)
      self.assertEqual(out, _reference(key, OPT_RAND + MESSAGE))
      if previous_key is not None and key != previous_key:
        self.assertNotEqual(out, previous_out)
      previous_key, previous_out = key, out

  def test_stateful_randomizer_key_and_leaf_changes_with_same_public_seed(self):
    # Nine calls; the public seed and message stay fixed. The key and/or the
    # signing leaf position change in both directions between calls.
    cases = [
      (KEY_A, 6, 0),
      (KEY_B, 6, 0),
      (KEY_A, 6, 0),
      (KEY_A, 6, 1),
      (KEY_A, 6, 0),
      (KEY_A, 5, 0),
      (KEY_C, 5, 0),
      (KEY_C, 6, 0),
      (KEY_A, 6, 0),
    ]
    previous = None
    previous_out = None
    for key, height, index in cases:
      out = shrincs.PRF_msg_sf(key, PK_SEED, height, index, MESSAGE)
      leaf = bytes([height]) + index.to_bytes(8, "big")
      expected = _reference(key + b"\xff" * 48, PK_SEED + leaf + MESSAGE)
      self.assertEqual(out, expected)
      if previous is not None and (key, height, index) != previous:
        self.assertNotEqual(out, previous_out)
      previous, previous_out = (key, height, index), out


if __name__ == "__main__":
  unittest.main()
