import struct
import unittest


def serialize_locktime(locktime: int) -> bytes:
    """nLockTime is a 4-byte little-endian field in the signed message."""
    return struct.pack("<I", locktime)


class LockTimeBoundaryTest(unittest.TestCase):
    BELOW_THRESHOLD = 499999999
    AT_THRESHOLD = 500000000

    def test_fields_are_four_bytes(self):
        self.assertEqual(len(serialize_locktime(self.BELOW_THRESHOLD)), 4)
        self.assertEqual(len(serialize_locktime(self.AT_THRESHOLD)), 4)

    def test_boundary_values_serialize_differently(self):
        below = serialize_locktime(self.BELOW_THRESHOLD)
        at = serialize_locktime(self.AT_THRESHOLD)
        self.assertEqual(below, bytes.fromhex("ff64cd1d"))
        self.assertEqual(at, bytes.fromhex("0065cd1d"))
        self.assertNotEqual(below, at)

    def test_hardcoded_zero_field_matches_neither(self):
        zero = b"\x00" * 4
        self.assertNotEqual(serialize_locktime(self.BELOW_THRESHOLD), zero)
        self.assertNotEqual(serialize_locktime(self.AT_THRESHOLD), zero)


if __name__ == "__main__":
    unittest.main()
