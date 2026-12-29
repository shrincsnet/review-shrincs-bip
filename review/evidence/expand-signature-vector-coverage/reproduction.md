# Reproduction — Add edge-case rows to the valid signature test vectors

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_signature_edge_cases.py`

## Cited source locations

- `tools/gen_test_vectors.py:71-201` (`SIGNATURES_VALID_TEST_VEC_INPUTS, generate_signatures_valid_test_vectors`) — FND-002790
- `vectors/signatures_valid.csv.fp:1` — FND-002790
- `impl/shrincs.py:372-395` (`sha256, hmac_sha256`) — FND-002790
- `impl/shrincs.py:515-606` (`H_msg_sl, H_msg_sf, PRF_msg_sl, PRF_msg_sf`) — FND-002790
- `impl/shrincs.py:1627-1633` (`slh_dsa_sign (contextualized_msg)`) — FND-002790
- `impl/shrincs.py:1855-1870` (`shrincs_sign (bound_message, PRF_msg_sf, H_msg_sf)`) — FND-002790
- `impl/shrincs.py:1959-1965` (`shrincs_verify (stateful bound_message, H_msg_sf)`) — FND-002790
- `SHRINCS.md:3371` — FND-002790
- `src/test/data/shrincs_vectors.json` (`msg and ctx fields of all 41 entries`) — FND-002790
- `tools/gen_test_vectors.py:71-167` (`SIGNATURES_VALID_TEST_VEC_INPUTS`) — FND-152667
- `impl/shrincs.py:1943-1952` (`shrincs_verify`) — FND-152667
- `tools/gen_test_vectors.py:71-167` (`SIGNATURES_VALID_TEST_VEC_INPUTS`) — FND-176013
- `tools/gen_test_vectors.py:74-75` (`first fixture message and ctx`) — FND-176013
- `vectors/signatures_valid.csv.fp:1` (`committed valid-signature fingerprint`) — FND-176013
- `bip-XXXX.md:3217-3226` (`stateful bound_message framing`) — FND-176013
- `bip-XXXX.md:2900-2909` (`stateless contextualized_msg framing`) — FND-176013
- `tools/gen_test_vectors.py:71-201` (`SIGNATURES_VALID_TEST_VEC_INPUTS and signature writer`) — FND-308174
- `bip-XXXX.md:2017-2063` (`xmss_pubkey_from_sig`) — FND-308174
- `SHRINCS.md:685-779` (`SL_XMSS_TREE, Address.pack and XmssTree`) — FND-308174
- `SHRINCS.md:972-991` (`H`) — FND-308174
- `impl/shrincs.py:1110-1125` (`xmss_pubkey_from_sig`) — FND-308174
- `impl/shrincs.py:1192-1201` (`hypertree_verify`) — FND-308174
- `bip-XXXX.md:415-420` (`SPHX_XMSS_HEIGHT and SPHX_LAYER_COUNT`) — FND-308174
- `impl/shrincs.py:1028-1042` (`xmss_node`) — FND-308174
- `impl/shrincs.py:1071-1082` (`xmss_sign`) — FND-308174
- `impl/shrincs.py:1721-1726` (`shrincs_keygen`) — FND-308174
- `tools/gen_test_vectors.py:26-53` (`generate_keygen_vectors`) — FND-308174

## Suggested fix for FND-002790

Add valid signature rows on both signing paths whose message lengths put each message hash input at 55, 56, 63 and
64 bytes past a block boundary. With an empty context these are messages of 44, 45, 52 and 53 bytes on the stateful
path and 53, 54, 61 and 62 bytes on the stateless path.

## Suggested fix for FND-152667

Add a `SignVectorInput` row in `tools/gen_test_vectors.py` using the existing depth-255 unbalanced key at `state_ctr=63` (`leaf_depth=64`), optionally alongside `state_ctr=62` (`leaf_depth=63`), and regenerate `vectors/signatures_valid.csv.fp`.

## Suggested fix for FND-176013

Add one valid stateful row and one valid stateless row with `message=b""` (for
example using the `ctx=b"ctx-one"` value already present in the test suite),
with their expected signatures or fingerprints.

## Suggested fix for FND-308174

Add eight XMSS paths with the leaf indices below. Check the address and the ordered inputs to H at each step.
