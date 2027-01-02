# Compressed counter blocks: integrity and atomic updates

This note supplements the compression guidance in `state.md`. Variable-length
encodings (for example Huffman or GZip) of blocks of UXMSS counters are only
safe if a damaged or half-written block can never be read back as lower
counters. Lower counters would allow a one-time key to be reused.

## Block format requirements

- Each compressed block MUST store its starting key index and its key count.
- A decoder MUST decode exactly that many counters and MUST verify that the
  end of the compressed stream is reached with no trailing data other than
  defined padding. Any mismatch is an error.
- Padding bits MUST NOT be decodable as extra counters. A truncated block MUST
  NOT decode silently to fewer counters.
- Each compressed block MUST be covered by a checksum or MAC, on every storage
  medium. A single flipped bit in a compressed block can change many decoded
  counters, unlike a raw array where it changes at most one.

## Fail closed

If decoding fails, the key count or end-of-stream check fails, or the checksum
or MAC does not verify, the signer MUST NOT use the stateful path. It MUST fall
back to the stateless path.

## Atomic updates

Recompressing a block after a counter change can make it larger, so the new
block may not fit in the space of the old one. Therefore:

- Compressed blocks MUST be updated atomically, using either copy-on-write or
  two alternating slots.
- The new block MUST be fully written, committed and verified (length and
  checksum or MAC) before the old block or slot is retired.
- Overwriting a compressed block in place is NOT allowed, in particular when
  recompression grows the block.
