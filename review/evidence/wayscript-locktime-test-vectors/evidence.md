# Recorded evidence — Add nLockTime boundary test vectors for the 0x82 signature message

Question: Should the Wayscript test vector requirements include two 0x82 signature messages that differ only in nLockTime (499999999 vs 500000000), so an implementation that hardcodes four zero bytes fails?

## FND-361357 — Wayscript vector list omits a change of nLockTime under 0x82

- Severity: **informational** · Reviews: 3
- Full record: [FND-361357](https://shrincs.review/findings/FND-361357/)

Wayscript requires eight test scenarios. All can use nLockTime zero, so a writer that always puts four zero bytes in the 0x82 message can pass them. Changing only nLockTime from 499999999 to 500000000 gives two distinct expected hashes.

### What is happening

This concerns Wayscript, separate from SHRINCS itself. Every listed case can use a lock time of zero. None requires the message for SIGHASH_NONE with SIGHASH_ANYONECANPAY (0x82) to change when only nLockTime changes.

### Why it matters

A writer that always puts four zero bytes there would give the expected result for every such example. A script that checks the lock time could also fail before checking the signature, hiding which check rejected a changed transaction.
