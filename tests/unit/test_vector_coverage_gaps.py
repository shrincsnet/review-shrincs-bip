import unittest
from binascii import unhexlify

from impl import shrincs


# Same depth-6 unbalanced key as used by the published signature vectors.
UXMSS_DEPTH6_SECKEY = unhexlify(
  "9808b8a20a3985fe718939c9346d8965"
  "d46620508f040f53774de8070795a061"
  "759a6b5e090187b5ec68cd47e03b7339"
  "b001fdf281e15e0cdf8f43c54ebc8a96"
  "0006"
  "08aaad9493ab2c607c3c3addfa746b6b"
)


def expected_wots_tw_indexes(message: bytes) -> list:
  """Independent WOTS-TW message map: nibbles plus a big-endian base-16 checksum."""
  nibbles = []
  for b in message:
    nibbles.append(b >> 4)
    nibbles.append(b & 0x0F)
  checksum = sum(15 - n for n in nibbles)
  digits = [(checksum >> 8) & 0xF, (checksum >> 4) & 0xF, checksum & 0xF]
  return nibbles + digits


class WotsTwChecksumCoverage(unittest.TestCase):
  def test_chain_count(self):
    self.assertEqual(shrincs.WOTS_TW_CHAIN_COUNT, 35)
    self.assertEqual(shrincs.WOTS_TW_CHAIN_COUNT1, 32)
    self.assertEqual(shrincs.WOTS_TW_CHAIN_COUNT2, 3)

  def test_every_digit_at_every_message_position(self):
    messages = [bytes([(d << 4) | d] * 16) for d in range(16)]
    # Also exercise digits that differ between the high and low nibble.
    messages += [bytes([(d << 4) | (15 - d)] * 16) for d in range(16)]
    messages += [bytes(range(16)), bytes(range(255, 239, -1))]
    for message in messages:
      expected = expected_wots_tw_indexes(message)
      self.assertEqual(shrincs.wots_tw_message_to_indexes(message), expected)
      self.assertEqual(shrincs.wots_tw_message_to_indexes_alt(message), expected)

  def test_each_digit_is_seen_at_each_message_index(self):
    seen = [set() for _ in range(shrincs.WOTS_TW_CHAIN_COUNT1)]
    for d in range(16):
      indexes = shrincs.wots_tw_message_to_indexes(bytes([(d << 4) | d] * 16))
      for i in range(shrincs.WOTS_TW_CHAIN_COUNT1):
        seen[i].add(indexes[i])
    for digits in seen:
      self.assertEqual(digits, set(range(16)))


class LastUxmssCounter(unittest.TestCase):
  def sign(self, counter: int) -> bytes:
    signature = shrincs.shrincs_sign(b"hello", b"", UXMSS_DEPTH6_SECKEY, counter, None)
    self.assertNotIsInstance(signature, shrincs.Err)
    return signature

  def test_last_counter_signs_and_verifies(self):
    pubkey = shrincs.shrincs_pubkey_from_seckey(UXMSS_DEPTH6_SECKEY)
    depth = 6
    signature = self.sign(depth)
    self.assertTrue(shrincs.shrincs_verify(b"hello", signature, b"", pubkey))

  def test_last_counter_does_not_reuse_previous_leaf(self):
    last = self.sign(6)
    previous = self.sign(5)
    self.assertNotEqual(last, previous)


if __name__ == "__main__":
  unittest.main()
