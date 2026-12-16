"""Reference checks for the structure, counter and context guards that the
security analysis document must carry to match the normative specification."""

import unittest

MAX_ANCHORS = 2 ** 64
MAX_BALANCED_DEPTH = 64
MAX_CTX_LEN = 255
EXHAUSTED = None  # stands in for the persisted exhausted marker


def structure_ok(anchor_count):
    return anchor_count <= MAX_ANCHORS


def balanced_leaf_index(index, depth):
    """Balanced-tree branch of leaf selection: depth must be <= 64."""
    if depth > MAX_BALANCED_DEPTH:
        return None
    return index


def next_persisted_state(ctr, anchor_count):
    """State to persist after signing with counter value ctr."""
    if ctr == anchor_count - 1:
        return EXHAUSTED
    return ctr + 1


def ctx_ok(ctx):
    return len(ctx) <= MAX_CTX_LEN


class AnalysisGuardTests(unittest.TestCase):
    def test_unbounded_structure_exceeds_counter_range(self):
        # Right-half anchors at depths 64..254 plus 2^64 leaves at depth 255.
        count = 191 * 2 ** 63 + 2 ** 64
        self.assertEqual(count, 193 * 2 ** 63)
        self.assertGreater(count, MAX_ANCHORS)
        self.assertFalse(structure_ok(count))
        self.assertTrue(structure_ok(MAX_ANCHORS))

    def test_balanced_depth_limit(self):
        self.assertEqual(balanced_leaf_index(5, 64), 5)
        self.assertIsNone(balanced_leaf_index(2 ** 64, 65))

    def test_final_anchor_persists_exhausted_marker(self):
        last = MAX_ANCHORS - 1
        self.assertIs(next_persisted_state(last, MAX_ANCHORS), EXHAUSTED)
        self.assertEqual(next_persisted_state(last - 1, MAX_ANCHORS), last)
        self.assertEqual(next_persisted_state(0, 3), 1)
        self.assertIs(next_persisted_state(2, 3), EXHAUSTED)

    def test_context_length_limit(self):
        self.assertTrue(ctx_ok(b"a" * 255))
        self.assertFalse(ctx_ok(b"a" * 256))


if __name__ == "__main__":
    unittest.main()
