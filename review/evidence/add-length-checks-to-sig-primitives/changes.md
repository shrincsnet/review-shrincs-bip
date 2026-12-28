# Changes and sources — Reject wrong-length inputs in hypertree, WOTS+C, WOTS-TW and SLH-DSA primitives

Several primitives accept oversized signatures or wrong-length messages, or crash on contexts over 255 bytes. The PR adds explicit length checks, matching the existing top-level verifiers and FIPS 205. Each primitive returns an error or False instead of crashing or hashing garbage, and the pseudocode in the BIP is updated to match.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/shrincs.py` | wots_tw_message_to_indexes asserts a 16-byte message (covers wots_tw_sign and wots_tw_pubkey_from_sig), and wots_tw_pubkey_from_sig asserts the signature is WOTS_TW_CHAINS_SIZE bytes. | [FND-152874](https://shrincs.review/findings/FND-152874/) |
| `tests/unit/test_wots_tw_length_checks.py` | Adds tests for a valid round trip plus empty, short, oversized and truncated messages and signatures. | [FND-152874](https://shrincs.review/findings/FND-152874/) |