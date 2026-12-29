# Changes and sources — Add edge-case rows to the valid signature test vectors

All six current valid-signature rows sign "hello" with an empty context. They miss several classes of implementation bugs: SHA-256 padding-boundary errors, signers that reject empty messages, 64-bit shift overflow at leaf_depth 64, and wrong child ordering at the rightmost XMSS parents. This PR adds targeted rows to the generator and regenerates the fingerprint file.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_signature_edge_cases.py` | Signs and verifies messages at SHA-256 padding boundary lengths on the stateful and stateless paths, so padding bugs in a hash implementation are caught. | [FND-002790](https://shrincs.review/findings/FND-002790/) |
| `tests/unit/test_signature_edge_cases.py` | Signs and verifies at state_ctr 62 and 63 on the depth-255 unbalanced key, covering leaf_depth 63 and 64. | [FND-152667](https://shrincs.review/findings/FND-152667/) |
| `tests/unit/test_signature_edge_cases.py` | Adds positive empty-message sign/verify tests on both paths, with and without a non-empty context. | [FND-176013](https://shrincs.review/findings/FND-176013/) |