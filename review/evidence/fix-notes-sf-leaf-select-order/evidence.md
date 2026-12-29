# Recorded evidence — Fix argument order and None handling in the notes' shrincs_sf_leaf_select

Question: Should shrincs_sf_leaf_select in the notes' Python SHRINCS module return (index, height) and None for empty state, as in the SHRINCS 0.2.0 reference?

## FND-270295 — Notes' Python shrincs_sf_leaf_select swaps (height, index) vs spec (index, height) and crashes on None

- Severity: **low** · Reviews: 3
- Full record: [FND-270295](https://shrincs.review/findings/FND-270295/)

In notes/000011-bitcoin-upgrade/scripts/shrincs/shrincs.py, shrincs_sf_leaf_select (lines 488-495) returns (height, index) instead of SHRINCS 0.2.0's (index, height) and raises TypeError on state=None instead of returning None, breaking reference.py's SHRINCS_BIP drop-in contract.

### What is happening

This is in the notes' Python code (`scripts/shrincs/shrincs.py`, lines 488–495), not the specification. First, `shrincs_sf_leaf_select` returns `(height, index)` instead of `(index, height)` on every valid counter across balanced and unbalanced trees. Second, it omits `if state is None: return None` before comparing `state < 2**depth` (line 492) and `state < depth` (line 493), so passing `None` raises `TypeError`.

### Why it matters

Low severity. `shrincs_sign` (lines 505–510) checks `state is None` beforehand and unpacks `height, index = leaf` in matching order, and `lean/tools/sign.py` imports `shrincs.py` directly, so no published vector, signature, or Lean proof changes. Direct callers switching `SHRINCS_BIP` get swapped coordinates and crash on `None`.
