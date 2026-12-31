# Changes and sources — Fix stateless parameter validation and metrics for large log_w

Two small bugs sit in the same parameter-set helper. Metrics crash with ValueError for any log_w >= 128 because a zero-length chain count reaches math.comb(-1, -1). Separately, __post_init__ accepts floats and bools, which causes crashes or float-valued metrics. One PR fixes both and adds tests.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/meta/stateless_params.py` | Require exact int for all seven fields so floats and bools are rejected up front, and compute the single-chain checksum average directly so large log_w no longer allocates a 2**log_w table. | [FND-356240](https://shrincs.review/findings/FND-356240/) · [FND-356247](https://shrincs.review/findings/FND-356247/) |
| `impl/meta/common.py` | Return the correct count for zero chains instead of calling comb with negative arguments. | [FND-356240](https://shrincs.review/findings/FND-356240/) |
| `tests/unit/test_stateless_params_validation.py` | Cover type validation, zero-chain counts and metrics for log_w >= 128, plus an unchanged small-log_w size. | [FND-356240](https://shrincs.review/findings/FND-356240/) · [FND-356247](https://shrincs.review/findings/FND-356247/) |