# Recorded evidence — Add atomic-update and integrity rules for compressed counter blocks in state.md

Question: Should docs/state.md require compressed UXMSS counter blocks to be updated atomically and to carry a length and integrity check, so that a torn write, truncation or bit flip cannot silently lower counters?

## FND-375356 — docs/state.md compression omits atomic copy-on-write update guidance

- Severity: **informational** · Reviews: 3
- Full record: [FND-375356](https://shrincs.review/findings/FND-375356/)

At SHRINCS/bips 7bfbd444, bip-XXXX/docs/state.md lines 188-196 recommend variable-length compression (Huffman/GZip) for blocks of UXMSS counters without specifying atomic copy-on-write or dual-slot updates when recompression expands a block.

### What is happening

The guide omits how to persist an updated compressed block atomically. Because variable-length encodings can grow when one counter changes, a new compressed block may not fit in the old space, yet the text never warns against in-place overwrites or specifies copy-on-write or dual-slot updates.

### Why it matters

A power loss or torn write while rewriting a multi-counter compressed block can corrupt or roll back every counter in that block at once, risking simultaneous stateful counter reuse across many UXMSS keys.

## FND-385343 — state.md counter compression sets no length or integrity rule; a cut or flipped block lowers many counters

- Severity: **informational** · Reviews: 3
- Full record: [FND-385343](https://shrincs.review/findings/FND-385343/)

docs/state.md L188-195 recommends Huffman/GZip blocks of state counters but requires no key count, end marker or integrity check. A block cut in half decodes silently to 1922 of 4096 counters; one flipped bit in a Huffman block lowers up to 103 of 256 counters.

### What is happening

The compression text gives no key count per block, no end-of-stream or padding rule, and no integrity check for local blocks. A cut block decodes silently (streaming zlib: 1922 of 4096 counters, 1247 used keys read as 0 when filled); Huffman zero-padding decodes as extra counter-0 entries; one bit flip in a 734-bit Huffman block lowers 1 to 103 counters, against at most 1 in a raw array.

### Why it matters

A lowered counter means a reused WOTS+C leaf, which can allow forgery. Compression multiplies the damage of a torn write or storage fault from one key to a whole block.
