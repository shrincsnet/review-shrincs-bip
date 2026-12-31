# Reproduction — Fix stateless parameter validation and metrics for large log_w

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/meta/common.py`
- `impl/meta/stateless_params.py`

## Cited source locations

- `impl/meta/common.py:5-18` — FND-356240
- `impl/meta/stateless_params.py:11-17` — FND-356240
- `impl/meta/stateless_params.py:46-59` — FND-356240
- `impl/meta/stateless_params.py:123-127` — FND-356240
- `impl/meta/stateless_params.py:144-162` — FND-356240
- `impl/meta/stateless_params.py:230-260` — FND-356240
- `impl/shrincs.py:16-23` — FND-356240
- `impl/shrincs.py:99-114` — FND-356240
- `impl/meta/stateless_params.py:113-130` — FND-356247
- `impl/meta/stateless_params.py:11-17` — FND-356247
- `impl/meta/stateless_params.py:98-110` — FND-356247
- `impl/meta/stateless_params.py:135-142` — FND-356247
- `impl/meta/stateless_params.py:144-228` — FND-356247
- `impl/meta/stateless_params.py:238-252` — FND-356247
- `bip-XXXX.md:545-549` — FND-356247

## Suggested fix for FND-356240

Handle l1 = 0 in num_messages_sum by returning 1 for p = 0 and 0 otherwise. The average helper would then allocate 2**log_w entries and raise OverflowError at line 64, so also compute the single-chain average directly or defer it until needed, letting signature_size and keygen_compressions return their exact values.

## Suggested fix for FND-356247

In __post_init__, require type(value) is int for all seven fields and raise ValueError for bool or float values before the positivity and divisibility checks.
