# Changes and sources — Harden the fuzz harness and add exhaustive WOTS-TW checksum tests

The fuzz harness crashes on negative or over-64-bit seeds and passes silently with zero cases when iterations are 0 or fewer. The pre-commit hook also checks the working tree instead of the staged index. Neither WOTS-TW checksum implementation is checked exhaustively against an independent oracle. This PR fixes the tooling and adds the missing tests.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/fuzz/fuzz_case.py` | Reject out-of-range seeds with a clear error and refuse iteration counts below 1 so a fuzz run can never silently execute zero cases. | [FND-006477](https://shrincs.review/findings/FND-006477/) |
| `tests/unit/test_wots_tw_checksum.py` | Add an exhaustive test of all 481 checksum values against an independent base-16 oracle for both message-to-index implementations, including the boundary sums 0 and 480. | [FND-088172](https://shrincs.review/findings/FND-088172/) |