# Reproduction — Document or normalize CSV line endings for vector fingerprints

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tools/gen_test_vectors.py`
- `vectors/README.md`

## Cited source locations

- `tools/gen_test_vectors.py:8-16` (`write_file_fingerprint`) — FND-148216
- `tools/gen_test_vectors.py:48-53` (`generate_keygen_vectors`) — FND-148216
- `tools/gen_test_vectors.py:196-201` (`generate_signatures_valid_test_vectors`) — FND-148216
- `vectors/keygen.csv.fp:1-1` (`keygen.csv.fp`) — FND-148216
- `vectors/signatures_valid.csv.fp:1-1` (`signatures_valid.csv.fp`) — FND-148216

## Suggested fix for FND-148216

Either pass an explicit `lineterminator` parameter (such as `'
'`) to `csv.writer` and refresh the two fingerprint files, or document the required CRLF line endings alongside the CSV column encodings in a vectors README and generator docstring.
