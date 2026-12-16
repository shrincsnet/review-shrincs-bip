import unittest

from impl.shrincs import (
  wots_c_map_digest, wots_tw_message_to_indexes, wots_tw_message_to_indexes_alt,
)


class WotsChecksumTest(unittest.TestCase):
  def test_wots_tw_checksum_digits(self):
    # The worked example has digit sum 220, giving checksum 480 - 220 = 0x104.
    example = bytes.fromhex("ab223cf812822a9d") * 2
    digits = [10, 11, 2, 2, 3, 12, 15, 8, 1, 2, 8, 2, 2, 10, 9, 13] * 2
    cases = [
      (example, digits + [1, 0, 4]),
      (bytes(16), [0] * 32 + [1, 14, 0]),
      (b"\xff" * 16, [15] * 32 + [0, 0, 0]),
      (b"\x23" * 16, [2, 3] * 16 + [1, 9, 0]),
    ]
    for message, expected in cases:
      with self.subTest(message=message.hex()):
        self.assertEqual(wots_tw_message_to_indexes(message), expected)
        self.assertEqual(wots_tw_message_to_indexes_alt(message), expected)

  def test_wots_c_requires_sum_240(self):
    pk_seed = b"\x68" * 16
    digest = bytes(32)
    # At height 254 and index 1 the first 32 hex digits of SHA-256
    # sum to 239, 240 and 241 for the three counters below.
    expected = [int(d, 16) for d in "e5b57368f73f8eeee005c44a29664465"]
    self.assertIsNone(wots_c_map_digest(pk_seed, digest, 254, 1, 28))
    self.assertEqual(wots_c_map_digest(pk_seed, digest, 254, 1, 65534), expected)
    self.assertIsNone(wots_c_map_digest(pk_seed, digest, 254, 1, 65535))
