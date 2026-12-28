# Recorded evidence — Fix precision, recursion and zero-power failures in stateless_params.py

Question: Should compute_sigma, forgeryprob, qhitprob and compute_sigma_bhk19 be fixed to avoid silent zero results, unbounded recursion and Decimal(0)**0 errors?

## FND-151099 — compute_sigma fixed 232-digit precision clamps negative cancellation noise to Decimal(0)

- Severity: **low** · Reviews: 2
- Full record: [FND-151099](https://shrincs.review/findings/FND-151099/)

In impl/meta/stateless_params.py (L80, L98-110), compute_sigma evaluates an alternating binomial sum at fixed Decimal prec=232 and clamps negative cancellation residue via max(sigma, Decimal(0)), returning 0 for insecure sets like (h=40, a=2, k=780, qs=2^42) whose true sigma is 9.32e-9.

### What is happening

The working precision never scales with `k`, even though the binomial coefficients in the alternating sum grow like two to the power `k`. Once those intermediate terms exceed the 232-digit precision budget, catastrophic cancellation produces large arbitrary-sign rounding noise rather than small underflow. Whenever that noise is negative, the zero clamp silently returns exact zero, even for severely insecure parameters whose true forgery probability is around one in a hundred million. Even at moderate `k = 50`, valid ultra-small probabilities clamp to exact zero, breaking logarithmic bit-security calculations.

### Why it matters

The selected 128-bit parameters (`k = 10`) have ample headroom and remain accurate. However, automated parameter sweeps reusing this function can silently accept broken parameter sets as having zero forgery risk or crash when taking the logarithm of zero.

## FND-151631 — forgeryprob in stateless_params.py recurses infinitely on k <= 0 and overflows stack on large k

- Severity: **low** · Reviews: 4
- Full record: [FND-151631](https://shrincs.review/findings/FND-151631/)

In impl/meta/stateless_params.py (L273-275), forgeryprob(a, r, k) checks only k == 1 as its base case and recurses linearly via forgeryprob(a, r, 1) * forgeryprob(a, r, k-1), crashing with RecursionError on k <= 0 or k >= 1000 and redundantly recomputing the base probability k times.

### What is happening

The helper fails on both ends of `k` and repeats work unnecessarily. Because its only stopping check is `k == 1`, passing `k = 0` or any negative integer steps downward without stopping until Python aborts with a recursion error. Passing any valid `k` at or above the interpreter's recursion limit (1000 by default) also crashes with a recursion error. Even for small `k`, every recursive frame calls `forgeryprob(a, r, 1)` again, recomputing the high-precision power `(1 - 1 / 2^a)^r` once per tree rather than once total.

### Why it matters

Low severity. Production signing, verification, and the specification's default stateless parameter constants are unaffected because they use `compute_sigma` rather than `compute_sigma_bhk19`. However, anyone using the kept reference routine to cross-check boundary or high-tree-count parameter sets hits avoidable crashes and `k`-fold redundant arithmetic.

## FND-151780 — Decimal(0)**0 raises InvalidOperation in compute_sigma, qhitprob, compute_sigma_bhk19, and forgeryprob

- Severity: **low** · Reviews: 3
- Full record: [FND-151780](https://shrincs.review/findings/FND-151780/)

In SHRINCS/shrincs-bip impl/meta/stateless_params.py, Decimal(0)**0 raises unhandled decimal.InvalidOperation across compute_sigma, qhitprob, compute_sigma_bhk19, and forgeryprob on valid boundary inputs (a=0 or leaves=1 with r=qs), breaking algebraic equivalence.

### What is happening

Python's `Decimal` arithmetic raises `decimal.InvalidOperation` on `Decimal(0) ** 0` instead of returning `Decimal(1)`. All four functions hit this edge case on valid boundary inputs: `compute_sigma` and `StatelessParameterSet.sigma()` crash when `a = 0` at `j = 0`, `forgeryprob` crashes when `a = 0` and `r = 0`, and `qhitprob` and `compute_sigma_bhk19` crash when `leaves = 1` and `r = qs` (including `sigs = 0`, where `compute_sigma` returns zero).

### Why it matters

Automated parameter sweeps, boundary tests, and cross-checks comparing the optimized inclusion-exclusion implementation against the reference binomial sum crash with unhandled exceptions on mathematically well-defined degenerate trees (`a = 0` or `leaves = 1`). Even after fixing the loop bound and precision context in the reference sum, single-leaf inputs still raise `InvalidOperation` on the sole nonzero term `r = sigs`.
