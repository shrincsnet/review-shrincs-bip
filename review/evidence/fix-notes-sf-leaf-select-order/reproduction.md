# Reproduction — Fix argument order and None handling in the notes' shrincs_sf_leaf_select

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_sf_leaf_select_contract.py`

## Cited source locations

- `notes/000011-bitcoin-upgrade/scripts/shrincs/shrincs.py:1-15` (`Module docstring drop-in compatibility statement with specification reference code`) — FND-270295
- `notes/000011-bitcoin-upgrade/scripts/shrincs/shrincs.py:488-520` (`shrincs_sf_leaf_select returning (height, index) without None guard and shrincs_sign`) — FND-270295
- `notes/000011-bitcoin-upgrade/scripts/shrincs/reference.py:12-26` (`source() and load() switching between SHRINCS_BIP/impl/shrincs.py and scripts/shrincs/shrincs.py`) — FND-270295
- `notes/000011-bitcoin-upgrade/lean/tools/sign.py:20-43` (`sign.py unpacking height, index = shrincs.shrincs_sf_leaf_select(structure, state)`) — FND-270295
- `notes/000011-bitcoin-upgrade/SOUNDNESS.md:163-166` (`Implementations section documenting only used-up stateful tree refusal in shrincs.py`) — FND-270295
- `bip-XXXX.md:3090-3136` (`Normative shrincs_sf_leaf_select(sf_structure, state_ctr: Optional[UInt64]) -> Optional[tuple[UInt64`) — FND-270295
- `impl/shrincs.py:1744-1786` (`Reference shrincs_sf_leaf_select returning (index, height) and None on state_ctr is None`) — FND-270295

## Suggested fix for FND-270295

In `scripts/shrincs/shrincs.py` (lines 488–510), return `None` when `state is None`, return `(index, height)` to match `impl/shrincs.py`, and unpack `index, height = leaf` in `shrincs_sign` and `lean/tools/sign.py`.
