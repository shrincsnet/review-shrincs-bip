# Reproduction — Add FORS public-key invariance and tree-root unit tests

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_fors.py`

## Cited source locations

- `impl/shrincs.py:1462-1515` (`fors_sign and fors_pubkey_from_sig`) — FND-375353

## Suggested fix for FND-375353

Add a unit test that calls the FORS signing and recovery helpers on two different message digests using the same layer, tree address, and keypair index, asserting both recovered keys match each other and match the compressed root computed directly from the tree nodes.
