# Reproduction — Document genesis records and key-index binding in state.md

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `bip-XXXX/docs/state-genesis-and-block-binding.md`

## Cited source locations

- `bip-XXXX/docs/state.md:27-35` (`Robust Storage`) — FND-375247
- `bip-XXXX/docs/state.md:149-176` (`Redundancy`) — FND-375247
- `bip-XXXX/docs/state.md:188-196` (`Compression`) — FND-375349

## Suggested fix for FND-375247

Add a short rule requiring wallets to commit an explicit authenticated counter-zero genesis record to all replicas before marking a new key ready to receive funds, and to fail closed to stateless signing when a previously initialized key is missing from a replica.

## Suggested fix for FND-375349

Require any standardized compressed counter block format to include the starting key index (and block size or version) inside the authenticated payload or associated data, and reject any block whose range does not match the requested key lookup.
