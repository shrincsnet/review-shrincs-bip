# Recorded evidence — Add FORS public-key invariance and tree-root unit tests

Question: Should the test suite check that fors_pubkey_from_sig recovers the same key for different digests under one keypair address, and that this key equals T_k over the fors_node roots?

## FND-375353 — shrincs-bip tests omit FORS pubkey invariance and T_k root checks

- Severity: **informational** · Reviews: 3
- Full record: [FND-375353](https://shrincs.review/findings/FND-375353/)

At shrincs-bip aba7b302, zero of the 8 test files call fors_sign, fors_node, fors_pubkey_from_sig, or T_k. No test checks that fors_pubkey_from_sig returns one fixed key across two digests for the same keypair address or equals T_k over fors_node roots.

### What is happening

Across all eight unit, integration, and fuzz test files in the reference repository, none calls the FORS signing, node, or recovery functions directly. The only FORS-related assertions test address byte packing.

### Why it matters

Because verification recovers the FORS public key from the signature itself, a bug that accidentally mixes the wrong seed or key address at a single call site can still pass end-to-end sign-then-verify round trips. Checking that two different digests at the same address recover the same key, and match the directly computed roots, directly prevents that class of silent drift.
