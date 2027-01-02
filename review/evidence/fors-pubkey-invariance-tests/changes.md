# Changes and sources — Add FORS public-key invariance and tree-root unit tests

None of the 8 existing test files exercise fors_sign, fors_node, fors_pubkey_from_sig or T_k, so a regression in FORS recovery would go unnoticed. The PR adds a unit test that signs two different message digests with the same layer, tree address and keypair index. It asserts that both recovered public keys match each other and match the compressed root computed directly from the tree roots.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_fors.py` | New tests check that the recovered FORS key is the same for two digests, equals T_k over fors_node roots, and changes when the signature is tampered with or verified against the wrong digest. | [FND-375353](https://shrincs.review/findings/FND-375353/) |