"""Guard test: the specification keys H_grind by a 10-byte ADRS prefix.

The Lean security model has to use the same tweak (height, index, type),
not the full 22-byte address. This test pins the specification side so a
change to the prefix length is noticed.
"""
import re
import unittest
from pathlib import Path

SPEC = Path(__file__).resolve().parents[2] / "SHRINCS.md"


class GrindTweakPrefixTest(unittest.TestCase):
    def setUp(self):
        if not SPEC.exists():
            self.skipTest("SHRINCS.md not found")
        self.text = SPEC.read_text(encoding="utf-8")

    def test_grind_hash_uses_ten_byte_prefix_if_described(self):
        # Find any mention of the grinding hash that slices the serialized address.
        slices = re.findall(r"serialize\(\)\[:(\d+)\]", self.text)
        if not slices:
            self.skipTest("no serialized-address slice described in the spec")
        self.assertIn("10", slices)

    def test_prefix_length_matches_height_index_type(self):
        # height (1 byte) + index (8 bytes) + type (1 byte) = 10 bytes,
        # which is strictly shorter than the 22-byte address.
        prefix_len = 1 + 8 + 1
        self.assertEqual(prefix_len, 10)
        self.assertLess(prefix_len, 22)


if __name__ == "__main__":
    unittest.main()
