# Recorded evidence — Add edge-case rows to the valid signature test vectors

Question: Should signatures_valid.csv add rows for SHA-256 padding boundaries, empty messages, leaf_depth 63/64, and rightmost XMSS parents so that common verifier and signer bugs are caught?

## FND-002790 — The six signature test vectors all sign "hello", so no hashed input needs an extra SHA-256 padding block

- Severity: **informational** · Reviews: 1
- Full record: [FND-002790](https://shrincs.review/findings/FND-002790/)

All six rows in signatures_valid.csv sign the 5-byte message hello with an empty context. No SHA-256 input in signing or verifying them is 55 to 63 bytes past a 64-byte multiple, or a multiple of 64. Three SHA-256 padding errors pass all six rows yet reject valid signatures at other message lengths.

### What is happening

SHA-256 adds padding whose size depends on the input length. When the input is 55 bytes past a multiple of 64, the
padding fits exactly; at 56 to 63 bytes past, it needs one more block; at an exact multiple of 64, it is a whole
block. These are the usual places where a hand-written SHA-256 goes wrong. With "hello" and an empty context, no
input hashed while signing or verifying the six rows lands on any of these lengths. I wrote three faulty SHA-256
versions, one per case. Each passes all six rows and reproduces the file byte for byte, but rejects valid signatures
on messages of other lengths, such as 44 to 53 bytes.

### Why it matters

Nothing is unsafe. The SHRINCSNET node and wallet use standard SHA-256 libraries, and Bitcoin's 32-byte messages
with an empty context never reach these lengths. A new port that writes its own SHA-256 can pass every published
row and still reject valid signatures, or produce invalid ones, for some message lengths. Severity: informational
(test coverage).

## FND-152667 — Signature vectors skip leaf_depth 64, passing verifiers with 64-bit shift wrap

- Severity: **informational** · Reviews: 3
- Full record: [FND-152667](https://shrincs.review/findings/FND-152667/)

The six official signature vectors in tools/gen_test_vectors.py skip leaf_depth 63 and 64 around FXMSS_INDEX_BITS. Verifiers with an off-by-one leaf_depth <= 64 check that overflows a 64-bit shift pass 6/6 official vectors yet reject valid UXMSS-255 signatures at state_ctr=63.

### What is happening

The six official signature vectors jump from `leaf_depth=5` to `leaf_depth=65`, omitting `leaf_depth=63` (`state_ctr=62`) and `leaf_depth=64` (`state_ctr=63`). Although `tests/integration/test_sign_verify.py` (line 260) explicitly tests `state_ctr=63`, `tools/gen_test_vectors.py` omits it. A verifier with an off-by-one `leaf_depth <= 64` check whose 64-bit shift wraps or truncates passes all six official vectors yet rejects valid depth-64 signatures.

### Why it matters

Cross-implementation verifiers in C, C++, Rust, or Go checking conformance against `vectors/signatures_valid.csv` miss a `leaf_depth <= 64` shift-overflow bug (undefined behavior in C/C++, or wrapping to `1` on x86-64 and Rust). Such verifiers pass every published vector while rejecting valid signatures at the 64th leaf of a depth-255 unbalanced key, causing interoperability splits.

## FND-176013 — No official vector or test signs an empty message on either stateful or stateless path

- Severity: **informational** · Reviews: 3
- Full record: [FND-176013](https://shrincs.review/findings/FND-176013/)

Answer to TASK-126837: no. Six official valid-signature rows all sign b"hello" with empty ctx; integration tests sign b"foobar!" or a 128-byte message; fuzz signs b"fuzz-me". No positive empty-message test exists on either path, so a signer rejecting zero-length messages passes all tests.

### What is happening

The six official valid-signature fixtures (`tools/gen_test_vectors.py` L71-167)
all set `message=b"hello"` and `ctx=b""` (L74-75, 90-91, 106-107, 122-123,
138-139, 154-155). The pinned tests add no empty case:
`tests/integration/test_sign_verify.py` uses `MESSAGE = b"foobar!"` (L17) and a
128-byte `LONG_MESSAGE` (L18-33); `tests/fuzz/test_fuzz.py` uses
`MESSAGE = b"fuzz-me"` (L17). All 26 `shrincs_sign` calls pass one of those
non-empty messages; the only call that can supply `b""` is a negative fuzz check
(`test_fuzz.py` L156-161) that expects `False`.

### Why it matters

This is a test-coverage gap at a permitted boundary. A signer or verifier that
rejects an empty message, or mishandles zero-length framing, passes every
official vector and all pinned tests. The reference handles the input correctly,
so the gap is in the published vectors and tests, not the code.

## FND-308174 — The valid signature vectors miss 14 of 18 cases at the rightmost XMSS parents

- Severity: **informational** · Reviews: 3
- Full record: [FND-308174](https://shrincs.review/findings/FND-308174/)

The five XMSS paths cover both child orders at every height. At the largest parent index for each height they cover only four of 18 cases. Adding leaf 511 still misses seven cases where the running node is on the left. Eight more paths cover all 18.

### What is happening

The five XMSS paths in signatures_valid.csv exercise both orders at every height. When the parent index is the largest allowed at that height, the paths exercise only four of the 18 possible combinations. At height one they never reach parent 255.

### Why it matters

A verifier could reject a sibling index equal to 511 by treating the last valid leaf as an exclusive bound. Leaf 510 needs that sibling. Leaf 511 uses sibling 510, so adding the last leaf alone would still miss this mistake.
