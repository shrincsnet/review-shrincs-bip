# Recorded evidence — Add missing input validation to the notes' Python and C++ reference tools

Question: Should the notes' SLH-DSA and SHRINCS Python helpers and the frontier counter reject inputs that the BIP forbids (256-byte ctx, invalid FXMSS shape or depth, oversized WOTS+C sets)?

## FND-223233 — Notes' Python SLH-DSA helpers accept 256-byte contexts and encode 0x0100

- Severity: **low** · Reviews: 3
- Full record: [FND-223233](https://shrincs.review/findings/FND-223233/)

The specification caps ctx at 255 bytes and verify.c rejects ctx.n > 255 before its masked put. The notes' Python slh_dsa_sign and slh_dsa_verify omit the checks their shrincs_sign and shrincs_verify siblings make, so a direct 256-byte call signs and verifies with header 0x0100.

### What is happening

This is about the notes' Python implementation, not the scheme. In shrincs.py, slh_dsa_sign (lines 362-369) and slh_dsa_verify (lines 372-378) omit the len(ctx) > 255 check made by their siblings. Because encode_message (lines 85-87) writes a two-byte length, a direct call with a 256-byte context succeeds and encodes 0x0100; the signature verifies, whereas the reference implementation writes one length byte and fails.

### Why it matters

The wrappers guard the bound before calling these helpers, and no checked-in script or vector passes a 256-byte context directly. A caller treating the helpers as standalone algorithms can still sign and verify under a header conforming verifiers reject.

## FND-236987 — Notes' Python shrincs_sign and shrincs_sf_leaf_select omit FXMSS structure validation

- Severity: **low** · Reviews: 3
- Full record: [FND-236987](https://shrincs.review/findings/FND-236987/)

In scripts/shrincs/shrincs.py, shrincs_sign and shrincs_sf_leaf_select omit the shape and depth checks that shrincs_keygen and the BIP require, emitting 531-byte 0xff signatures on depth zero, splitting layouts on shape >= 2, and raising OverflowError on balanced depth 65.

### What is happening

The note's Python signing function and leaf selector omit all three structure checks. With depth zero, stateful signing succeeds and returns a short signature starting with the stateless mode marker byte that verification rejects. With an unknown shape, leaf selection uses the unbalanced layout while tree hashing uses the balanced layout, so signing succeeds inconsistently. With a balanced depth above sixty-four, stateless signing succeeds and large counters trigger an unhandled integer conversion overflow.

### Why it matters

Keys created by the local key generator already satisfy the rules, so no published vector or generated key breaks unforgeability or secrecy. Any caller passing an externally supplied or corrupted serialized secret key directly to the signing function observes non-conforming signatures or crashes.

## FND-235409 — The frontier counting tool's encode shifts by a negative count for WOTS+C sets past 128 chain bits

- Severity: **low** · Reviews: 3
- Full record: [FND-235409](https://shrincs.review/findings/FND-235409/)

For a WOTS+C set with chain_count * lg(chain_bits) above 128, encode computes 1u << (128 - n*LOGW) with a negative count — undefined behavior — and its digit loop reads one word past its buffer. The tool asserts only L <= 72; the searcher excludes such sets, so only hand-typed arguments reach it.

### What is happening

When the digits cover more than 128 bits — possible whenever the product of
chain count and log2(chain size) exceeds the digest length — that shift count
goes negative, which is undefined behavior. The digit loop then also reads
one word past its five-word buffer. The startup check caps the chain count
alone, not the product.

### Why it matters

Every parameter set the searcher can print stays within the envelope, and the
specified set sits exactly on the boundary, so no generated workload reaches
the defect. But the specification's general formulas contemplate larger
products, and a hand-typed parameter set produces silently wrong results
rather than a rejection — a trap for anyone extending parameter exploration.
