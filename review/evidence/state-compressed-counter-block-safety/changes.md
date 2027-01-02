# Changes and sources — Add atomic-update and integrity rules for compressed counter blocks in state.md

The compression section (lines ~188-196) recommends Huffman/GZip for blocks of counters but says nothing about how to rewrite a block when recompression changes its size, or how to detect a truncated or corrupted block. The PR adds a short normative-style note covering both points. Without it, a cut block can decode silently to fewer counters (e.g. 1922 of 4096), and a flipped bit can lower many counters, which risks one-time-key reuse.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-XXXX/docs/state-compressed-blocks.md` | Documents required start index, key count, end-of-stream check, checksum or MAC, fail-closed behavior and atomic copy-on-write or dual-slot updates for compressed counter blocks. | [FND-375356](https://shrincs.review/findings/FND-375356/) · [FND-385343](https://shrincs.review/findings/FND-385343/) |
| `tests/unit/test_state_compressed_blocks_doc.py` | Checks that the new guidance keeps each required rule so they cannot be dropped silently. | [FND-375356](https://shrincs.review/findings/FND-375356/) · [FND-385343](https://shrincs.review/findings/FND-385343/) |