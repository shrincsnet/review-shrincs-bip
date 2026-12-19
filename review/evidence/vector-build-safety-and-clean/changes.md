# Changes and sources — Make default build verify vector fingerprints and make clean remove generated CSVs

The default target regenerates vectors and overwrites tracked .fp files without comparison, so a byte-changing edit exits zero. Separately, make clean leaves ignored stale CSVs that no longer match the checked-out .fp files. Make the default target verify, keep rewriting behind an explicit regeneration target, and have clean delete the CSVs.

| File | Reason | Findings |
| --- | --- | --- |
| `tools/gen_test_vectors.py` | Generation can target any directory, and a new --check mode regenerates into a temp dir and fails with a clear message if a tracked fingerprint would change. | [FND-028964](https://shrincs.review/findings/FND-028964/) |
| `Makefile` | `make vectors` (and so `make all`) now only verifies fingerprints; rewriting them lives in `make vectors-regen`, and `make clean` removes the generated vectors/*.csv. | [FND-028964](https://shrincs.review/findings/FND-028964/) · [FND-029089](https://shrincs.review/findings/FND-029089/) |
| `tests/unit/test_vector_fingerprint_check.py` | Covers the fingerprint comparison for matching, changed and missing tracked fingerprints. | [FND-028964](https://shrincs.review/findings/FND-028964/) |