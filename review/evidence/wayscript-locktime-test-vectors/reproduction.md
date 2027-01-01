# Reproduction — Add nLockTime boundary test vectors for the 0x82 signature message

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_wayscript_locktime_boundary.py`

## Cited source locations

- `bip-wayscript.md:297-313` — FND-361357
- `bip-wayscript.md:225-282` — FND-361357
- `bip-wayscript.md:169-194` — FND-361357
- `bip-wayscript.md:110-131` — FND-361357
- `bip-0341.mediawiki:99-119` — FND-361357
- `bip-waystone.md:65-82` — FND-361357
- `bip-waystone.md:136-146` — FND-361357
- `src/script/interpreter.cpp:1637-1649` — FND-361357
- `src/script/interpreter.cpp:1628-1640` — FND-361357
- `src/script/interpreter.cpp:1931-1963` — FND-361357
- `src/script/script.h:53` — FND-361357
- `impl/shrincs.py:1884-1889` — FND-361357
- `include/shrincs.h:60-77` — FND-361357

## Suggested fix for FND-361357

Require two expected signature messages for the same input under 0x82, with nLockTime set to 499999999 and 500000000. Use a script with just a public key and OP_CHECKSIG so the comparison isolates the signed bytes.
