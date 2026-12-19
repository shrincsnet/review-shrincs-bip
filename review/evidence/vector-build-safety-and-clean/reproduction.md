# Reproduction — Make default build verify vector fingerprints and make clean remove generated CSVs

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `Makefile`
- `tools/gen_test_vectors.py`

## Cited source locations

- `tools/gen_test_vectors.py:8-16` (`write_file_fingerprint`) — FND-028964
- `tools/gen_test_vectors.py:8-16` (`write_file_fingerprint writes fpath + '.fp'`) — FND-029089
- `tools/gen_test_vectors.py:48-53` (`keygen.csv and fingerprint`) — FND-029089
- `tools/gen_test_vectors.py:196-201` (`signatures_valid.csv and fingerprint`) — FND-029089
- `vectors/keygen.csv.fp:1` (`checked-in keygen fingerprint`) — FND-029089
- `vectors/signatures_valid.csv.fp:1` (`checked-in signatures fingerprint`) — FND-029089

## Suggested fix for FND-028964

Make the default target verify fingerprints instead of rewriting them, or
fail with a clear message when regeneration changes a tracked fingerprint.
Keep rewriting behind an explicit regeneration target.

## Suggested fix for FND-029089

Remove `vectors/*.csv` in the `clean` target, or have the harness verify the CSV against its `.fp` before use. Removing the CSVs on clean makes the stale-file state impossible.
