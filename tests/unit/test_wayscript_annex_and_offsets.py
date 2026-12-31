import hashlib
import unittest

P2MR_FLAG = b'\x01'
NON_P2MR_FLAG = b'\x00'

SECP_SIG_SIZE = 64
HASH_TYPE_SIZE = 1


def shrincs_size(depth):
    """SHRINCS component size for a given leaf depth (596 at depth 4, 660 at depth 8)."""
    return 532 + 16 * depth


def sha_annexes(inputs):
    """Hash the per-input annex data in input order.

    Each input is (is_p2mr, annex). A non-P2MR input contributes 00. A P2MR
    input contributes 01 followed by its annex bytes (if any).
    """
    data = b''
    for is_p2mr, annex in inputs:
        if is_p2mr:
            data += P2MR_FLAG + (annex or b'')
        else:
            data += NON_P2MR_FLAG
    return hashlib.sha256(data).digest()


def sha_annexes_zeros_last(inputs):
    """Buggy variant: P2MR data first, then zero bytes for all other inputs."""
    data = b''
    zeros = b''
    for is_p2mr, annex in inputs:
        if is_p2mr:
            data += P2MR_FLAG + (annex or b'')
        else:
            zeros += NON_P2MR_FLAG
    return hashlib.sha256(data + zeros).digest()


def split_signature(sig_type, depth, sig):
    """Split a signature into (secp256k1, shrincs, hash_type) by type and depth."""
    secp = SECP_SIG_SIZE if sig_type == 0x41 else 0
    shrincs = shrincs_size(depth)
    assert len(sig) == secp + shrincs + HASH_TYPE_SIZE
    return sig[:secp], sig[secp:secp + shrincs], sig[secp + shrincs:]


def split_by_size_only(sig):
    """Buggy variant: always assumes no secp256k1 component."""
    return b'', sig[:-1], sig[-1:]


class AnnexOrderingVectors(unittest.TestCase):
    def test_p2tr_first_then_p2mr_with_annex(self):
        inputs = [(False, None), (True, b'\x50')]
        expected = hashlib.sha256(bytes.fromhex('000150')).digest()
        self.assertEqual(sha_annexes(inputs), expected)

    def test_p2mr_first_then_p2tr_with_annex(self):
        inputs = [(True, b'\x50'), (False, None)]
        expected = hashlib.sha256(bytes.fromhex('015000')).digest()
        self.assertEqual(sha_annexes(inputs), expected)

    def test_orders_differ(self):
        a = sha_annexes([(False, None), (True, b'\x50')])
        b = sha_annexes([(True, b'\x50'), (False, None)])
        self.assertNotEqual(a, b)

    def test_appending_zeros_last_is_caught(self):
        inputs = [(False, None), (True, b'\x50')]
        self.assertNotEqual(sha_annexes(inputs), sha_annexes_zeros_last(inputs))
        # With P2MR first, both approaches agree, so only the mixed order catches the bug.
        inputs = [(True, b'\x50'), (False, None)]
        self.assertEqual(sha_annexes(inputs), sha_annexes_zeros_last(inputs))


class SameLengthSignatureSplits(unittest.TestCase):
    def test_sizes(self):
        self.assertEqual(shrincs_size(8), 660)
        self.assertEqual(shrincs_size(4), 596)

    def test_type_0x40_depth_8(self):
        sig = bytes([0xAA]) * 660 + b'\x01'
        self.assertEqual(len(sig), 661)
        secp, shrincs, hash_type = split_signature(0x40, 8, sig)
        self.assertEqual((len(secp), len(shrincs), len(hash_type)), (0, 660, 1))

    def test_type_0x41_depth_4(self):
        sig = bytes([0xBB]) * 64 + bytes([0xCC]) * 596 + b'\x01'
        self.assertEqual(len(sig), 661)
        secp, shrincs, hash_type = split_signature(0x41, 4, sig)
        self.assertEqual((len(secp), len(shrincs), len(hash_type)), (64, 596, 1))
        self.assertEqual(secp, bytes([0xBB]) * 64)
        self.assertEqual(shrincs, bytes([0xCC]) * 596)

    def test_size_only_parser_is_caught(self):
        sig = bytes([0xBB]) * 64 + bytes([0xCC]) * 596 + b'\x01'
        good = split_signature(0x41, 4, sig)
        bad = split_by_size_only(sig)
        self.assertNotEqual(good, bad)


if __name__ == '__main__':
    unittest.main()
