# Reproduction — Clarify node-position tuple order and state the baselines behind the BIP's computed metrics

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `SHRINCS.md`
- `impl/meta/__init__.py`

## Cited source locations

- `SHRINCS.md:2283-2303` (`custom shape: node position (height, index); leaf selection function is a bijection to leaf nodes in`) — FND-268018
- `SHRINCS.md:3092-3099` (`shrincs_sf_leaf_select computes the position (index, height); outputs listed index then height`) — FND-268018
- `impl/shrincs.py:1744-1785` (`shrincs_sf_leaf_select returns (index, height), prescribed shapes only`) — FND-268018
- `notes/000011-bitcoin-upgrade/scripts/shrincs/shrincs.py:488-495` (`note reimplementation returns height then index`) — FND-268018
- `tools/pydoc_insert.py:155-165` (`CONST substitution from impl.meta`) — FND-148210
- `impl/meta/__init__.py:25-95` (`Derived CONST performance and ratio definitions`) — FND-148210
- `bip-XXXX.md:101-179` (`Performance tables populated from stripped impl/meta`) — FND-148210

## Suggested fix for FND-268018

State the return order of a custom shape leaf selection function explicitly,
and either rename one of the two tuples or add a sentence saying the word
position is height first for node positions and index first only as the
return of the named function.

## Suggested fix for FND-148210

State the comparison baselines (ML-DSA-44 and SLH-DSA-SHA2-128s sizes and parameters), the compression-counting assumptions (midstate caching and message length), and the 200-year block assumptions in footnotes or a brief appendix of the BIP draft.
