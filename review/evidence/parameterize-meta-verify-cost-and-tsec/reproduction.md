# Reproduction — Stop hardcoding message length and security level in the parameter calculators

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/meta/stateful_params.py`
- `impl/meta/stateless_params.py`
- `tests/unit/test_message_length_params.py`

## Cited source locations

- `impl/meta/stateless_params.py:198-218` (`StatelessParameterSet._metrics hardcodes 4 H_msg_sl compressions (L215-217) and omits zeros(4) at L2`) — FND-154699
- `impl/meta/stateful_params.py:102-109` (`StatefulParameterSet.verify_compressions hardcodes 4 H_msg_sf compressions (L108)`) — FND-154699
- `impl/shrincs.py:515-561` (`H_msg_sl (with zeros(4) outer suffix at L531) and H_msg_sf preimage layouts`) — FND-154699
- `impl/meta/stateless_params.py:12-17` (`wots_tw_chain_counts`) — FND-151098
- `impl/meta/stateless_params.py:98-142` (`StatelessParameterSet.trailing_index_max`) — FND-151098
- `impl/meta/stateless_params.py:152-210` (`StatelessParameterSet._metrics`) — FND-151098

## Suggested fix for FND-154699

Parameterize `verify_compressions` and `_metrics` by `(msg_len=32, ctx_len=0)`, compute `H_msg` via `sha256_compressions(...)` instead of literal `4`, and add `+ 4` for `zeros(4)` at line 203.

## Suggested fix for FND-151098

Either reject any `tsec` value other than 128 in the dataclass initializer, or derive the digest bit width and node byte length consistently from `tsec` across every helper.
