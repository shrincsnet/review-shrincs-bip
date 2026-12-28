# Changes and sources — Fix precision, recursion and zero-power failures in stateless_params.py

compute_sigma clamps cancellation noise to zero at fixed precision, so insecure sets can look secure. forgeryprob recurses linearly and crashes on k<=0 or large k. Several functions raise InvalidOperation on Decimal(0)**0 at valid boundary inputs. The PR makes these numerically robust and adds regression tests.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/meta/stateless_params.py` | compute_sigma now scales its precision with k, sigs and tsec, raises instead of clamping clearly negative sums to zero, and avoids Decimal(0)**0 at j == 0 and sigs == 0. | [FND-151099](https://shrincs.review/findings/FND-151099/) · [FND-151780](https://shrincs.review/findings/FND-151780/) |
| `impl/meta/stateless_params.py` | forgeryprob is now non-recursive, computes the per-tree probability once, and rejects negative k, so large and zero k work. | [FND-151631](https://shrincs.review/findings/FND-151631/) · [FND-151780](https://shrincs.review/findings/FND-151780/) |
| `impl/meta/stateless_params.py` | qhitprob handles the single-leaf case directly, which also fixes compute_sigma_bhk19 for leaves == 1. | [FND-151780](https://shrincs.review/findings/FND-151780/) |
| `tests/unit/test_stateless_params_numerics.py` | Adds regression tests for the insecure parameter set that used to return zero, plus k=0, k=1000 and a=0 edge cases. | [FND-151099](https://shrincs.review/findings/FND-151099/) · [FND-151631](https://shrincs.review/findings/FND-151631/) · [FND-151780](https://shrincs.review/findings/FND-151780/) |