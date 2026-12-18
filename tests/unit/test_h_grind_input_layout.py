import hashlib
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest import mock

_IMPL_PATH = Path(__file__).resolve().parents[2] / "impl" / "shrincs.py"
_MODULE_NAME = "shrincs_h_grind_layout_under_test"


def _load_impl():
    spec = importlib.util.spec_from_file_location(_MODULE_NAME, _IMPL_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules[_MODULE_NAME] = module
    spec.loader.exec_module(module)
    return module


class HGrindInputLayoutTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shrincs = _load_impl()

    @classmethod
    def tearDownClass(cls):
        sys.modules.pop(_MODULE_NAME, None)

    def _expected_input(self, pk_seed, adrs, digest, counter):
        return (
            pk_seed
            + bytes(48)
            + adrs.serialize()[:10]
            + digest
            + bytes(8)
            + counter.to_bytes(2, "big")
        )

    def test_input_is_116_bytes_with_eight_zero_bytes_before_counter(self):
        s = self.shrincs
        pk_seed = bytes(range(16))
        digest = bytes(range(100, 132))
        adrs = s.WotsCGrind(3, 5)
        counter = 0x0102

        captured = []
        real_sha256 = s.sha256

        def spy(message):
            captured.append(bytes(message))
            return real_sha256(message)

        with mock.patch.object(s, "sha256", side_effect=spy):
            out = s.H_grind(pk_seed, adrs, digest, counter)

        self.assertEqual(len(captured), 1)
        data = captured[0]
        # 16 + 48 + 10 + 32 + 8 + 2 bytes = 116 bytes = 928 bits.
        self.assertEqual(len(data), 116)
        self.assertEqual(len(data) * 8, 928)
        self.assertEqual(data, self._expected_input(pk_seed, adrs, digest, counter))
        self.assertEqual(data[106:114], bytes(8))
        self.assertEqual(data[114:], b"\x01\x02")
        self.assertEqual(out, hashlib.sha256(data).digest()[:16])


if __name__ == "__main__":
    unittest.main()
