# Changes and sources — Fix count_target_sum_messages hang and ValueError when log_w divides 128

When log_w divides 128, the function loops over 2**log_w terms with chain_count-1 chains. This is infeasible at width 64 and raises ValueError at width 128 because l1 becomes 0. One call with the full chain count is exact for every integer target.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/meta/stateful_params.py` | When no padding bits remain, use one num_messages_sum call over all chains instead of looping 2**log_w times, avoiding the hang and the ValueError at log_w 128. | [FND-366591](https://shrincs.review/findings/FND-366591/) |
| `impl/meta/common.py` | Return 1 for target 0 (and 0 otherwise) when there are zero chains, instead of crashing in comb with a negative argument. | [FND-366591](https://shrincs.review/findings/FND-366591/) |
| `tests/unit/test_stateful_target_sum_count.py` | Compare the new result against the old loop for several widths and check that widths 64 and 128 return immediately with correct values. | [FND-366591](https://shrincs.review/findings/FND-366591/) |