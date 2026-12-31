import unittest
from binascii import unhexlify
from unittest import mock

from impl import shrincs


SECKEY = unhexlify(
  "9808b8a20a3985fe718939c9346d8965"
  "d46620508f040f53774de8070795a061"
  "759a6b5e090187b5ec68cd47e03b7339"
  "b001fdf281e15e0cdf8f43c54ebc8a96"
  "0006"
  "08aaad9493ab2c607c3c3addfa746b6b"
)


def _address_arg(args, kwargs):
  for value in list(args) + list(kwargs.values()):
    if isinstance(value, shrincs.Address):
      return value
  return None


class StatelessInternalMapping(unittest.TestCase):
  """
  Signs one message on the stateless path while recording the addresses and
  digests that flow through the hash functions, then checks the recorded
  values against independent expectations.
  """

  @classmethod
  def setUpClass(cls):
    cls.addresses = {
      shrincs.WotsTwHash: [],
      shrincs.WotsTwPk: [],
      shrincs.WotsTwPrf: [],
      shrincs.XmssTree: [],
    }
    cls.fors_sk = {}   # forest-wide leaf index -> secret leaf value
    cls.digests = []

    orig_F = shrincs.F
    orig_H = shrincs.H
    orig_T_sl = shrincs.T_sl
    orig_PRF = shrincs.PRF
    orig_H_msg_sl = shrincs.H_msg_sl

    def record(*args, **kwargs):
      adrs = _address_arg(args, kwargs)
      for kind, store in cls.addresses.items():
        if type(adrs) is kind:
          store.append(adrs)
      return adrs

    def spy_F(*args, **kwargs):
      record(*args, **kwargs)
      return orig_F(*args, **kwargs)

    def spy_H(*args, **kwargs):
      record(*args, **kwargs)
      return orig_H(*args, **kwargs)

    def spy_T_sl(*args, **kwargs):
      record(*args, **kwargs)
      return orig_T_sl(*args, **kwargs)

    def spy_PRF(*args, **kwargs):
      adrs = record(*args, **kwargs)
      out = orig_PRF(*args, **kwargs)
      if type(adrs) is shrincs.ForsPrf:
        cls.fors_sk[adrs.tree_index] = out
      return out

    def spy_H_msg_sl(*args, **kwargs):
      out = orig_H_msg_sl(*args, **kwargs)
      cls.digests.append(out)
      return out

    with mock.patch.object(shrincs, 'F', spy_F), \
         mock.patch.object(shrincs, 'H', spy_H), \
         mock.patch.object(shrincs, 'T_sl', spy_T_sl), \
         mock.patch.object(shrincs, 'PRF', spy_PRF), \
         mock.patch.object(shrincs, 'H_msg_sl', spy_H_msg_sl):
      cls.signature = shrincs.shrincs_sign(b"hello", b"", SECKEY, None, None)

  def test_signature_is_produced(self):
    self.assertIsInstance(self.signature, bytes)
    self.assertEqual(len(self.signature), shrincs.SHRINCS_SL_SIGNATURE_SIZE)

  def test_xmss_tree_addresses_match_wots_tree_addresses(self):
    def by_layer(kind):
      layers = {}
      for adrs in self.addresses[kind]:
        layers.setdefault(adrs.height, set()).add(adrs.index)
      return layers

    xmss = by_layer(shrincs.XmssTree)
    wots_hash = by_layer(shrincs.WotsTwHash)
    wots_pk = by_layer(shrincs.WotsTwPk)
    wots_prf = by_layer(shrincs.WotsTwPrf)

    expected_layers = set(range(shrincs.SPHX_LAYER_COUNT))
    for layers in (xmss, wots_hash, wots_pk, wots_prf):
      self.assertEqual(set(layers), expected_layers)

    for layer in expected_layers:
      # Exactly one XMSS tree is used per layer, and every node hash in it
      # carries the same tree address as the WOTS-TW addresses of that tree.
      self.assertEqual(len(wots_hash[layer]), 1)
      self.assertEqual(xmss[layer], wots_hash[layer])
      self.assertEqual(wots_pk[layer], wots_hash[layer])
      self.assertEqual(wots_prf[layer], wots_hash[layer])

    # The check is only meaningful if some layer uses a nonzero tree address.
    self.assertTrue(any(
      next(iter(xmss[layer])) != 0 for layer in expected_layers
    ))

  def test_fors_signs_leaves_selected_by_digest(self):
    self.assertGreaterEqual(len(self.digests), 1)
    md = self.digests[0][:shrincs.FORS_DIGEST_SIZE]
    self.assertEqual(len(md), 17)

    # Independent calculation: split the leading 130 bits of the 17-byte
    # digest into ten 13-bit indices.
    value = int.from_bytes(md, "big")
    total_bits = 8 * len(md)
    width = shrincs.SPHX_FORS_HEIGHT
    self.assertEqual(width, 13)
    indices = [
      (value >> (total_bits - width * (i + 1))) & ((1 << width) - 1)
      for i in range(shrincs.SPHX_FORS_COUNT)
    ]
    self.assertEqual(len(indices), 10)

    # The FORS secret leaf of tree i at the selected index must appear in
    # the signature, and the ten values must appear in tree order.
    positions = []
    for i, idx in enumerate(indices):
      leaf = i * (1 << width) + idx
      self.assertIn(leaf, self.fors_sk)
      pos = self.signature.find(self.fors_sk[leaf])
      self.assertGreaterEqual(pos, 0, f"tree {i}: selected leaf {idx} not signed")
      positions.append(pos)
    self.assertEqual(positions, sorted(positions))
    self.assertEqual(len(set(positions)), len(positions))


if __name__ == "__main__":
  unittest.main()
