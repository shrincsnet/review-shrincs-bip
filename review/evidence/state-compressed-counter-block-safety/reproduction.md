# Reproduction — Add atomic-update and integrity rules for compressed counter blocks in state.md

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `bip-XXXX/docs/state-compressed-blocks.md`
- `tests/unit/test_state_compressed_blocks_doc.py`

## Cited source locations

- `bip-XXXX/docs/state.md:188-196` (`Compression`) — FND-375356
- `bip-XXXX/docs/state.md:188-195` (`Compression`) — FND-385343

## Suggested fix for FND-375356

Add a note requiring compressed counter blocks to be updated atomically via copy-on-write or dual alternating slots (committing and verifying the new block before retiring the old slot) rather than overwriting in place.

## Suggested fix for FND-385343

Require each compressed block to carry its key count and start index, to be fully decoded to that count with end-of-stream checked, and to be covered by a checksum or MAC on every medium; fail closed (stateless path) otherwise.
