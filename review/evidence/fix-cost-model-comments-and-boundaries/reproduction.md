# Reproduction — Align the reference implementation's cost model, comments and error boundaries with the spec

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/meta/stateful_params.py`

## Cited source locations

- `impl/shrincs.py:1148-1164` (`hypertree_sign`) — FND-153076
- `impl/meta/stateless_params.py:173-210` (`StatelessParameterSet._metrics`) — FND-153076
- `impl/meta/__init__.py:74-75` (`STATELESS_SIGN_COMPRESSIONS_AVG`) — FND-153076
- `impl/meta/stateful_params.py:130-160` (`uxmss_sign_compressions`) — FND-151100
- `impl/shrincs.py:948-959` (`wots_c_sign`) — FND-151100
- `impl/meta/stateful_params.py:27-62` (`StatefulParameterSet.count_target_sum_messages and target_sum_fail_probability_log2`) — FND-145051
- `impl/meta/stateful_params.py:72-93` (`StatefulParameterSet.constant_sum, grind_fail_probability_log2, and expected_grinding_attempts`) — FND-145051
- `impl/meta/common.py:5-18` (`num_messages_sum`) — FND-145051
- `impl/meta/__init__.py:20-23` (`STATEFUL = StatefulParameterSet(WOTS_C_CHAIN_BITS)`) — FND-145051
- `impl/shrincs.py:100-131` (`WOTS_C_CHAIN_BITS, SHRINCS_SECURITY_BITS, WOTS_C_CHAIN_COUNT, and WOTS_C_CONSTANT_SUM`) — FND-145051

## Suggested fix for FND-153076

Guard lines 1159 through 1161 of `impl/shrincs.py` with `if j < SPHX_LAYER_COUNT - 1:` to match Algorithm 12 and the performance model, or explicitly document the discarded top-layer call and include `d * xmss_verify_avg` in the model.

## Suggested fix for FND-151100

Update the four inline comments so the constant-sum term is labeled as hash-chain iterations and the chain-count term is labeled as chain-start pseudorandom calls.

## Suggested fix for FND-145051

State the exact failing region for 32 uniform 4-bit digits: `0..49` or `431..480` within valid sums `0..480` (with `50..430` finite), plus all out-of-range targets where `n_valid = 0`.
