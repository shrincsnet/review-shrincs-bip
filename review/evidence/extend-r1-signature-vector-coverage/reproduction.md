# Reproduction — Extend the R1 signature and keygen vectors to cover index widths, the last counter and WOTS-TW checksums

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_vector_coverage_gaps.py`

## Cited source locations

- `tools/gen_test_vectors.py:71-201` (`SIGNATURES_VALID_TEST_VEC_INPUTS, generate_signatures_valid_test_vectors`) — FND-001349
- `vectors/signatures_valid.csv.fp:1` — FND-001349
- `impl/shrincs.py:1744-1785` (`shrincs_sf_leaf_select`) — FND-001349
- `impl/shrincs.py:1878-1882` (`shrincs_sign (leaf index encoding)`) — FND-001349
- `impl/shrincs.py:1937-1972` (`shrincs_verify (stateful path)`) — FND-001349
- `SHRINCS.md:3371` — FND-001349
- `src/crypto/shrincs.cpp:352-365` — FND-001349
- `tools/gen_test_vectors.py:26-53` (`KEYGEN_TEST_VEC_INPUTS, generate_keygen_vectors`) — FND-001971
- `tools/gen_test_vectors.py:71-167` (`SIGNATURES_VALID_TEST_VEC_INPUTS`) — FND-001971
- `vectors/keygen.csv.fp:1` — FND-001971
- `vectors/signatures_valid.csv.fp:1` — FND-001971
- `impl/shrincs.py:1713-1719` (`shrincs_keygen (structure checks)`) — FND-001971
- `impl/shrincs.py:1744-1785` (`shrincs_sf_leaf_select`) — FND-001971
- `impl/shrincs.py:1878-1882` (`shrincs_sign (leaf-index encoding)`) — FND-001971
- `SHRINCS.md:3371-3375` (`Reference implementation (test vectors TODO)`) — FND-001971
- `crates/shrincs/tests/upstream_vectors.rs:40-113` (`keygen_csv_matches_upstream_fingerprint, signatures_valid_csv_matches_upstream_fingerprint`) — FND-001971
- `SHRINCS.md:445-448` — FND-006014
- `SHRINCS.md:1397-1438` — FND-006014
- `SHRINCS.md:3367-3375` — FND-006014
- `impl/shrincs.py:686-719` — FND-006014
- `impl/shrincs.py:789-823` — FND-006014
- `impl/shrincs.py:1110-1125` — FND-006014
- `impl/shrincs.py:1166-1201` — FND-006014
- `impl/shrincs.py:1529-1553` — FND-006014
- `impl/shrincs.py:1579-1589` — FND-006014
- `impl/shrincs.py:1669-1683` — FND-006014
- `impl/shrincs.py:1920-1935` — FND-006014
- `tools/gen_test_vectors.py:55-201` — FND-006014
- `vectors/signatures_valid.csv.fp:1` — FND-006014
- `tests/upstream/signatures_valid.csv:2-7` — FND-006014

## Suggested fix for FND-006014

Keep the five messages and add the 26 inputs below at the message map. Compare all 35 chain indexes on each call. If the four earlier tests for checksum bits are already in use, the alternative set needs 25 additions.
