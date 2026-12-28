# Reproduction — Fix precision, recursion and zero-power failures in stateless_params.py

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/meta/stateless_params.py`

## Cited source locations

- `impl/meta/stateless_params.py:80-111` (`compute_sigma`) — FND-151099
- `impl/meta/stateless_params.py:272-275` (`forgeryprob`) — FND-151631
- `impl/meta/stateless_params.py:97-110` (`compute_sigma`) — FND-151780
- `impl/meta/stateless_params.py:123-131` (`StatelessParameterSet.__post_init__ and StatelessParameterSet.sigma`) — FND-151780
- `impl/meta/stateless_params.py:268-291` (`qhitprob, forgeryprob, and compute_sigma_bhk19`) — FND-151780

## Suggested fix for FND-151099

Scale the decimal precision dynamically with `k` and the target security level (or bound the truncation error explicitly), and raise an error instead of clamping large negative cancellation noise to zero.

## Suggested fix for FND-151631

Validate `k >= 0` (raising `ValueError` for negative `k`), compute the single-tree probability `p = Decimal(1) - (Decimal(1) - Decimal(1) / Decimal(2**a))**r` once, and return `p ** k` without recursion.

## Suggested fix for FND-151780

Handle zero bases or zero exponents explicitly before calling `Decimal.__pow__` across all four functions: guard `j == 0` in `compute_sigma` (setting `t = one`), handle `leaves == 1` directly in `qhitprob` (returning `Decimal(1)` when `r == qs` and `Decimal(0)` otherwise), and return `Decimal(0)` when `r == 0` in `forgeryprob`.
