import hashlib
import importlib.util
import os
import sys
import unittest

_IMPL_PATH = os.path.join(
  os.path.dirname(os.path.abspath(__file__)), "..", "..", "impl", "shrincs.py"
)
_spec = importlib.util.spec_from_file_location("shrincs_wots_vector_tests", _IMPL_PATH)
shrincs = importlib.util.module_from_spec(_spec)
sys.modules["shrincs_wots_vector_tests"] = shrincs
_spec.loader.exec_module(shrincs)

SF_WOTS_C_HASH = 16
SF_WOTS_C_PK = 17
SF_WOTS_C_GRIND = 22

PK_SEED = bytes(range(16, 32))
SK_SEED = bytes(range(16))


# Independent reference helpers built directly on hashlib.

def ref_adrs(height, index, address_type, w1=0, w2=0, w3=0):
  return (bytes([height]) + index.to_bytes(8, "big") + bytes([address_type])
          + w1.to_bytes(4, "big") + w2.to_bytes(4, "big") + w3.to_bytes(4, "big"))


def ref_tweak(pk_seed, adrs, data):
  return hashlib.sha256(pk_seed + bytes(48) + adrs + data).digest()[:16]


def ref_wots_c_pk(pk_seed, nodes, indexes, height=0, index=0):
  tips = []
  for chain, (node, start) in enumerate(zip(nodes, indexes)):
    for step in range(start, 15):
      node = ref_tweak(pk_seed, ref_adrs(height, index, SF_WOTS_C_HASH, 0, chain, step), node)
    tips.append(node)
  return ref_tweak(pk_seed, ref_adrs(height, index, SF_WOTS_C_PK), b"".join(tips))


def impl_wots_c_pk(pk_seed, nodes, indexes, height=0, index=0):
  tips = [
    shrincs.wots_c_chain_iter(node, start, 15, pk_seed, height, index, chain)
    for chain, (node, start) in enumerate(zip(nodes, indexes))
  ]
  return shrincs.T_sf(pk_seed, shrincs.WotsCPk(height, index), b"".join(tips))


def make_nodes():
  return [bytes([(7 * c + 3) % 256]) * 16 for c in range(32)]


def flip(node):
  return bytes([node[0] ^ 1]) + node[1:]


class WotsCChainLoopTests(unittest.TestCase):
  def test_paired_boundary_changes(self):
    indexes = [15] * 16 + [0] * 16
    base = make_nodes()
    only_first_half = list(base)
    only_first_half[0] = flip(base[0])
    only_second_half = list(base)
    only_second_half[16] = flip(base[16])
    both = list(only_first_half)
    both[16] = flip(base[16])

    results = []
    for nodes in (base, only_first_half, only_second_half, both):
      expected = ref_wots_c_pk(PK_SEED, nodes, indexes)
      self.assertEqual(impl_wots_c_pk(PK_SEED, nodes, indexes), expected)
      results.append(expected)
    self.assertEqual(len(set(results)), 4)

  def test_swap_of_chains_with_same_start_index(self):
    for start in (0, 7, 15):
      indexes = [start, start] + [(start + 1 + c) % 16 for c in range(30)]
      nodes = make_nodes()
      swapped = list(nodes)
      swapped[0], swapped[1] = nodes[1], nodes[0]

      control = ref_wots_c_pk(PK_SEED, nodes, indexes)
      self.assertEqual(impl_wots_c_pk(PK_SEED, nodes, indexes), control)

      swapped_pk = impl_wots_c_pk(PK_SEED, swapped, indexes)
      self.assertEqual(swapped_pk, ref_wots_c_pk(PK_SEED, swapped, indexes))
      self.assertNotEqual(swapped_pk, control)


class WotsTwRecoveryTests(unittest.TestCase):
  @staticmethod
  def _message():
    first = [((8 + k) << 4) | k for k in range(8)]
    second = [((8 + (k + 1) % 8) << 4) | ((k + 1) % 8) for k in range(8)]
    return bytes(first + second)

  @staticmethod
  def _nibbles(message):
    out = []
    for b in message:
      out += [b >> 4, b & 15]
    return out

  @staticmethod
  def _from_nibbles(nibbles):
    return bytes((nibbles[2 * i] << 4) | nibbles[2 * i + 1] for i in range(16))

  def test_digit_swaps_sixteen_apart(self):
    message = self._message()
    nibbles = self._nibbles(message)
    for i in range(16):
      self.assertNotEqual(nibbles[i], nibbles[i + 16])
    for k in range(16):
      self.assertGreater(nibbles[2 * k], nibbles[2 * k + 1])

    indexes = shrincs.wots_tw_message_to_indexes(message)
    self.assertEqual(len(indexes), shrincs.WOTS_TW_CHAIN_COUNT)
    self.assertEqual(indexes[:32], nibbles)
    self.assertEqual(indexes, shrincs.wots_tw_message_to_indexes_alt(message))

    pk = shrincs.wots_tw_pubkey_gen(SK_SEED, PK_SEED, 0, 0, 0)
    sig = shrincs.wots_tw_sign(message, SK_SEED, PK_SEED, 0, 0, 0)
    self.assertEqual(shrincs.wots_tw_pubkey_from_sig(sig, message, PK_SEED, 0, 0, 0), pk)

    # Swapping the two halves, or any single pair 16 apart, must not recover the key.
    swapped_halves = message[8:] + message[:8]
    self.assertNotEqual(
      shrincs.wots_tw_pubkey_from_sig(sig, swapped_halves, PK_SEED, 0, 0, 0), pk)
    for i in range(16):
      swapped = list(nibbles)
      swapped[i], swapped[i + 16] = swapped[i + 16], swapped[i]
      other = self._from_nibbles(swapped)
      self.assertNotEqual(
        shrincs.wots_tw_pubkey_from_sig(sig, other, PK_SEED, 0, 0, 0), pk, i)


class WotsAddressTypeTests(unittest.TestCase):
  def test_only_type_byte_differs(self):
    node = bytes(range(100, 116))
    expected_tw = ref_tweak(PK_SEED, ref_adrs(0, 0, 0), node)
    expected_c = ref_tweak(PK_SEED, ref_adrs(0, 0, SF_WOTS_C_HASH), node)
    self.assertNotEqual(expected_tw, expected_c)

    def tw():
      return shrincs.F(PK_SEED, shrincs.WotsTwHash(0, 0, 0, 0, 0), node)

    def c():
      return shrincs.F(PK_SEED, shrincs.WotsCHash(0, 0, 0, 0), node)

    first_tw, first_c = tw(), c()
    second_c, second_tw = c(), tw()
    self.assertEqual((first_tw, first_c), (expected_tw, expected_c))
    self.assertEqual((second_tw, second_c), (expected_tw, expected_c))


def _grind_hash(pk_seed, digest, counter):
  prefix = bytes(9) + bytes([SF_WOTS_C_GRIND])
  return hashlib.sha256(
    pk_seed + bytes(48) + prefix + digest + bytes(8) + counter.to_bytes(2, "big")
  ).digest()[:16]


_NIBBLE_SUM = [(b >> 4) + (b & 15) for b in range(256)]


def _grind_ok(pk_seed, digest, counter):
  h = _grind_hash(pk_seed, digest, counter)
  return sum(_NIBBLE_SUM[b] for b in h) == shrincs.WOTS_C_CONSTANT_SUM


def _find_digest(label, first_success, also_next):
  for n in range(5_000_000):
    digest = hashlib.sha256(label + n.to_bytes(4, "big")).digest()
    if not _grind_ok(PK_SEED, digest, first_success):
      continue
    if also_next and not _grind_ok(PK_SEED, digest, first_success + 1):
      continue
    if any(_grind_ok(PK_SEED, digest, c) for c in range(first_success)):
      continue
    return digest
  raise AssertionError("no digest found")


class WotsCCounterEdgeTests(unittest.TestCase):
  def _check(self, digest, expected_counter):
    result = shrincs.wots_c_grind_to_constant_sum(PK_SEED, digest, 0, 0)
    self.assertNotIsInstance(result, shrincs.Err)
    counter, indexes = result
    self.assertEqual(counter, expected_counter)
    expected_indexes = shrincs.base_2b(
      _grind_hash(PK_SEED, digest, expected_counter), 4, shrincs.WOTS_C_CHAIN_COUNT)
    self.assertEqual(list(indexes), expected_indexes)
    self.assertEqual(sum(indexes), shrincs.WOTS_C_CONSTANT_SUM)

  def test_first_success_at_255_with_256_also_valid(self):
    digest = _find_digest(b"first-255-", 255, also_next=True)
    self.assertTrue(_grind_ok(PK_SEED, digest, 256))
    self._check(digest, 255)

  def test_first_success_at_256(self):
    digest = _find_digest(b"first-256-", 256, also_next=False)
    self._check(digest, 256)


if __name__ == "__main__":
  unittest.main()
