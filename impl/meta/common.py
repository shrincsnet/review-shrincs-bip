from math import comb


def _require_int(name: str, value) -> None:
  """Raise TypeError unless `value` is an exact int (bools and floats are rejected)."""
  if type(value) is not int:
    raise TypeError(f"{name} must be an int, got {type(value).__name__}")

# Shared helpers used by both the stateless and stateful parameter models.

def num_messages_sum(w: int, l1: int, p: int) -> int:
  """
  Find the coefficient of x^p in the expanded polynomial (1 + x + x^2 + ... + x^(w-1))^l1.
  This is the number of possible WOTS messages whose indexes sum to `p`.
    https://mathworld.wolfram.com/Dice.html
    https://mathworld.wolfram.com/images/equations/Dice/NumberedEquation7.svg

  The distribution is symmetric around l1*(w-1)/2, so sums over the
  upper half of the range are mirrored down to the cheaper lower-half terms.
  """
  _require_int("w", w)
  _require_int("l1", l1)
  _require_int("p", p)
  maxsum = l1 * (w - 1)
  if 2 * p > maxsum:
    p = maxsum - p
  return sum(((-1)**k * comb(l1, k) * comb(p + l1 - w*k - 1, l1 - 1) for k in range(p//w + 1)))


def sha256_compressions(size: int) -> int:
  """Compute the number of SHA256 compressions needed to hash a given size preimage."""
  _require_int("size", size)
  if size < 0:
    raise ValueError("size must be non-negative")
  return size // 64 + (1 if (size % 64) < 56 else 2)
