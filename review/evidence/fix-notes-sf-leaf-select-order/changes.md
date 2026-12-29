# Changes and sources — Fix argument order and None handling in the notes' shrincs_sf_leaf_select

The notes' shrincs_sf_leaf_select returns (height, index) rather than (index, height) and raises TypeError when state is None instead of returning None. This breaks the drop-in contract that reference.py expects. The fix aligns the function with impl/shrincs.py and updates its callers.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_sf_leaf_select_contract.py` | Adds a small guard that the reference shrincs_sf_leaf_select keeps its (structure, state) signature, which the notes' copy is meant to match. | [FND-270295](https://shrincs.review/findings/FND-270295/) |