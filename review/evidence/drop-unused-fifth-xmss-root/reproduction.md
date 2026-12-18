# Reproduction — Stop the stateless signer from recovering an unused fifth XMSS root

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_hypertree_sign_cost_model.py`

## Cited source locations

- `impl/shrincs.py:101-1164` (`hypertree_sign`) — FND-028041
- `impl/meta/stateless_params.py:164-232` (`StatelessParameterSet._metrics`) — FND-028041
- `impl/meta/__init__.py:9-75` (`STATELESS_SIGN_COMPRESSIONS_AVG`) — FND-028041

## Suggested fix for FND-028041

Recover a root only when another layer remains to sign it. Keep the final layer's signature in the returned result. A regression test can check that five signing calls produce exactly four root recoveries and that the signature bytes remain unchanged.
