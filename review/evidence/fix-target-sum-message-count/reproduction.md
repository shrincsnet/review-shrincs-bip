# Reproduction — Fix count_target_sum_messages hang and ValueError when log_w divides 128

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/meta/common.py`
- `impl/meta/stateful_params.py`

## Cited source locations

- `impl/meta/stateful_params.py:15-42` (`chain_count, trail_bits, pad_bits and count_target_sum_messages exponential sum`) — FND-366591
- `impl/meta/stateful_params.py:64-74` (`trailing_index_max and constant_sum`) — FND-366591
- `impl/meta/common.py:5-18` (`num_messages_sum coefficient formula and comb(..., l1-1) crash at l1=0`) — FND-366591

## Suggested fix for FND-366591

When pad_bits is zero, replace the loop with one call to num_messages_sum(w, chain_count(), target), exact for all integer targets and keeping l1 at least one. Handle l1=0 separately for other callers.
