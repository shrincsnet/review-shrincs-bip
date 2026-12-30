# Recorded evidence — Reconcile the FXMSS index cap in Custom Shapes and fxmss_sign with 64-bit addressing

Question: Should the Custom Shapes text and fxmss_sign use the same 64-bit index bound (index < 2^64, |L| <= 2^64) that the rest of SHRINCS.md and the reference code already use, instead of the stray 2^32 cap?

## FND-000851 — FXMSS 2^32 index cap in Custom Shapes and fxmss_sign contradicts 64-bit addressing and makes |L| <= 2^64 unattainable

- Severity: **low** · Reviews: 0
- Full record: [FND-000851](https://shrincs.review/findings/FND-000851/)

SHRINCS.md L2284 and fxmss_sign L2397 (impl/shrincs.py L1278) cap FXMSS indexes at 2^32, contradicting L2293 (|L|<=2^64), L2311/L3442 (index<2^64), BXMSS_MAX_DEPTH=64, and fxmss_sign's 64-bit assertions. Under index<2^32, no custom tree can exceed 225*2^31 (<2^38.82) leaves.
