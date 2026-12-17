import importlib.util
import os
import sys
import unittest

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_PATH = os.path.join(_ROOT, "impl", "shrincs.py")

_spec = importlib.util.spec_from_file_location("shrincs_wots_chain_address_under_test", _PATH)
shrincs = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = shrincs
_spec.loader.exec_module(shrincs)


def _words(adrs_bytes):
    # Layout: height(1) index(8) type(1) word1(4) word2(4) word3(4)
    return (
        int.from_bytes(adrs_bytes[10:14], "big"),
        int.from_bytes(adrs_bytes[14:18], "big"),
        int.from_bytes(adrs_bytes[18:22], "big"),
    )


class WotsChainAddressTest(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self._orig_F = shrincs.F

        def recording_F(pk_seed, adrs, node):
            self.calls.append(adrs.serialize())
            return node

        shrincs.F = recording_F

    def tearDown(self):
        shrincs.F = self._orig_F

    def test_wots_tw_chain_iter_sets_chain_and_hash_address(self):
        node = bytes(16)
        pk_seed = bytes(16)
        serialized = {}
        for chain in (0, 1, 7):
            self.calls.clear()
            shrincs.wots_tw_chain_iter(node, 0, 5, pk_seed, 2, 3, 4, chain)
            self.assertEqual(len(self.calls), 5)
            for step, adrs in enumerate(self.calls):
                self.assertEqual(adrs[9], shrincs.SL_WOTS_TW_HASH)
                keypair, chain_word, hash_word = _words(adrs)
                self.assertEqual(keypair, 4)
                self.assertEqual(chain_word, chain)
                self.assertEqual(hash_word, step)
            serialized[chain] = list(self.calls)
        # Same step on different chains must give different addresses.
        self.assertNotEqual(serialized[0][0], serialized[1][0])
        self.assertNotEqual(serialized[1][0], serialized[7][0])

    def test_wots_c_chain_iter_sets_chain_and_hash_address(self):
        node = bytes(16)
        pk_seed = bytes(16)
        serialized = {}
        for chain in (0, 3, 9):
            self.calls.clear()
            shrincs.wots_c_chain_iter(node, 0, 5, pk_seed, 1, 2, chain)
            self.assertEqual(len(self.calls), 5)
            for step, adrs in enumerate(self.calls):
                self.assertEqual(adrs[9], shrincs.SF_WOTS_C_HASH)
                keypair, chain_word, hash_word = _words(adrs)
                self.assertEqual(keypair, 0)
                self.assertEqual(chain_word, chain)
                self.assertEqual(hash_word, step)
            serialized[chain] = list(self.calls)
        self.assertNotEqual(serialized[0][0], serialized[3][0])
        self.assertNotEqual(serialized[3][0], serialized[9][0])

    def test_wots_tw_pubkey_gen_uses_every_chain_index(self):
        shrincs.wots_tw_pubkey_gen(bytes(16), bytes(16), 0, 0, 0)
        seen = {}
        for adrs in self.calls:
            _, chain_word, hash_word = _words(adrs)
            seen.setdefault(chain_word, []).append(hash_word)
        self.assertEqual(set(seen), set(range(shrincs.WOTS_TW_CHAIN_COUNT)))
        full = list(range(2 ** shrincs.WOTS_TW_CHAIN_BITS - 1))
        for chain, hashes in seen.items():
            self.assertEqual(hashes, full)


if __name__ == "__main__":
    unittest.main()
