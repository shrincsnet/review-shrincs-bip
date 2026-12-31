# Changes and sources — Fix Decimal precision and underflow in forgeryprob and qhitprob

forgeryprob returns zero for FORS height 95 or more because the default 28-digit context rounds the base to exactly one. qhitprob flushes (1-p)**(qs-r) to zero for very large qs/leaves, so compute_sigma_bhk19 returns 0. Run both under an adequate local Decimal context or compute in log space, and add regression tests.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/meta/stateless_params.py` | forgeryprob now runs at compute_sigma's 232-digit precision so the base 1 - 1/2**a is no longer rounded to 1 for a >= 95. | [FND-366949](https://shrincs.review/findings/FND-366949/) |
| `impl/meta/stateless_params.py` | qhitprob and compute_sigma_bhk19 now run in a Decimal context with the widest exponent range, so (1-p)**(qs-r) and p**r no longer underflow to zero at large qs/leaves. | [FND-369535](https://shrincs.review/findings/FND-369535/) |
| `tests/unit/test_stateless_params_precision.py` | Adds tests for forgeryprob at large FORS heights (including agreement with compute_sigma) and for qhitprob beyond the default exponent floor, plus a small-parameter sanity check. | [FND-366949](https://shrincs.review/findings/FND-366949/) · [FND-369535](https://shrincs.review/findings/FND-369535/) |