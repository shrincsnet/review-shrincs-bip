# Recorded evidence — Add a negative signature vector set to R1

Question: Should R1 publish invalid-signature vectors, covering leaf_index high bits, corrupted WOTS+C chains and context-length pairs?

## FND-149706 — Test-vector generator omits negative stateful leaf_index high-bit cases

- Severity: **informational** · Reviews: 3
- Full record: [FND-149706](https://shrincs.review/findings/FND-149706/)

tools/gen_test_vectors.py emits only signatures_valid.csv from valid state_ctr inputs and has no negative vector for a leaf_index whose high bits exceed leaf_depth when leaf_depth < 64. The verifier rejects it, but without one an implementation that masks leaf_index could pass the suite.

### What is happening

All six generator inputs use valid state counters; there is no negative-signature input list or invalid-vector generator. Consequently no vector has nonzero excess high bits in the big-endian `leaf_index` bytes for `leaf_depth` below 64, such as `leaf_index = 64` at `leaf_depth = 6` (`leaf_height = 249`).

### Why it matters

The reference verifier rejects that value, but an independent implementation that masks `leaf_index` to `leaf_depth` bits would accept it and still pass every published signature vector. This is an informational vector-gap, not a reported defect in the reference verifier.

## FND-153714 — Reference signature vectors omit corrupted WOTS+C chain values with a valid grinding counter

- Severity: **informational** · Reviews: 3
- Full record: [FND-153714](https://shrincs.review/findings/FND-153714/)

tools/gen_test_vectors.py generates only six valid signature rows in vectors/signatures_valid.csv and zero negative vectors, leaving corrupted WOTS+C chain elements under an intact valid grinding counter (including 0-step digit-15 and 15-step digit-0 chains) completely untested.

### What is happening

The official test-vector suite contains no negative signature vectors at all, and specifically no vector where the 2-byte WOTS+C grinding counter is valid (passing `wots_c_map_digest` with sum 240) while one or more of the 32 WOTS+C chain values are corrupted. Neither a corrupted chain requiring full iteration (digit 0) nor a corrupted zero-step tip (digit 15, untouched by `wots_c_chain_iter` and checked only by `T_sf` and root equality) is covered.

### Why it matters

A buggy verifier that stops after checking the grinding counter, misindexes chain slices, drops zero-step digit-15 tips, or fails to compare the recovered root against `sf_root` passes every official vector in `signatures_valid.csv`. Adding negative vectors closes this conformance gap for independent implementations.

## FND-197836 — Context-binding test uses only 7-byte contexts; 1- and 255-byte pairs are untested

- Severity: **informational** · Reviews: 4
- Full record: [FND-197836](https://shrincs.review/findings/FND-197836/)

At SHRINCS/shrincs-bip aba7b30 the only cross-context negative test signs with the 7-byte contexts ctx-one/ctx-two on both paths (test_sign_verify.py L364-381); all six official signature vectors use an empty context (gen_test_vectors.py L71-167). No 1-byte or 255-byte context pair is tested.

### What is happening

The only pinned cross-context negative test is `ContextBindingTest` (tests/integration/test_sign_verify.py lines 364-381). It signs with the 7-byte context `ctx-one` and checks that the signature fails under `b""` and the 7-byte `ctx-two`, on both the stateful and stateless paths. Neither a 1-byte nor a 255-byte context appears in any pinned test or vector; the fuzz tests only draw lengths 256 to 1023 and assert rejection. The published vector set has no negative rows.

### Why it matters

The reference is correct by reading: the length guard is present and the context is framed with a one-byte length before the message (lines 1864 and 1961). The gap is coverage. The two non-empty contexts differ at byte index 4, so a verifier that used only the first five context bytes, or truncated the context at any length from 5 to 254, would pass every pinned test. A framing or length error at the 1-byte or 255-byte boundary would go undetected.
