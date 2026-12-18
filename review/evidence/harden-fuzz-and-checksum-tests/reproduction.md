# Reproduction — Harden the fuzz harness and add exhaustive WOTS-TW checksum tests

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/fuzz/fuzz_case.py`

## Cited source locations

- `impl/shrincs.py:1-38` (`Reference module imported by tests/fuzz/fuzz_case.py and templated by tools/pre-commit`) — FND-006477
- `impl/shrincs.py:686-719` (`wots_tw_message_to_indexes and wots_tw_message_to_indexes_alt`) — FND-088172
- `tools/gen_test_vectors.py:55-201` (`signature valid-vector inputs and generator`) — FND-088172
- `vectors/signatures_valid.csv.fp:1-1` (`SHA-256 fingerprint only, not checksum expected values`) — FND-088172

## Suggested fix for FND-006477

Encode `base` in `derive_seed` via UTF-8 decimal/hex bytes (or reject out-of-range seeds explicitly), raise `ValueError` if `FUZZ_ITERS < 1`, and have `tools/pre-commit` export the staged Git index to a temporary directory (and clear `tools/__pycache__` or pass `python3 -B`).

## Suggested fix for FND-088172

Add a unit test that computes an independent expected three-digit encoding for every checksum value zero through 480, and asserts both message-to-index implementations match it for messages realising those values, including the boundary sums zero and 480 and all carry positions.
