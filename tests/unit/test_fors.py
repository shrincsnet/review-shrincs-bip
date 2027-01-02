import unittest

from impl import shrincs
from impl.shrincs import (
  ForsRoots,
  SPHX_FORS_COUNT,
  SPHX_FORS_HEIGHT,
  FORS_DIGEST_SIZE,
  FORS_SIGNATURE_SIZE,
  T_k,
)


class ForsPublicKeyTests(unittest.TestCase):
  """
  A FORS keypair address has a single public key. Signing different digests
  must recover that same key, and the key must equal T_k over the roots of the
  individual FORS trees.
  """

  @classmethod
  def setUpClass(cls):
    cls.sk_seed = bytes(range(16))
    cls.pk_seed = bytes(range(100, 116))
    cls.layer = 0
    cls.tree_address = 3
    cls.keypair_index = 5

    cls.digest_a = bytes(range(FORS_DIGEST_SIZE))
    cls.digest_b = bytes((0xA5 ^ (7 * i)) & 0xFF for i in range(FORS_DIGEST_SIZE))

    cls.sig_a = shrincs.fors_sign(
      cls.digest_a, cls.sk_seed, cls.pk_seed, cls.layer, cls.tree_address, cls.keypair_index
    )
    cls.sig_b = shrincs.fors_sign(
      cls.digest_b, cls.sk_seed, cls.pk_seed, cls.layer, cls.tree_address, cls.keypair_index
    )

    cls.pk_a = cls._recover(cls.sig_a, cls.digest_a)
    cls.pk_b = cls._recover(cls.sig_b, cls.digest_b)

    roots = [
      shrincs.fors_node(
        cls.sk_seed, t, SPHX_FORS_HEIGHT, cls.pk_seed,
        cls.layer, cls.tree_address, cls.keypair_index,
      )
      for t in range(SPHX_FORS_COUNT)
    ]
    cls.expected_pk = T_k(
      cls.pk_seed,
      ForsRoots(cls.layer, cls.tree_address, cls.keypair_index),
      b''.join(roots),
    )

  @classmethod
  def _recover(cls, signature, digest):
    return shrincs.fors_pubkey_from_sig(
      signature, digest, cls.pk_seed, cls.layer, cls.tree_address, cls.keypair_index
    )

  def test_digests_are_distinct(self):
    self.assertNotEqual(self.digest_a, self.digest_b)
    self.assertNotEqual(self.sig_a, self.sig_b)

  def test_signature_size(self):
    self.assertEqual(len(self.sig_a), FORS_SIGNATURE_SIZE)
    self.assertEqual(len(self.sig_b), FORS_SIGNATURE_SIZE)

  def test_recovered_key_is_independent_of_digest(self):
    self.assertEqual(len(self.pk_a), 16)
    self.assertEqual(self.pk_a, self.pk_b)

  def test_recovered_key_matches_tk_over_tree_roots(self):
    self.assertEqual(self.pk_a, self.expected_pk)
    self.assertEqual(self.pk_b, self.expected_pk)

  def test_tampered_signature_recovers_different_key(self):
    tampered = bytearray(self.sig_a)
    tampered[0] ^= 0x01
    recovered = self._recover(bytes(tampered), self.digest_a)
    self.assertNotEqual(recovered, self.expected_pk)

  def test_wrong_digest_recovers_different_key(self):
    recovered = self._recover(self.sig_a, self.digest_b)
    self.assertNotEqual(recovered, self.expected_pk)


if __name__ == '__main__':
  unittest.main()
