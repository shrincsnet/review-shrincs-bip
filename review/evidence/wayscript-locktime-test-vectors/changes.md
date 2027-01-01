# Changes and sources — Add nLockTime boundary test vectors for the 0x82 signature message

All eight required Wayscript test scenarios currently use nLockTime zero. An implementation that always writes four zero bytes into the 0x82 message would pass them all. The spec should require two expected messages or hashes for the same input under 0x82, differing only in nLockTime, so the locktime serialization is actually exercised.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_wayscript_locktime_boundary.py` | Adds a test showing that nLockTime 499999999 and 500000000 encode to distinct 4-byte fields, so an always-zero encoding would be caught; the matching spec edit in bip-wayscript.md is still to do. | [FND-361357](https://shrincs.review/findings/FND-361357/) |