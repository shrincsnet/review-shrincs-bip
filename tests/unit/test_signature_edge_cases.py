import unittest
from binascii import unhexlify

from impl import shrincs


# Same keys as used by tools/gen_test_vectors.py.
UXMSS_6_SECKEY = unhexlify(
  b"9808b8a20a3985fe718939c9346d8965"
  b"d46620508f040f53774de8070795a061"
  b"759a6b5e090187b5ec68cd47e03b7339"
  b"b001fdf281e15e0cdf8f43c54ebc8a96"
  b"0006"
  b"08aaad9493ab2c607c3c3addfa746b6b"
)

UXMSS_255_SECKEY = unhexlify(
  b"da5224d25101b32ec768fe5d206ec439"
  b"c1fd6eedad5b4f07ead77a8a36b1158b"
  b"18c9d2e2458f0582e6c6b00c8730d32e"
  b"4f1e1570c8dba6513f40863fb1182bd0"
  b"00ff"
  b"3f9abe47a311611b9c19528571e21f23"
)


class SignatureEdgeCaseTests(unittest.TestCase):
  @classmethod
  def setUpClass(cls):
    cls.pk6 = shrincs.shrincs_pubkey_from_seckey(UXMSS_6_SECKEY)
    cls.pk255 = shrincs.shrincs_pubkey_from_seckey(UXMSS_255_SECKEY)

  def check_roundtrip(self, message, ctx, seckey, pubkey, state_ctr):
    sig = shrincs.shrincs_sign(message, ctx, seckey, state_ctr, None)
    self.assertNotIsInstance(sig, shrincs.Err, f'signing failed: {sig!r}')
    self.assertTrue(
      shrincs.shrincs_verify(message, sig, ctx, pubkey),
      f'verification failed for message length {len(message)}, state_ctr {state_ctr}',
    )
    self.assertFalse(shrincs.shrincs_verify(message + b'x', sig, ctx, pubkey))

  def test_stateful_message_length_sweep(self):
    # Covers every SHA-256 padding boundary of the hashed message inputs,
    # whatever framing the context adds in front of the message.
    for length in range(0, 131):
      with self.subTest(length=length):
        self.check_roundtrip(b'a' * length, b'', UXMSS_6_SECKEY, self.pk6, 0)

  def test_stateful_empty_message_with_context(self):
    self.check_roundtrip(b'', b'ctx-one', UXMSS_6_SECKEY, self.pk6, 1)

  def test_stateless_padding_boundary_lengths(self):
    for length in (53, 54, 61, 62, 63, 64):
      with self.subTest(length=length):
        self.check_roundtrip(b'a' * length, b'', UXMSS_6_SECKEY, self.pk6, None)

  def test_stateless_empty_message(self):
    self.check_roundtrip(b'', b'', UXMSS_6_SECKEY, self.pk6, None)
    self.check_roundtrip(b'', b'ctx-one', UXMSS_6_SECKEY, self.pk6, None)

  def test_stateful_leaf_depth_63_and_64(self):
    # state_ctr 62 -> leaf_depth 63, state_ctr 63 -> leaf_depth 64.
    for state_ctr in (62, 63):
      with self.subTest(state_ctr=state_ctr):
        self.check_roundtrip(b'hello', b'', UXMSS_255_SECKEY, self.pk255, state_ctr)


if __name__ == '__main__':
  unittest.main()
