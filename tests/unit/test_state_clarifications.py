import unittest
from pathlib import Path

DOC = (
    Path(__file__).resolve().parents[2]
    / "bip-XXXX"
    / "docs"
    / "state-clarifications.md"
)


class StateClarificationsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = DOC.read_text(encoding="utf-8")

    def test_independent_media_defined(self):
        self.assertIn("no single compromise, account, operator or rollback", self.text)

    def test_surviving_medium_requirements(self):
        self.assertIn("most recent authentic counter", self.text)
        self.assertIn("Read secrecy is not required", self.text)

    def test_authenticated_encryption_rules(self):
        self.assertIn("AEAD", self.text)
        self.assertIn("Encrypt-then-MAC", self.text)
        self.assertIn("verified before any decryption or parsing", self.text)
        self.assertIn("indistinguishable failure", self.text)
        self.assertIn("MAC-then-Encrypt does not meet this goal", self.text)

    def test_rollback_evidence(self):
        self.assertIn("durable, rollback-resistant commit", self.text)
        self.assertIn("second time does not qualify", self.text)

    def test_packing_guidance(self):
        self.assertIn("reveals all of the counters", self.text)
        self.assertIn("by account", self.text)
        self.assertIn("partly filled", self.text)


if __name__ == "__main__":
    unittest.main()
