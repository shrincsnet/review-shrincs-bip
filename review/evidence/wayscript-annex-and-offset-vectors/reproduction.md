# Reproduction — Add Wayscript test vectors for mixed-input annex hashing and same-length signature splits

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_wayscript_annex_and_offsets.py`

## Cited source locations

- `bip-wayscript.md:225-313` — FND-361602
- `bip-wayscript.md:605-621` — FND-361602
- `src/script/interpreter.cpp:1517-1673` — FND-361602
- `src/script/interpreter.h:172-203` — FND-361602
- `src/validation.cpp:2091-2121` — FND-361602
- `src/test/data/p2mr_script_vectors.json:1-1218` — FND-361602
- `src/test/p2mr_tests.cpp:39-105` — FND-361602
- `src/script/interpreter.cpp:1567-1664` — FND-361602
- `src/test/pq_script_assets_tests.cpp:67-124` — FND-361602
- `impl/shrincs.py:1884-1889` — FND-361602
- `include/shrincs.h:60-76` — FND-361602
- `bip-wayscript.md:114-207` — FND-371812
- `bip-wayscript.md:297-313` — FND-371812
- `bip-waystone.md:65-92` — FND-371812
- `bip-0363.md:430-482` — FND-371812
- `bip-0363/impl/shrincs.py:1773-1958` — FND-371812
- `src/test/data/shrincs_vectors.json:1-354` — FND-371812
- `src/test/shrincs_tests.cpp:30-115` — FND-371812
- `src/crypto/shrincs.cpp:335-365` — FND-371812
- `src/script/interpreter.cpp:378-380` — FND-371812
- `src/test/shrincs_tests.cpp:23-38` — FND-371812
- `src/crypto/shrincs.cpp:351-359` — FND-371812
- `src/script/interpreter.cpp:1918-1943` — FND-371812
- `impl/shrincs.py:1938-1957` — FND-371812
- `include/shrincs.h:19-30` — FND-371812

## Suggested fix for FND-361602

Require a transaction with P2TR first and P2MR second, a one-byte P2MR annex `50` and hash type `01`. Give the expected `sha_annexes` for both input orders.

## Suggested fix for FND-371812

Require two successful 661-byte checks, one for type 0x40 at leaf depth 8 and one for type 0x41 at leaf depth 4. Record the expected component sizes alongside each witness.
