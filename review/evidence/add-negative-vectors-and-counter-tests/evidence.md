# Recorded evidence — Add negative test vectors and WOTS+C counter/index-map tests

Question: Should the test vectors and test suite cover invalid sf_structure inputs, tampered WOTS+C grinding counters, counter boundary values, and the exact digest-to-index map?

## FND-147811 — SHRINCS test vectors omit all negative sf_structure rejection cases for keygen and sign

- Severity: **informational** · Reviews: 3
- Full record: [FND-147811](https://shrincs.review/findings/FND-147811/)

In shrincs-bip (tools/gen_test_vectors.py and vectors/), only valid keygen and signature CSVs exist; neither covers invalid sf_structure rejection (tree_shape >= 2, tree_depth == 0, or balanced tree_depth > 64) required by impl/shrincs.py shrincs_keygen and shrincs_sign.

### What is happening

The official test-vector generator and published vector directory include only valid key-generation and valid signature rows. The key-generation input class stores the tree shape as a boolean, so reserved shape bytes cannot even be represented, and both generator functions abort with an exception on any error result instead of recording negative rejection test cases.

### Why it matters

Yes. Because no negative structure vectors are published, implementations that omit the shape or depth guards pass the entire reference vector suite. Four separate downstream implementations have already shipped bugs accepting depth-zero trees, balanced depths above sixty-four, or unknown shape bytes while remaining green on the official vectors.

## FND-153877 — Reference signature test vectors and integration tests omit invalid WOTS+C grinding counters

- Severity: **informational** · Reviews: 3
- Full record: [FND-153877](https://shrincs.review/findings/FND-153877/)

In SHRINCS/shrincs-bip (tools/gen_test_vectors.py and tests/integration/test_sign_verify.py), neither the published signature vectors nor TamperRejectionTest exercises a mutated 2-byte WOTS+C grinding counter that triggers wots_c_map_digest returning None.

### What is happening

Neither the official test-vector generator (`tools/gen_test_vectors.py`, lines 70-206) nor the deterministic integration tamper test (`tests/integration/test_sign_verify.py`, lines 385-415) tests a stateful signature whose two-byte grinding counter fails the constant-sum check. The vector generator emits only valid signatures, and `TamperRejectionTest.test_tampered_signature_rejected` flips only bit offsets 0, 1, 189, half-length, and final bit, which all fall outside bytes 18 and 19 where the grinding counter resides for a depth-1 leaf.

### Why it matters

Yes. An independent verifier that omits the constant-sum rejection check or mishandles the null return from `wots_c_map_digest` passes every published signature vector and every fixed offset in the integration tamper test.

## FND-196726 — No test of the reference implementation exercises WOTS+C counters 65,534 or 65,535

- Severity: **informational** · Reviews: 3
- Full record: [FND-196726](https://shrincs.review/findings/FND-196726/)

The pinned reference tests never set a WOTS+C grinding counter: the only high-counter test searches from 61,440 and returns at its first hit, the six signature vectors pass no counter, and the fuzz tests use random leaf counters. A pass at 65,534 followed by a miss at 65,535 is never exercised.

### What is happening

No committed test exercises the top of that range. tests/integration/test_sign_verify.py, lines 224-252, is the only test that chooses a counter: it scans from 61,440 upward and returns at the first hit, expected about 66 counters above 61,440, so it does not assert a hit at 65,534 or a miss at 65,535. The six generated signature vectors pass no counter to the signer, and the fuzz tests only sign with random leaf counters.

### Why it matters

The soundness argument is unaffected, because the verifier accepts any counter whose digits sum to 240 (impl/shrincs.py, lines 983-988). The gap means an off-by-one at the end of the loop, or a mishandled hit at 65,535, would pass every committed check; reaching 65,534 by chance has probability 2^-90.62.

## FND-283050 — The stateful test suite passes with a bit permutation that changes WOTS+C index sums

- Severity: **informational** · Reviews: 2
- Full record: [FND-283050](https://shrincs.review/findings/FND-283050/)

Reversing the bits within every WOTS+C index changes the recorded decision-input sums from 240 to 30, 78 and 150, yet all 56 suite tests still pass: the suite observes the sum only through signer-verifier round trips sharing one digest-to-index map, so no fixed permutation can fail any check.

### What is happening

This finding is about the test suite, not the specification. No test feeds a synthetic value to the digest map or compares returned indexes to expected values. Every stateful check signs and verifies through one shared digest-to-index map, so any fixed rearrangement of the 128 bits passes. Reversing the bits within each index moves bits between weights; the three recorded decision inputs change from 240 to 30, 78 and 150, yet all 56 tests pass. The suite detects no bit permutation that changes the index sum.

### Why it matters

Informational: this measures test coverage, not unsafe behavior. The specified conversion is unchanged and signatures stay self-consistent, so nothing breaks at runtime. The gap matters to implementers relying on the suite to catch digit-extraction mistakes.
