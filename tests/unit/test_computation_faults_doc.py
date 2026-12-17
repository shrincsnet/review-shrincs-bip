import unittest
from pathlib import Path

SPEC = Path(__file__).resolve().parents[2] / "SHRINCS.md"


class ComputationFaultsGuidanceTest(unittest.TestCase):
  def setUp(self):
    self.text = SPEC.read_text(encoding="utf-8")

  def test_mentions_fors_pubkey_in_fault_guidance(self):
    self.assertIn("`fors_pubkey`, which is not feasible", self.text)

  def test_recommends_verification_before_release(self):
    self.assertIn("run full verification of every produced signature", self.text)
    self.assertIn("before releasing it", self.text)

  def test_notes_duplicate_code_path_limitation(self):
    self.assertIn("does not detect deterministic faults", self.text)

  def test_notes_skipped_sum_comparison_is_caught(self):
    self.assertIn("skipped WOTS+C constant-sum comparison", self.text)


if __name__ == "__main__":
  unittest.main()
