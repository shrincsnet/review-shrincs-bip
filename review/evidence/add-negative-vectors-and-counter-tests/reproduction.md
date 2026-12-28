# Reproduction — Add negative test vectors and WOTS+C counter/index-map tests

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/integration/test_sign_verify.py`
- `tests/unit/test_negative_and_counter_cases.py`

## Cited source locations

- `impl/shrincs.py:1713-1718` (`shrincs_keygen`) — FND-147811
- `impl/shrincs.py:1845-1850` (`shrincs_sign`) — FND-147811
- `tools/gen_test_vectors.py:19-53` (`KeygenVectorInput, generate_keygen_vectors`) — FND-147811
- `impl/shrincs.py:825-853` (`wots_c_map_digest`) — FND-153877
- `impl/shrincs.py:978-996` (`wots_c_pubkey_from_sig`) — FND-153877
- `tools/gen_test_vectors.py:70-206` (`SIGNATURES_VALID_TEST_VEC_INPUTS, generate_signatures_valid_test_vectors`) — FND-153877
- `impl/shrincs.py:848-880` (`wots_c_map_digest and wots_c_grind_to_constant_sum`) — FND-196726
- `impl/shrincs.py:825-881` (`wots_c_map_digest, wots_c_grind_to_constant_sum`) — FND-283050
- `impl/shrincs.py:961-999` (`wots_c_pubkey_from_sig`) — FND-283050
- `impl/meta/stateful_params.py:27-74` (`count_target_sum_messages, target_sum_fail_probability_log2, constant_sum`) — FND-283050
- `tools/gen_test_vectors.py:170-206` (`generate_signatures_valid_test_vectors, generate_test_vectors`) — FND-283050

## Suggested fix for FND-147811

Add a dedicated negative vector CSV (and fingerprint) covering invalid structure rejections for both key generation and signing (both stateful and stateless counter inputs): unbalanced depth zero (`0000`), balanced depth zero (`0100`), balanced depth sixty-five and two-hundred-fifty-five (`0141`, `01ff`), and reserved shape bytes (`0205`, `ff05`).

## Suggested fix for FND-153877

Add a negative verification vector file in `tools/gen_test_vectors.py` containing a stateful signature whose two-byte grinding counter is mutated to a counter with digit sum different from 240 (and verify `wots_c_map_digest` returns `None` and `shrincs_verify` returns `False`), and include bit offsets 144 and 159 (bytes 18 and 19) in `TamperRejectionTest.test_tampered_signature_rejected`.

## Suggested fix for FND-196726

Add a deterministic test that patches the map so only counter 65,534 passes and 65,535 misses, asserting the signer returns 65,534, and a second test that fails all 65,536 counters, asserting `WotsCGrindExhausted`.

## Suggested fix for FND-283050

Add unit tests that feed the three recorded decision inputs and five recorded ordered inputs past the grinding hash into the map, rejecting wrong sums and comparing all 32 indexes in order, and add one full 32-digit case to the split-function tests.
