import unittest
from pathlib import Path

DOC = (
    Path(__file__).resolve().parents[2]
    / "bip-XXXX"
    / "docs"
    / "state-compressed-blocks.md"
)


class CompressedBlockGuidanceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = DOC.read_text(encoding="utf-8")

    def test_doc_exists(self):
        self.assertTrue(DOC.is_file())

    def test_length_and_index_rule(self):
        self.assertIn("starting key index", self.text)
        self.assertIn("key count", self.text)
        self.assertIn("end of the compressed stream", self.text)

    def test_integrity_rule(self):
        self.assertIn("checksum or MAC", self.text)

    def test_fail_closed_rule(self):
        self.assertIn("MUST NOT use the stateful path", self.text)
        self.assertIn("stateless path", self.text)

    def test_atomic_update_rule(self):
        self.assertIn("copy-on-write", self.text)
        self.assertIn("two alternating slots", self.text)
        self.assertIn("before the old block or slot is retired", self.text)
        self.assertIn("Overwriting a compressed block in place is NOT allowed", self.text)


if __name__ == "__main__":
    unittest.main()
