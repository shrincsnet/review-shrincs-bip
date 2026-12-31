# Changes and sources — Add Wayscript test vectors for mixed-input annex hashing and same-length signature splits

The current vectors would pass a writer that appends non-P2MR input bytes at the end of the annex hash. They would also pass a parser that infers the split from the 661-byte length alone. Add two targeted vector sets that fail both implementations.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_wayscript_annex_and_offsets.py` | Pins sha_annexes for a P2TR input mixed with a P2MR input carrying annex 50 in both orders, so appending zero bytes at the end is caught. | [FND-361602](https://shrincs.review/findings/FND-361602/) |
| `tests/unit/test_wayscript_annex_and_offsets.py` | Checks two 661-byte signatures (type 0x40 at depth 8, type 0x41 at depth 4) with different SHRINCS offsets and component sizes, so a size-only split is caught. | [FND-371812](https://shrincs.review/findings/FND-371812/) |