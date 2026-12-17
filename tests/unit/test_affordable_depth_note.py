import unittest
from pathlib import Path


class AffordableDepthNoteTest(unittest.TestCase):
    def test_affordable_depth_invariant_is_documented(self):
        root = Path(__file__).resolve().parents[2]
        text = (root / "SHRINCS.md").read_text(encoding="utf-8")
        self.assertIn("affordable-depth bound", text)
        self.assertIn("imported, restored or deserialized", text)


if __name__ == "__main__":
    unittest.main()
