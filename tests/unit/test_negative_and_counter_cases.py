# Negative-structure, counter-boundary and digest-to-index map tests.

import unittest
from unittest.mock import patch

from impl import shrincs
from impl.shrincs import (
  Err, InvalidFxmssStructure, WotsCGrindExhausted,
  shrincs_keygen, shrincs_sign, shrincs_verify,
  wots_c_grind_to_constant_sum, wots_c_map_digest,
)

SEED = bytes(range(48))
MESSAGE = b"hello"

INVALID_STRUCTURES = [
  bytes.fromhex("0000"),  # unbalanced, depth zero
  bytes.fromhex("0100"),  # balanced, depth zero
  bytes.fromhex("0141"),  # balanced, depth 65
  bytes.fromhex("01ff"),  # balanced, depth 255
  bytes.fromhex("0205"),  # reserved shape
  bytes.fromhex("ff05"),  # reserved shape
]


def nibbles_to_bytes(nibbles):
  assert len(nibbles) % 2 == 0
  return bytes((nibbles[i] << 4) | nibbles[i + 1] for i in range(0, len(nibbles), 2))


# Asymmetric, order-sensitive digits whose sum is 240.
EXPECTED_INDEXES = (
  [15, 0, 14, 1, 13, 2, 12, 3, 11, 4, 10, 5, 9, 6, 8, 7]
  + [7, 8, 6, 9, 5, 10, 4, 11, 3, 12, 2, 13, 1, 14, 0, 15]
)


class InvalidStructureTest(unittest.TestCase):
  def test_keygen_rejects_invalid_structures(self):
    for structure in INVALID_STRUCTURES:
      with self.subTest(sf_structure=structure.hex()):
        self.assertEqual(shrincs_keygen(SEED, structure), Err(InvalidFxmssStructure()))

  def test_sign_rejects_invalid_structures(self):
    keypair = shrincs_keygen(SEED, bytes([shrincs.FXMSS_SHAPE_UNBALANCED, 3]))
    assert not isinstance(keypair, Err), keypair
    sk, _ = keypair
    for structure in INVALID_STRUCTURES:
      broken = sk[:64] + structure + sk[66:]
      for state_ctr in (0, None):
        with self.subTest(sf_structure=structure.hex(), state_ctr=state_ctr):
          self.assertEqual(
            shrincs_sign(MESSAGE, b"", broken, state_ctr, None),
            Err(InvalidFxmssStructure()),
          )


class TamperedCounterTest(unittest.TestCase):
  def test_mutated_grinding_counter_is_rejected(self):
    keypair = shrincs_keygen(SEED, bytes([shrincs.FXMSS_SHAPE_UNBALANCED, 3]))
    assert not isinstance(keypair, Err), keypair
    sk, pk = keypair
    sig = shrincs_sign(MESSAGE, b"", sk, 0, None)
    assert not isinstance(sig, Err), sig
    self.assertTrue(shrincs_verify(MESSAGE, sig, b"", pk))

    # Header byte, 16-byte randomizer and one leaf byte precede the counter.
    for offset in (18, 19):
      for mask in (0x01, 0x80, 0xFF):
        mutated = bytearray(sig)
        mutated[offset] ^= mask
        with self.subTest(offset=offset, mask=mask):
          self.assertFalse(shrincs_verify(MESSAGE, bytes(mutated), b"", pk))


class CounterBoundaryTest(unittest.TestCase):
  def test_only_counter_65534_passes(self):
    indexes = list(EXPECTED_INDEXES)

    def fake_map(pk_seed, digest, node_height, node_index, counter):
      return indexes if counter == 65534 else None

    with patch("impl.shrincs.wots_c_map_digest", fake_map):
      result = wots_c_grind_to_constant_sum(bytes(16), bytes(32), 1, 0)
    assert not isinstance(result, Err), result
    self.assertEqual(result[0], 65534)
    self.assertEqual(result[1], indexes)

  def test_all_counters_failing_is_exhausted(self):
    with patch("impl.shrincs.wots_c_map_digest", lambda *args: None):
      result = wots_c_grind_to_constant_sum(bytes(16), bytes(32), 1, 0)
    self.assertEqual(result, Err(WotsCGrindExhausted()))


class DigestToIndexMapTest(unittest.TestCase):
  def map_with_hash(self, hashed: bytes):
    with patch("impl.shrincs.H_grind", lambda *args, **kwargs: hashed):
      return wots_c_map_digest(bytes(16), bytes(32), 0, 0, 0)

  def test_constant_sum_and_chain_count(self):
    self.assertEqual(shrincs.WOTS_C_CHAIN_COUNT, 32)
    self.assertEqual(sum(EXPECTED_INDEXES), shrincs.WOTS_C_CONSTANT_SUM)

  def test_all_indexes_returned_in_order(self):
    hashed = nibbles_to_bytes(EXPECTED_INDEXES)
    self.assertEqual(len(hashed), 16)
    self.assertEqual(self.map_with_hash(hashed), EXPECTED_INDEXES)

  def test_wrong_sums_are_rejected(self):
    for delta in (-1, 1):
      nibbles = list(EXPECTED_INDEXES)
      # Index 1 is 0 and index 0 is 15, so adjust whichever stays in range.
      if delta == -1:
        nibbles[0] -= 1
      else:
        nibbles[1] += 1
      with self.subTest(delta=delta):
        self.assertNotEqual(sum(nibbles), shrincs.WOTS_C_CONSTANT_SUM)
        self.assertIsNone(self.map_with_hash(nibbles_to_bytes(nibbles)))


if __name__ == "__main__":
  unittest.main()
