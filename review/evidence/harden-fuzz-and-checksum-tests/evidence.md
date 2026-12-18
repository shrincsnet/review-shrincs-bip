# Recorded evidence — Harden the fuzz harness and add exhaustive WOTS-TW checksum tests

Question: Should the fuzz tooling reject or correctly encode out-of-range seeds and iteration counts, and should the tests cover every WOTS-TW checksum value against an independent oracle?

## FND-006477 — shrincs-bip fuzz_case.py crashes on negative or >64-bit SHRINCS_FUZZ_SEED and passes 0 cases on iters <= 0

- Severity: **informational** · Reviews: 3
- Full record: [FND-006477](https://shrincs.review/findings/FND-006477/)

In SHRINCS/shrincs-bip, tests/fuzz/fuzz_case.py parses SHRINCS_FUZZ_SEED as an unbounded int and calls base.to_bytes(8, 'big') (crashing on negative or >64-bit seeds) and runs 0 cases with exit 0 when SHRINCS_FUZZ_ITERS <= 0; tools/pre-commit also checks unstaged working files instead of index.

### What is happening

This finding concerns test and hook utilities in `SHRINCS/shrincs-bip`, not the cryptographic specification. First, `fuzz_case.py` parses `SHRINCS_FUZZ_SEED` as an unbounded Python `int` (line 28) and passes it directly to `derive_seed` (line 32), which calls 8-byte unsigned `to_bytes(8, "big")`—crashing every fuzz test with `OverflowError` whenever `SHRINCS_FUZZ_SEED` is negative or `>= 2^64` (such as a 128-bit or 256-bit hex seed). Second, `FUZZ_ITERS` (line 29) has no `>= 1` check, so `SHRINCS_FUZZ_ITERS=0` (or negative) produces an empty loop (`range(cases * FUZZ_ITERS)`, line 57) and exits `0` after running zero cases. Third, `tools/pre-commit` compares working-tree `SHRINCS.md` and `impl/` on disk rather than the staged Git index (and omits `tools/__pycache__` on line 9).

### Why it matters

Low severity. Default `make check` runs (`0x5eed`, `1` iteration) succeed and reference verification is unaffected. However, supplying a 128/256-bit CI fuzz seed crashes all fuzz tests, `SHRINCS_FUZZ_ITERS=0` silently disables fuzzing, and `tools/pre-commit` can pass a stale staged `SHRINCS.md`.

## FND-088172 — Shipped reference tests do not exhaustively check either WOTS-TW checksum implementation

- Severity: **informational** · Reviews: 3
- Full record: [FND-088172](https://shrincs.review/findings/FND-088172/)

At the pinned reference commit, the two WOTS-TW checksum implementations lack an independent oracle test. No test imports the alternative implementation, the direct one is exercised only through round-trip signing, and no test enumerates all 481 checksum values or asserts fixed checksum digits.

### What is happening

None of the shipped tests compares either implementation with an independent oracle over all 481 values. No test imports or calls the alternative function, which has no callers in the repository. The direct function is used only by signing and verification, which the integration and fuzz suites exercise with the same implementation and no fixed checksum expectations. The unit tests cover annotations, conversions, addresses, leaf selection and bit unpacking, not the checksum map. The valid-signature generator and fingerprints are not independent expected outputs.

### Why it matters

The implementations are checked only against themselves on the few messages reached by round-trip tests and a small generated-signature sample. A typo in one checksum digit, or a divergence between the two encodings, could pass. The full 481-value domain is not verified against an oracle, and one implementation is never exercised by any test. No shipped signature or key value is shown wrong.
