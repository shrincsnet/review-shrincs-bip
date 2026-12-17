"""
Regression tests for two gaps in the test-vector coverage:

1. H_msg must bind the root of the public key. A signature made over a digest
   that omits the root can be valid by itself, and must still fail against the
   digest that includes the root.
2. A precompute-only byte-swap slip when loading the pk_seed block is invisible
   for zero or word-palindromic seeds. A non-palindromic seed exposes it in
   every word. The midstate is checked against a straight SHA-256 computation.
"""

import importlib.util
import hashlib
import math
import os
import struct
import sys
import unittest

_IMPL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "impl", "shrincs.py")
_spec = importlib.util.spec_from_file_location("shrincs_impl_under_test", _IMPL)
S = importlib.util.module_from_spec(_spec)
sys.modules["shrincs_impl_under_test"] = S
_spec.loader.exec_module(S)


# Minimal reference SHA-256 with explicit midstate access.

def _primes(n):
  out, c = [], 2
  while len(out) < n:
    if all(c % p for p in out):
      out.append(c)
    c += 1
  return out

def _icbrt(n):
  lo, hi = 0, 1 << (n.bit_length() // 3 + 2)
  while lo < hi:
    mid = (lo + hi + 1) // 2
    if mid ** 3 <= n:
      lo = mid
    else:
      hi = mid - 1
  return lo

_P = _primes(64)
_K = [_icbrt(p << 96) & 0xFFFFFFFF for p in _P]
_H0 = [math.isqrt(p << 64) & 0xFFFFFFFF for p in _P[:8]]
_M32 = 0xFFFFFFFF

def _rotr(x, n):
  return ((x >> n) | (x << (32 - n))) & _M32

def _compress(state, block, little_endian_words=False):
  """
  One SHA-256 compression. With `little_endian_words=True` the message words
  are loaded without the required byte swap, modelling the slip under test.
  """
  assert len(block) == 64
  w = list(struct.unpack(("<16I" if little_endian_words else ">16I"), block))
  for i in range(16, 64):
    s0 = _rotr(w[i-15], 7) ^ _rotr(w[i-15], 18) ^ (w[i-15] >> 3)
    s1 = _rotr(w[i-2], 17) ^ _rotr(w[i-2], 19) ^ (w[i-2] >> 10)
    w.append((w[i-16] + s0 + w[i-7] + s1) & _M32)
  a, b, c, d, e, f, g, h = state
  for i in range(64):
    S1 = _rotr(e, 6) ^ _rotr(e, 11) ^ _rotr(e, 25)
    ch = (e & f) ^ (~e & _M32 & g)
    t1 = (h + S1 + ch + _K[i] + w[i]) & _M32
    S0 = _rotr(a, 2) ^ _rotr(a, 13) ^ _rotr(a, 22)
    maj = (a & b) ^ (a & c) ^ (b & c)
    t2 = (S0 + maj) & _M32
    h, g, f, e, d, c, b, a = g, f, e, (d + t1) & _M32, c, b, a, (t1 + t2) & _M32
  return [(x + y) & _M32 for x, y in zip(state, [a, b, c, d, e, f, g, h])]

def _pad(msg, prefix_len):
  total = prefix_len + len(msg)
  return msg + b"\x80" + bytes((-(len(msg) + 9)) % 64) + (total * 8).to_bytes(8, "big")

def _midstate(pk_seed, buggy=False):
  return _compress(list(_H0), pk_seed + bytes(48), little_endian_words=buggy)

def _hash_from_midstate(pk_seed, rest, buggy=False):
  state = _midstate(pk_seed, buggy)
  padded = _pad(rest, 64)
  for i in range(0, len(padded), 64):
    state = _compress(state, padded[i:i+64])
  return b"".join(struct.pack(">I", x) for x in state)


NON_PALINDROMIC_SEED = bytes(range(1, 17))
PALINDROMIC_SEED = bytes.fromhex("11222211") * 4


class ReferenceSha256Test(unittest.TestCase):
  def test_reference_matches_hashlib(self):
    for msg in (b"", b"abc", bytes(range(200))):
      state = list(_H0)
      padded = _pad(msg, 0)
      for i in range(0, len(padded), 64):
        state = _compress(state, padded[i:i+64])
      digest = b"".join(struct.pack(">I", x) for x in state)
      self.assertEqual(digest, hashlib.sha256(msg).digest())


class PkSeedMidstateTest(unittest.TestCase):
  def test_every_word_of_seed_is_non_palindromic(self):
    for i in range(4):
      word = NON_PALINDROMIC_SEED[4*i:4*i+4]
      self.assertNotEqual(word, word[::-1])

  def test_missing_swap_is_visible_for_every_word(self):
    good = _midstate(NON_PALINDROMIC_SEED)
    self.assertNotEqual(good, _midstate(NON_PALINDROMIC_SEED, buggy=True))
    # Each word on its own is enough to expose the slip.
    for i in range(4):
      seed = bytes(4*i) + NON_PALINDROMIC_SEED[4*i:4*i+4] + bytes(12 - 4*i)
      self.assertNotEqual(_midstate(seed), _midstate(seed, buggy=True), f"word {i}")

  def test_missing_swap_is_hidden_for_zero_and_palindromic_seeds(self):
    # Documents why such seeds are insufficient as the only test seeds.
    for seed in (bytes(16), PALINDROMIC_SEED):
      self.assertEqual(_midstate(seed), _midstate(seed, buggy=True))

  def test_tweaked_hashes_match_straight_sha256(self):
    pk = NON_PALINDROMIC_SEED
    digest = bytes(range(32))
    m16 = bytes(range(100, 116))
    m32 = bytes(range(50, 82))

    adrs = S.WotsCHash(3, 5, 7, 9)
    self.assertEqual(S.F(pk, adrs, m16), _hash_from_midstate(pk, adrs.serialize() + m16)[:16])

    adrs = S.FxmssTree(2, 6)
    self.assertEqual(S.H(pk, adrs, m32), _hash_from_midstate(pk, adrs.serialize() + m32)[:16])

    adrs = S.WotsTwPk(1, 2, 3)
    chains = bytes(i % 251 for i in range(S.WOTS_TW_CHAINS_SIZE))
    self.assertEqual(S.T_sl(pk, adrs, chains), _hash_from_midstate(pk, adrs.serialize() + chains)[:16])

    adrs = S.WotsCPrf(0, 1, S.FXMSS_SHAPE_BALANCED, 4, 2)
    sk = bytes(range(200, 216))
    self.assertEqual(S.PRF(pk, sk, adrs), _hash_from_midstate(pk, adrs.serialize() + sk)[:16])

    adrs = S.WotsCGrind(1, 2)
    expected = _hash_from_midstate(
      pk, adrs.serialize()[:10] + digest + bytes(8) + (513).to_bytes(2, "big"))[:16]
    self.assertEqual(S.H_grind(pk, adrs, digest, 513), expected)

  def test_buggy_midstate_gives_wrong_tweaked_hash(self):
    pk = NON_PALINDROMIC_SEED
    adrs = S.WotsCHash(3, 5, 7, 9)
    m = bytes(16)
    wrong = _hash_from_midstate(pk, adrs.serialize() + m, buggy=True)[:16]
    self.assertNotEqual(S.F(pk, adrs, m), wrong)


class HMsgRootBindingTest(unittest.TestCase):
  R = bytes(range(16))
  PK_SEED = NON_PALINDROMIC_SEED
  ROOT_A = bytes(range(32, 48))
  ROOT_B = bytes(range(64, 80))
  MSG = b"root binding test message"

  def test_stateless_digest_binds_root(self):
    omitted = S.sha256(
      self.R + self.PK_SEED + S.sha256(self.R + self.PK_SEED + self.MSG) + S.zeros(4))
    a = S.H_msg_sl(self.R, self.PK_SEED, self.ROOT_A, self.MSG)
    b = S.H_msg_sl(self.R, self.PK_SEED, self.ROOT_B, self.MSG)
    self.assertNotEqual(a, b)
    self.assertNotEqual(a, omitted)
    self.assertNotEqual(b, omitted)

  def test_stateful_digest_binds_root(self):
    leaf = S.to_bytes(3, 1) + S.to_bytes(2, 8)
    omitted = S.sha256(
      self.R + self.PK_SEED + S.sha256(self.R + self.PK_SEED + leaf + self.MSG) + leaf)
    a = S.H_msg_sf(self.R, self.PK_SEED, self.ROOT_A, 3, 2, self.MSG)
    b = S.H_msg_sf(self.R, self.PK_SEED, self.ROOT_B, 3, 2, self.MSG)
    self.assertNotEqual(a, b)
    self.assertNotEqual(a, omitted)
    self.assertNotEqual(b, omitted)

  def test_signature_over_root_omitting_digest_fails_against_bound_digest(self):
    sk_seed = bytes(range(150, 166))
    omitted = S.sha256(
      self.R + self.PK_SEED + S.sha256(self.R + self.PK_SEED + self.MSG) + S.zeros(4))
    bound = S.H_msg_sl(self.R, self.PK_SEED, self.ROOT_A, self.MSG)

    pk = S.wots_tw_pubkey_gen(sk_seed, self.PK_SEED, 0, 0, 0)
    sig = S.wots_tw_sign(omitted[:16], sk_seed, self.PK_SEED, 0, 0, 0)

    # The one-time signature is valid for the digest that omits the root...
    self.assertEqual(
      S.wots_tw_pubkey_from_sig(sig, omitted[:16], self.PK_SEED, 0, 0, 0), pk)
    # ...and fails only because the verifier's digest binds the root.
    self.assertNotEqual(
      S.wots_tw_pubkey_from_sig(sig, bound[:16], self.PK_SEED, 0, 0, 0), pk)


if __name__ == "__main__":
  unittest.main()
