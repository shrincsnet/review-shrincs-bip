# Recorded evidence — Document genesis records and key-index binding in state.md

Question: Should docs/state.md require an authenticated counter-zero genesis record and key-index binding for compressed counter blocks, so wallets can tell an unused key from a wiped replica and detect swapped blocks?

## FND-375247 — docs/state.md omits genesis record guidance for partial init crashes

- Severity: **informational** · Reviews: 2
- Full record: [FND-375247](https://shrincs.review/findings/FND-375247/)

At SHRINCS/bips 7bfbd444, bip-XXXX/docs/state.md advises replicating counters across unsafe backends (L34, L153-175) and taking the highest authentic counter, but never defines a genesis record or explains how to separate unused keys from wiped replicas after a crash.

### What is happening

The guide never explains how to handle a crash while initializing a brand-new key across replicated backends. It never requires writing an explicit authenticated starting record to every replica before first use, nor does it tell readers how to separate a genuinely unused key from a missing or wiped replica.

### Why it matters

If a wallet treats a missing entry as counter zero, a partial crash during setup or a wiped replica looks identical to a fresh unused key. Under unsafe replicated backends, failing to mark a key as initialized across all replicas before handing out its address weakens the redundancy check before the very first spend.

## FND-375349 — docs/state.md compression omits key-index binding against block swaps

- Severity: **informational** · Reviews: 2
- Full record: [FND-375349](https://shrincs.review/findings/FND-375349/)

At SHRINCS/bips 7bfbd444, bip-XXXX/docs/state.md lines 188-196 propose compressing blocks of UXMSS state counters (Huffman/GZip) and standardizing the format across wallets, but omit authenticated binding of a starting key/derivation index to each block.

### What is happening

The section never specifies any block indexing or domain binding. It does not require a compressed block to record and authenticate its starting key identifier, derivation range, or wallet context.

### Why it matters

If a wallet stores multiple compressed blocks without binding each block to its key index range, swapping two genuine blocks maps low counters from an unused range onto active keys. That would silently cause immediate stateful counter reuse and signature forgery on the active keys.
