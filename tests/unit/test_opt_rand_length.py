import importlib.util
import os
import unittest

_HERE = os.path.dirname(os.path.abspath(__file__))
_PATH = os.path.join(_HERE, "..", "..", "impl", "shrincs.py")
_spec = importlib.util.spec_from_file_location("shrincs_under_test", _PATH)
shrincs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(shrincs)


class OptRandLengthTest(unittest.TestCase):
  def test_sixteen_bytes_accepted(self):
    out = shrincs.PRF_msg_sl(bytes(16), bytes(16), b"msg")
    self.assertEqual(len(out), 16)

  def test_wrong_lengths_rejected(self):
    for n in (0, 15, 17):
      with self.subTest(length=n):
        with self.assertRaises(ValueError):
          shrincs.PRF_msg_sl(bytes(16), bytes(n), b"msg")


if __name__ == "__main__":
  unittest.main()
