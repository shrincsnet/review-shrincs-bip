# Genesis Records and Block Binding for Signer State

This note supplements the replication and compression guidance in `state.md`.

## Genesis record for new keys

When a wallet creates a new key, a crash part-way through initialization can leave some replicas with a counter record and others with nothing. Without an explicit starting record, a key that was never used looks the same as a key whose record was wiped from a replica.

- Before a new key is marked ready to receive funds, the wallet MUST write an explicit genesis record to every replica. The record is the key identifier plus counter value 0, and it is authenticated in the same way as every other counter record.
- The wallet MUST NOT show the key as ready until every replica has acknowledged the genesis write.
- Reading the highest authentic counter across replicas is unchanged. The genesis record is simply the lowest authentic value.

## Missing records fail closed

If a key was previously initialized but a replica has no record for it, the wallet MUST NOT treat the missing record as counter zero. It should fall back to stateless signing, or require recovery, until the replica is repaired from an authentic record.

## Key-index binding for compressed counter blocks

If counters are compressed into blocks (for example with Huffman coding or GZip) and the format is standardized across wallets, the format must guard against a valid block being returned for the wrong keys.

- Each block MUST include its starting key (derivation) index and its block size or format version inside the authenticated payload, or in the associated data of the authentication.
- When reading, a wallet MUST reject any block whose index range does not cover the key being looked up, and MUST treat it as a missing record (see above), not as counter zero.

These rules are documentation only. They do not change any test vectors or code.
