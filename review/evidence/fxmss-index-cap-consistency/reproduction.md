# Reproduction — Reconcile the FXMSS index cap in Custom Shapes and fxmss_sign with 64-bit addressing

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_fxmss_index_width.py`

## Cited source locations

- `SHRINCS.md:2277-2319` (`Custom Shapes and Caveats (index < 2**32 vs |L| <= 2**64 vs index < 2**64)`) — FND-000851
- `SHRINCS.md:2386-2447` (`fxmss_sign (leaf_index < 2**32 prose vs 64-bit assertions)`) — FND-000851
- `SHRINCS.md:3090-3136` (`shrincs_sf_leaf_select (BXMSS depths up to 64)`) — FND-000851
- `SHRINCS.md:3199-3238` (`shrincs_sign (passes BXMSS leaf_index up to 2**64 - 1 to fxmss_sign)`) — FND-000851
- `SHRINCS.md:3305-3315` (`shrincs_verify (64-bit leaf_index width and range check)`) — FND-000851
- `SHRINCS.md:3442-3442` (`footnote fxmss_node_index (64-bit unsigned integer indexes)`) — FND-000851
- `impl/shrincs.py:1260-1316` (`fxmss_sign (docstring < 2**32 vs assertions using FXMSS_INDEX_BITS = 64)`) — FND-000851
- `src/crypto/shrincs.cpp:351-364` (`Verify (64-bit leaf_index decoding)`) — FND-000851
- `crates/shrincs/src/lib.rs:129-174` (`Shape and Structure (prescribed shapes only, BXMSS_MAX_DEPTH = 64)`) — FND-000851
