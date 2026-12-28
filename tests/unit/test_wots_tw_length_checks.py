import importlib.util
import os
import sys
import unittest

_IMPL_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "impl", "shrincs.py"
)
_MODULE_NAME = "shrincs_wots_tw_length_checks_under_test"


def _load():
    if _MODULE_NAME in sys.modules:
        return sys.modules[_MODULE_NAME]
    spec = importlib.util.spec_from_file_location(_MODULE_NAME, _IMPL_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules[_MODULE_NAME] = module
    spec.loader.exec_module(module)
    return module


shrincs = _load()

SK_SEED = bytes(range(16))
PK_SEED = bytes(range(16, 32))
MESSAGE = bytes(range(32, 48))


class WotsTwLengthChecks(unittest.TestCase):
    def sign(self, message):
        return shrincs.wots_tw_sign(message, SK_SEED, PK_SEED, 0, 0, 0)

    def recover(self, signature, message):
        return shrincs.wots_tw_pubkey_from_sig(signature, message, PK_SEED, 0, 0, 0)

    def test_valid_roundtrip(self):
        signature = self.sign(MESSAGE)
        self.assertEqual(len(signature), shrincs.WOTS_TW_CHAINS_SIZE)
        expected = shrincs.wots_tw_pubkey_gen(SK_SEED, PK_SEED, 0, 0, 0)
        self.assertEqual(self.recover(signature, MESSAGE), expected)

    def test_message_to_indexes_rejects_bad_lengths(self):
        for bad in (b"", b"\x00", MESSAGE[:15], MESSAGE + b"\x00", MESSAGE + b"\x00\x00"):
            with self.assertRaises(AssertionError):
                shrincs.wots_tw_message_to_indexes(bad)

    def test_sign_rejects_bad_message_lengths(self):
        for bad in (b"", b"\x00", MESSAGE[:15], MESSAGE + b"\x00\x00"):
            with self.assertRaises(AssertionError):
                self.sign(bad)

    def test_pubkey_from_sig_rejects_bad_message_lengths(self):
        signature = self.sign(MESSAGE)
        for bad in (b"", b"\x00", MESSAGE[:15], MESSAGE + b"\x00\x00"):
            with self.assertRaises(AssertionError):
                self.recover(signature, bad)

    def test_pubkey_from_sig_rejects_bad_signature_lengths(self):
        signature = self.sign(MESSAGE)
        for bad in (b"", signature[:-1], signature[:16], signature + b"\x00", signature + bytes(4)):
            with self.assertRaises(AssertionError):
                self.recover(bad, MESSAGE)


if __name__ == "__main__":
    unittest.main()
