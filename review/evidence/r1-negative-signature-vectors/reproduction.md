# Reproduction — Add a negative signature vector set to R1

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_negative_vectors.py`
- `tools/gen_test_vectors.py`

## Cited source locations

- `tools/gen_test_vectors.py:71-201` (`SIGNATURES_VALID_TEST_VEC_INPUTS and valid-only signature vector generator`) — FND-149706
- `impl/shrincs.py:1938-1951` (`shrincs_verify leaf_depth and leaf_index range rejection`) — FND-149706
- `tools/gen_test_vectors.py:71-208` (`SIGNATURES_VALID_TEST_VEC_INPUTS and generate_signatures_valid_test_vectors`) — FND-153714
- `impl/shrincs.py:961-1000` (`wots_c_pubkey_from_sig post-grinding chain completion and T_sf compression`) — FND-153714
- `impl/shrincs.py:1940-1970` (`shrincs_verify stateful root == sf_root comparison`) — FND-153714
- `tools/gen_test_vectors.py:71-167` (`SIGNATURES_VALID_TEST_VEC_INPUTS`) — FND-197836
- `bip-XXXX/impl/shrincs.py:1834-1835` (`shrincs_sign context length guard`) — FND-197836

## Suggested fix for FND-149706

Add negative stateful-signature vectors that alter the high bits of `leaf_index` beyond `leaf_depth` for several `leaf_depth` values below 64, and check that verification rejects them.

## Suggested fix for FND-153714

Add a `vectors/signatures_invalid.csv` generator (and corresponding `.fp` fingerprint) in `tools/gen_test_vectors.py` asserting `not shrincs_verify(...)`, including stateful signatures with an intact valid grinding counter and single-bit mutations in both a digit-0 chain and a digit-15 zero-step chain.

## Suggested fix for FND-197836

Add same-message cross-context negative cases at lengths 0, 1 and 255 on both paths, including two 255-byte contexts differing only in the last byte.
