# Changes and sources — Extend the R1 signature and keygen vectors to cover index widths, the last counter and WOTS-TW checksums

The six R1 signature vectors use only 1-byte indexes (1 and 22) and one 8-byte index. Wrong index decoders therefore pass, and so does a signer that reuses the previous leaf at the last UXMSS counter. The five WOTS-TW messages also miss 285 byte-swap pairs in a one-byte-at-a-time checksum. This PR adds the missing vectors.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_vector_coverage_gaps.py` | Adds tests that check every WOTS-TW digit at each message position against an independent checksum, and that signing at a UXMSS key's final counter verifies and differs from the previous counter's signature. | [FND-006014](https://shrincs.review/findings/FND-006014/) · [FND-001971](https://shrincs.review/findings/FND-001971/) · [FND-001349](https://shrincs.review/findings/FND-001349/) |