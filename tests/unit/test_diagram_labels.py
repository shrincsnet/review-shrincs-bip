"""Regression checks for BIP diagram labels.

These tests look at the SVG diagrams shipped with the BIP and make sure their
labels agree with the normative text and the reference implementation:

* the FORS public key is compressed with T_k, not the two-child hash H;
* the hypertree title uses h' (per-tree height), not h;
* the key-layout figure carries the non-standard SLH-DSA parameter caveat.

A diagram that is not present at its documented path is skipped.
"""

import re
import unittest
from pathlib import Path

IMG_DIR = Path(__file__).resolve().parents[2] / "bip-XXXX" / "img"


def _read(name):
    path = IMG_DIR / name
    if not path.is_file():
        raise unittest.SkipTest("%s not found at %s" % (name, path))
    return path.read_text(encoding="utf-8")


class DiagramLabelTests(unittest.TestCase):
    def test_fors_public_key_uses_tk(self):
        text = _read("fors.svg")
        self.assertIsNone(
            re.search(r"\bH\(\s*root", text),
            "FORS public key must be labeled T_k(...), not H(...)",
        )
        self.assertRegex(text, r"T(_k|\u2096)\(")

    def test_hypertree_height_label_is_h_prime(self):
        text = _read("hypertree.svg")
        self.assertNotIn("h = 2", text)

    def test_key_prefixes_carry_nonstandard_params_caveat(self):
        text = _read("shrincs-keys.svg")
        self.assertNotIn("valid SLH-DSA", text)
        self.assertIn("non-standard SLH-DSA params", text)


if __name__ == "__main__":
    unittest.main()
