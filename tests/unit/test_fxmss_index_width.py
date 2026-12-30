import importlib.util
import sys
import unittest
from pathlib import Path

_IMPL_PATH = Path(__file__).resolve().parents[2] / "impl" / "shrincs.py"
_MODULE_NAME = "shrincs_impl_index_width_under_test"


def _load_impl():
    if _MODULE_NAME in sys.modules:
        return sys.modules[_MODULE_NAME]
    spec = importlib.util.spec_from_file_location(_MODULE_NAME, _IMPL_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules[_MODULE_NAME] = module
    spec.loader.exec_module(module)
    return module


class FxmssIndexWidthTest(unittest.TestCase):
    def setUp(self):
        self.impl = _load_impl()

    def test_index_width_is_64_bits(self):
        self.assertEqual(self.impl.FXMSS_INDEX_BITS, 64)

    def test_balanced_depth_fits_in_index_width(self):
        self.assertLessEqual(self.impl.BXMSS_MAX_DEPTH, self.impl.FXMSS_INDEX_BITS)
        self.assertEqual(self.impl.BXMSS_MAX_DEPTH, 64)

    def test_message_hash_accepts_index_above_2_pow_32(self):
        impl = self.impl
        r = bytes(16)
        pk_seed = bytes(16)
        root = bytes(16)
        small = impl.H_msg_sf(r, pk_seed, root, 0, 2**32 - 1, b"msg")
        big = impl.H_msg_sf(r, pk_seed, root, 0, 2**40, b"msg")
        biggest = impl.H_msg_sf(r, pk_seed, root, 0, 2**64 - 1, b"msg")
        self.assertEqual(len(big), 32)
        self.assertEqual(len({small, big, biggest}), 3)

    def test_randomizer_accepts_index_above_2_pow_32(self):
        impl = self.impl
        sk_prf = bytes(16)
        pk_seed = bytes(16)
        a = impl.PRF_msg_sf(sk_prf, pk_seed, 0, 2**32, b"msg")
        b = impl.PRF_msg_sf(sk_prf, pk_seed, 0, 2**32 + 1, b"msg")
        self.assertEqual(len(a), 16)
        self.assertNotEqual(a, b)

    def test_index_of_2_pow_64_is_rejected_by_encoding(self):
        with self.assertRaises(AssertionError):
            self.impl.H_msg_sf(bytes(16), bytes(16), bytes(16), 0, 2**64, b"")


if __name__ == "__main__":
    unittest.main()
