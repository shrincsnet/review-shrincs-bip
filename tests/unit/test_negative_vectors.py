import unittest

from impl import shrincs
from tools import gen_test_vectors


class NegativeSignatureVectorTest(unittest.TestCase):
  @classmethod
  def setUpClass(cls):
    cls.vectors = gen_test_vectors.build_invalid_signature_vectors()

  def test_all_vectors_are_rejected(self):
    self.assertTrue(self.vectors)
    for vec in self.vectors:
      with self.subTest(reason=vec.reason):
        self.assertFalse(
          shrincs.shrincs_verify(vec.message, vec.signature, vec.ctx, vec.pubkey)
        )

  def test_vector_categories_are_present(self):
    reasons = [vec.reason for vec in self.vectors]
    for depth in (5, 6, 9, 12, 33, 63):
      self.assertIn(f'leaf_index high bit at leaf_depth {depth}', reasons)
    chain_rows = [r for r in reasons if r.startswith('corrupted WOTS+C chain')]
    self.assertEqual(len(chain_rows), shrincs.WOTS_C_CHAIN_COUNT)
    for path_name in ('stateful', 'stateless'):
      context_rows = [r for r in reasons if f'context mismatch on {path_name} path' in r]
      self.assertTrue(any('signed length 0' in r for r in context_rows))
      self.assertTrue(any('signed length 1' in r for r in context_rows))
      self.assertTrue(any('signed length 255, verified length 255' in r for r in context_rows))


if __name__ == '__main__':
  unittest.main()
