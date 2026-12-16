from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.check_vectors import differences


class VectorCheckTest(unittest.TestCase):
  def setUp(self):
    tmp = TemporaryDirectory()
    self.addCleanup(tmp.cleanup)
    self.expected = Path(tmp.name) / 'expected'
    self.generated = Path(tmp.name) / 'generated'
    self.expected.mkdir()
    self.generated.mkdir()
    self.csv = self.generated / 'example.csv'
    self.csv.write_bytes(b'example\r\n')
    self.fp = self.expected / 'example.csv.fp'
    self.fp.write_bytes((sha256(self.csv.read_bytes()).hexdigest() + '\n').encode())

  def test_fingerprint_text_accepts_checkout_line_endings(self):
    self.fp.write_bytes(self.fp.read_bytes().replace(b'\n', b'\r\n'))
    self.assertEqual(differences(self.expected, self.generated), [])

  def test_changed_bytes_do_not_replace_the_expected_fingerprint(self):
    self.assertEqual(differences(self.expected, self.generated), [])
    original = self.fp.read_bytes()
    self.csv.write_bytes(b'example\n')
    self.assertIn('does not match', differences(self.expected, self.generated)[0])
    self.assertEqual(self.fp.read_bytes(), original)

  def test_only_known_local_csvs_are_compared(self):
    (self.expected / 'unrelated.csv').write_bytes(b'other data')
    local = self.expected / self.csv.name
    local.write_bytes(self.csv.read_bytes())
    self.assertEqual(differences(self.expected, self.generated), [])
    local.write_bytes(b'stale')
    self.assertIn('Local', differences(self.expected, self.generated)[0])
    self.assertEqual(local.read_bytes(), b'stale')

  def test_each_vector_needs_both_a_csv_and_a_fingerprint(self):
    (self.generated / 'new.csv').write_bytes(b'new')
    (self.expected / 'old.csv.fp').write_bytes(b'old')
    missing, extra = differences(self.expected, self.generated)
    self.assertIn('Missing fingerprint', missing)
    self.assertIn('did not produce old.csv', extra)
