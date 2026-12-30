# Changes and sources — Reconcile the FXMSS index cap in Custom Shapes and fxmss_sign with 64-bit addressing

SHRINCS.md and fxmss_sign cap FXMSS indexes at 2^32. This contradicts the |L| <= 2^64 limit, the index < 2^64 statements, BXMSS_MAX_DEPTH=64 and the 64-bit assertions in fxmss_sign. Under the 2^32 cap no custom tree could exceed about 2^38.82 leaves, so the stated |L| bound is unattainable. The fix is to make the text and code agree on one bound.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_fxmss_index_width.py` | Pins FXMSS indexes to 64-bit width and checks that indexes above 2^32 are accepted while 2^64 is rejected, guarding the bound the prose should state. | [FND-000851](https://shrincs.review/findings/FND-000851/) |