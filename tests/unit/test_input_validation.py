import unittest

from impl.meta.common import num_messages_sum, sha256_compressions
from impl.meta.stateful_params import StatefulParameterSet
from impl.meta import stateless_params as sl


class CommonHelperValidation(unittest.TestCase):
  def test_sha256_compressions_valid(self):
    self.assertEqual(sha256_compressions(0), 1)
    self.assertEqual(sha256_compressions(55), 1)
    self.assertEqual(sha256_compressions(56), 2)
    self.assertEqual(sha256_compressions(64), 2)

  def test_sha256_compressions_rejects_bad_input(self):
    for bad in (55.5, float('nan'), float('inf'), True, False, None, "1"):
      with self.subTest(bad=bad):
        with self.assertRaises(TypeError):
          sha256_compressions(bad)
    with self.assertRaises(ValueError):
      sha256_compressions(-1)

  def test_num_messages_sum_valid(self):
    # Two dice with faces 0 and 1: sum 1 can be reached two ways.
    self.assertEqual(num_messages_sum(2, 2, 1), 2)
    self.assertEqual(num_messages_sum(2, 2, 0), 1)
    self.assertEqual(num_messages_sum(2, 2, 2), 1)

  def test_num_messages_sum_rejects_bad_input(self):
    for args in ((True, 2, 1), (2, True, 1), (2, 2, True),
                 (False, 2, 1), (2.0, 2, 1), (2, 2.0, 1), (2, 2, 1.0)):
      with self.subTest(args=args):
        with self.assertRaises(TypeError):
          num_messages_sum(*args)


class StatefulParameterSetValidation(unittest.TestCase):
  def test_valid(self):
    self.assertEqual(StatefulParameterSet(4).chain_count(), 32)

  def test_rejects_non_int(self):
    for bad in (4.0, 3.5, True, False, float('nan'), "4", None):
      with self.subTest(bad=bad):
        with self.assertRaises(TypeError):
          StatefulParameterSet(bad)

  def test_rejects_out_of_range(self):
    for bad in (0, -1, 129):
      with self.subTest(bad=bad):
        with self.assertRaises(ValueError):
          StatefulParameterSet(bad)


class StatelessHelperValidation(unittest.TestCase):
  def test_chain_counts_valid(self):
    count1, count2, checksum_max = sl.wots_tw_chain_counts(4)
    self.assertEqual(count1, 32)
    self.assertEqual(checksum_max, 32 * 15)
    self.assertEqual(count2, 3)

  def test_float_log_w_does_not_reuse_int_cache(self):
    sl.wots_tw_chain_counts(4)
    sl.wots_tw_chain_costs(bytes(16), 4)
    with self.assertRaises(TypeError):
      sl.wots_tw_chain_counts(4.0)
    with self.assertRaises(TypeError):
      sl.wots_tw_chain_costs(bytes(16), 4.0)
    with self.assertRaises(TypeError):
      sl.wots_tw_checksum_index_avg(4.0, 32, 3)

  def test_bool_and_nonpositive_log_w(self):
    with self.assertRaises(TypeError):
      sl.wots_tw_chain_counts(True)
    with self.assertRaises(ValueError):
      sl.wots_tw_chain_counts(0)
    with self.assertRaises(ValueError):
      sl.wots_tw_chain_counts(-4)

  def test_compute_sigma_rejects_bad_leaves(self):
    for bad in (0, -1, -10, -1000, -(2**45), 2.0, True):
      with self.subTest(bad=bad):
        with self.assertRaises(ValueError):
          sl.compute_sigma(bad, 4, 2, 5, 128)

  def test_qhitprob_valid(self):
    self.assertAlmostEqual(float(sl.qhitprob(10, 5, 0)), 0.9**5, places=12)
    self.assertAlmostEqual(float(sl.qhitprob(10, 5, 1)), 5 * 0.1 * 0.9**4, places=12)

  def test_qhitprob_rejects_bad_input(self):
    for args in ((0, 5, 1), (-10, 5, 1), (-10, 5, 0), (2.0, 5, 1),
                 (10, -1, 0), (10, 5, -1), (10, 5, 6)):
      with self.subTest(args=args):
        with self.assertRaises(ValueError):
          sl.qhitprob(*args)


if __name__ == "__main__":
  unittest.main()
