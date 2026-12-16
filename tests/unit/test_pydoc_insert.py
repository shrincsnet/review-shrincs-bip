from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from impl import meta


class TemplateTest(unittest.TestCase):
  def setUp(self):
    tmp = tempfile.TemporaryDirectory()
    self.addCleanup(tmp.cleanup)
    self.root = Path(tmp.name)
    self.spec = self.root / 'SHRINCS.md'
    repo = Path(__file__).resolve().parents[2]
    for directory in ('impl', 'tools'):
      shutil.copytree(repo / directory, self.root / directory, ignore=shutil.ignore_patterns('__pycache__'))

  def generate(self, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
      [sys.executable, '-m', 'tools.pydoc_insert', *args],
      cwd=self.root, capture_output=True, text=True,
    )

  def test_padded_placeholders_and_block_markers(self):
    source = (
      '<!-- CONST START FXMSS_HEIGHT --> stale value <!-- CONST END FXMSS_HEIGHT -->'
      '<!-- CONST START BXMSS_MAX_DEPTH -->0<!-- CONST END BXMSS_MAX_DEPTH -->\r\n'
      '<!-- DOC START sha256 --> \r\nold doc\r\n<!-- DOC END sha256 -->\t\r\n'
      '<!-- ADDRESS TYPES START --> \r\nold types\r\n<!-- ADDRESS TYPES END -->  \r\n'
    ).encode()
    self.spec.write_bytes(source)
    self.generate('--dry-run').check_returncode()
    self.assertEqual(self.spec.read_bytes(), source)
    preview = (self.root / 'SHRINCS.new.md').read_text()
    self.assertIn(f'-->{meta.FXMSS_HEIGHT}<!-- CONST END FXMSS_HEIGHT', preview)
    self.assertIn(f'-->{meta.BXMSS_MAX_DEPTH}<!-- CONST END BXMSS_MAX_DEPTH', preview)
    self.assertIn('def sha256(', preview)
    self.assertIn('class Address:', preview)
    self.generate().check_returncode()
    self.assertEqual(self.spec.read_text(), preview)

  def test_invalid_markers_leave_the_specification_untouched(self):
    for source in (
        '<!-- CONST START FXMSS_HEIGHT --> missing end',
        '<!-- CONST START FXMSS_HEIGHT --> x <!-- CONST END BXMSS_MAX_DEPTH -->',
        '<!-- CONST START FXMSS_HEIGHT --><!-- CONST START FXMSS_HEIGHT --><!-- CONST END FXMSS_HEIGHT -->',
        '  <!-- DOC START sha256 -->\nold doc\n  <!-- DOC END sha256 -->',
        '<!-- DOC START sha256 -->\n<!-- DOC END F -->\n<!-- DOC END sha256 -->',
        '<!-- ADDRESS TYPES START -->\nold types',
    ):
      for args in (['--dry-run'], []):
        with self.subTest(source=source, args=args):
          self.spec.write_text(source)
          result = self.generate(*args)
          self.assertNotEqual(result.returncode, 0)
          self.assertIn('RuntimeError', result.stderr)
          self.assertEqual(self.spec.read_text(), source)
