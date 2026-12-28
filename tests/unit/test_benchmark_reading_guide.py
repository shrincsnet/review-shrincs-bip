import os
import unittest

GUIDE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..",
    "..",
    "notes",
    "000011-bitcoin-upgrade",
    "appendices",
    "j-measurements-reading-guide.md",
)


class BenchmarkReadingGuideTest(unittest.TestCase):
    def setUp(self):
        with open(GUIDE, encoding="utf-8") as handle:
            self.text = handle.read()

    def test_custom_rows_described_as_minima(self):
        self.assertIn("**minimum**", self.text)
        self.assertIn("not worst-case", self.text)

    def test_path_call_counts_recorded(self):
        self.assertIn("300", self.text)
        self.assertIn("305", self.text)

    def test_faest_witness_labels_present(self):
        self.assertIn("witness preparation", self.text)
        self.assertIn("reuses a witness", self.text)


if __name__ == "__main__":
    unittest.main()
