"""Compare fresh vector bytes with the checked-out fingerprints and optional local CSVs."""

from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.gen_test_vectors import generate_test_vectors


def differences(expected: Path, generated: Path) -> list[str]:
  errors = []
  names = {p.name for p in generated.glob('*.csv')}
  names.update(p.stem for p in expected.glob('*.csv.fp'))
  if not names:
    return ['No test vectors found']
  for name in sorted(names):
    fresh = generated / name
    if not fresh.is_file():
      errors.append(f'Generator did not produce {name}')
      continue
    content = fresh.read_bytes()
    fingerprint = expected / (name + '.fp')
    if not fingerprint.is_file():
      errors.append(f'Missing fingerprint {fingerprint}')
    elif fingerprint.read_text(encoding='ascii') != sha256(content).hexdigest() + '\n':
      errors.append(f'Generated {name} does not match {fingerprint}')
    local = expected / name
    if local.exists() and local.read_bytes() != content:
      errors.append(f'Local {local} differs from freshly generated data')
  return errors


if __name__ == '__main__':
  with TemporaryDirectory() as directory:
    generate_test_vectors(directory)
    errors = differences(Path('vectors'), Path(directory))
    if errors:
      raise SystemExit('\n'.join(errors))
