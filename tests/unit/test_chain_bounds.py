import unittest

from impl import shrincs

NODE = bytes(range(16))
PK_SEED = bytes(16)


def tw_chain(start, stop):
  return shrincs.wots_tw_chain_iter(NODE, start, stop, PK_SEED, 0, 0, 0, 0)


def c_chain(start, stop):
  return shrincs.wots_c_chain_iter(NODE, start, stop, PK_SEED, 0, 0, 0)


class ChainBoundsTests(unittest.TestCase):
  def test_rejects_negative_start_equal_stop(self):
    for chain in (tw_chain, c_chain):
      with self.subTest(chain=chain.__name__):
        with self.assertRaises(ValueError):
          chain(-1, -1)

  def test_rejects_negative_start(self):
    for chain in (tw_chain, c_chain):
      with self.subTest(chain=chain.__name__):
        with self.assertRaises(ValueError):
          chain(-1, 3)

  def test_rejects_stop_too_large(self):
    for chain in (tw_chain, c_chain):
      with self.subTest(chain=chain.__name__):
        with self.assertRaises(ValueError):
          chain(0, 16)
        with self.assertRaises(ValueError):
          chain(16, 16)

  def test_rejects_start_after_stop(self):
    for chain in (tw_chain, c_chain):
      with self.subTest(chain=chain.__name__):
        with self.assertRaises(ValueError):
          chain(5, 4)

  def test_valid_start_equal_stop_returns_node(self):
    for chain in (tw_chain, c_chain):
      with self.subTest(chain=chain.__name__):
        self.assertEqual(chain(0, 0), NODE)
        self.assertEqual(chain(15, 15), NODE)

  def test_valid_range_hashes_node(self):
    for chain in (tw_chain, c_chain):
      with self.subTest(chain=chain.__name__):
        out = chain(0, 15)
        self.assertEqual(len(out), 16)
        self.assertNotEqual(out, NODE)


if __name__ == '__main__':
  unittest.main()
