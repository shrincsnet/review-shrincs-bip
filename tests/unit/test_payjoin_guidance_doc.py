import os
import unittest

DOC = os.path.join(
    os.path.dirname(__file__), "..", "..", "bip-XXXX", "payjoin-fallback-guidance.md"
)


class PayjoinGuidanceDocTest(unittest.TestCase):
    def setUp(self):
        with open(DOC, encoding="utf-8") as f:
            self.text = f.read()

    def test_describes_the_fingerprint(self):
        self.assertIn("16 bytes longer", self.text)
        self.assertIn("height byte", self.text)

    def test_recommends_stateless_fallback(self):
        self.assertIn("SHOULD sign the fallback transaction statelessly", self.text)

    def test_mentions_receiver_skip_alternative(self):
        self.assertIn("less preferred", self.text)


if __name__ == "__main__":
    unittest.main()
