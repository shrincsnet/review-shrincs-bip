# Recorded evidence — Add Wayscript test vectors for mixed-input annex hashing and same-length signature splits

Question: Should the Wayscript test vectors require cases that catch an implementation which orders inputs wrongly for annex hashing, or which chooses the SHRINCS/secp256k1 split from signature size alone?

## FND-361602 — Wayscript test vectors do not require a non-P2MR input before a P2MR input with an annex

- Severity: **informational** · Reviews: 2
- Full record: [FND-361602](https://shrincs.review/findings/FND-361602/)

The Wayscript tests can put all P2MR inputs first. A writer that appends the other inputs' zero bytes at the end would pass those examples. Put a P2TR input before a P2MR input with annex 50 and check that sha_annexes hashes 00 01 50.

### What is happening

This gap concerns the Wayscript proposal for Bitcoin and lies outside SHRINCS itself. Lines 306-313 allow every mixed transaction to put all P2MR inputs first. Even the check for a P2TR witness ending in an element starting with `0x50` allows that order.

### Why it matters

A writer could serialize P2MR inputs first and append one zero per remaining input. It would pass such a suite but compute the wrong hash when a P2TR input precedes a P2MR input with an annex.

## FND-371812 — Wayscript test cases omit equal-length signatures with different SHRINCS offsets

- Severity: **informational** · Reviews: 3
- Full record: [FND-371812](https://shrincs.review/findings/FND-371812/)

A 661-byte signature can contain 660 bytes of SHRINCS or 64 bytes of secp256k1 followed by 596 bytes of SHRINCS, plus one hash type byte either way. The required Wayscript tests can miss a parser that selects the split from size alone.

### What is happening

This is a Wayscript test coverage gap. Lines 301-313 require failures for components in the wrong order. They never require successful checks with the same signature size but different starting positions for SHRINCS.

### Why it matters

A verifier that always treats a 661-byte signature as SHRINCS followed by a hash type can pass the listed cases. It would reject a valid signature of that size for type 0x41, where the first 64 bytes belong to secp256k1.
