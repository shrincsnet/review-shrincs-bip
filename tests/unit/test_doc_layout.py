from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class DocLayoutTest(unittest.TestCase):
  def setUp(self):
    tmp = tempfile.TemporaryDirectory()
    self.addCleanup(tmp.cleanup)
    self.root = Path(tmp.name)
    self.spec = self.root / 'SHRINCS.md'
    (self.root / 'tools').mkdir()
    (self.root / 'impl').mkdir()
    # No constants in these examples. Parse the source without importing it.
    (self.root / 'impl' / '__init__.py').touch()
    (self.root / 'impl' / 'meta.py').touch()
    tool = Path(__file__).resolve().parents[2] / 'tools' / 'pydoc_insert.py'
    shutil.copyfile(tool, self.root / 'tools' / tool.name)

  def generate(self, name: str, source: str, *args: str) -> subprocess.CompletedProcess[str]:
    (self.root / 'impl' / 'shrincs.py').write_text(source, encoding='utf-8')
    self.source = f'<!-- DOC START {name} -->\nold\n<!-- DOC END {name} -->\n'
    self.spec.write_text(self.source, encoding='utf-8')
    return subprocess.run(
      [sys.executable, '-S', '-m', 'tools.pydoc_insert', *args],
      cwd=self.root, capture_output=True, text=True,
    )

  def test_rejects_layouts_that_lose_code(self):
    for name, source, line in (
        ('label', 'def label(): "description"; return 42', 1),
        ('label', 'def label():\n  """two\n  lines"""; part = 42\n  return part', 3),
        ('sha256', 'def sha256(data): return data', 1),
        ('label', 'def label(\n  item,\n): "description"; return item', 3),
        ('sha256', 'def sha256(\n  data,\n): return data', 3),
    ):
      for args in (['--dry-run'], []):
        with self.subTest(source=source, args=args):
          result = self.generate(name, source, *args)
          self.assertNotEqual(result.returncode, 0)
          self.assertIn(f'{name} line {line}', result.stderr)
          self.assertEqual(self.spec.read_bytes(), self.source.encode('utf-8'))

  def test_preserves_representable_layouts(self):
    for name, source, expected in (
        ('label', 'def label(): return 42', 'def label(): return 42'),
        ('label', 'def label():\n  "description"\n  return 42', 'def label():\n  return 42'),
        ('sha256', 'def sha256(data):\n  return data', 'def sha256(data)'),
    ):
      with self.subTest(source=source):
        self.generate(name, source).check_returncode()
        self.assertIn(f'```py\n{expected}\n```', self.spec.read_text(encoding='utf-8'))
