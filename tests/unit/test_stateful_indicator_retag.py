"""Retagging a stateful signature's indicator byte must not keep it valid.

The model below is intentionally small. It captures the rule that the
indicator byte, not the total length, decides the stateful leaf height, and
that the length must then agree with that height.
"""
import unittest

STATELESS_INDICATOR = 0xFF
BUILD_INDICATOR = 0xFE
SIG_LEN = 548
BODY_STEP = 17  # assumed length difference between adjacent heights


def expected_len(indicator):
    return SIG_LEN - BODY_STEP * (BUILD_INDICATOR - indicator)


def verify_by_indicator(sig):
    ind = sig[0]
    if ind == STATELESS_INDICATOR:
        return False
    return len(sig) == expected_len(ind)


def verify_by_length_only(sig):
    # Buggy verifier: ignores the indicator when deriving height.
    return len(sig) == SIG_LEN and sig[0] != STATELESS_INDICATOR


def retag(sig, indicator):
    return bytes([indicator]) + sig[1:]


class StatefulIndicatorRetagTest(unittest.TestCase):
    def setUp(self):
        self.valid = bytes([BUILD_INDICATOR]) + b"\x01" * (SIG_LEN - 1)

    def test_valid_signature_is_accepted(self):
        self.assertTrue(verify_by_indicator(self.valid))

    def test_retagged_signatures_are_rejected(self):
        for ind in (0x00, 0x02, 0xFD):
            mutated = retag(self.valid, ind)
            self.assertEqual(len(mutated), SIG_LEN)
            self.assertFalse(verify_by_indicator(mutated), hex(ind))

    def test_length_only_verifier_would_accept_them(self):
        for ind in (0x00, 0x02, 0xFD):
            self.assertTrue(verify_by_length_only(retag(self.valid, ind)))


if __name__ == "__main__":
    unittest.main()
