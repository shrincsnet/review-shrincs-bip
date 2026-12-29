# Changes and sources — Add verify.csv rows that change only the stateful indicator byte

No invalid row changes the stateful indicator while keeping signature length. A verifier that derives leaf height from length instead of the indicator passes all 156 existing rows. Adding retagged rows (0x00, 0x02, 0xfd) closes that gap.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_stateful_indicator_retag.py` | Documents and tests that changing only the indicator byte of a 548-byte stateful signature must be rejected, unlike a length-only verifier. | [FND-206702](https://shrincs.review/findings/FND-206702/) |