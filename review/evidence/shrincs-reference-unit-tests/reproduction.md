# Reproduction — Add unit tests pinning xmss_node tree_address and fors_sign index mapping

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_stateless_internal_mapping.py`

## Cited source locations

- `impl/shrincs.py:1002-1042` — FND-357111
- `impl/shrincs.py:1084-1125` — FND-357111
- `impl/shrincs.py:1713-1730` — FND-357111
- `bip-XXXX.md:1925-1967` — FND-357111
- `tools/gen_test_vectors.py:1-209` — FND-357111
- `vectors/keygen.csv.fp:1-1` — FND-357111
- `vectors/signatures_valid.csv.fp:1-1` — FND-357111
- `impl/shrincs.py:1462-1500` — FND-357129
- `impl/shrincs.py:63-96` — FND-357129
- `impl/shrincs.py:1502-1553` — FND-357129
- `impl/shrincs.py:102-105` — FND-357129
- `SHRINCS.md:2653-2696` — FND-357129
- `SHRINCS.md:2528-2531` — FND-357129
- `SHRINCS.md:1904-1907` — FND-357129
- `tools/gen_test_vectors.py:169-201` — FND-357129
- `vectors/signatures_valid.csv.fp:1-1` — FND-357129

## Suggested fix for FND-357111

Add a unit test calling xmss_node with a nonzero tree_address at heights 0 and 1 and comparing the result with explicitly built addresses, or fix expected node and signature bytes. Also assert one stateless signature's stored bytes rather than only re-verifying it.

## Suggested fix for FND-357129

Add a deterministic test with one fixed 17-byte message_digest that asserts the ten expected index_set or forest-wide tree_index values, or the resulting signature bytes, or factor the mapping into a named helper and test it against an independent calculation.
