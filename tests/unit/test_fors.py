import hashlib
import unittest

from impl.shrincs import fors_pubkey_from_sig, fors_sign


class ForsTest(unittest.TestCase):
  def test_signature_and_recovered_key(self):
    sk_seed = bytes(range(16))
    pk_seed = bytes(range(16, 32))
    digest = bytes(range(239, 256))
    tree_address = 0x123456789
    keypair_index = 257

    # The expected values come from building all ten trees bottom up.
    # Check the signature bytes to cover the choice of path in each tree.
    signature = fors_sign(digest, sk_seed, pk_seed, 0, tree_address, keypair_index)
    self.assertEqual(
      hashlib.sha256(signature).hexdigest(),
      "3afcc48ca4291af7e02b5f1c6dbd47b084c0034f416e4f569636216dda8a0bb9",
    )

    # Compressing the ten roots directly gives the expected public key.
    pubkey = fors_pubkey_from_sig(signature, digest, pk_seed, 0, tree_address, keypair_index)
    self.assertEqual(pubkey, bytes.fromhex("656caf9e76c3b900a64674e422ed82aa"))
