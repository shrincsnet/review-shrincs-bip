# Recorded evidence — Document that P2TR key-path and sibling 0xc0 leaves bypass post-quantum protection of a 0xc2 leaf

Question: Should the 0xc2 draft explicitly warn that a SHRINCS leaf under P2TR, or beside a 0xc0 Schnorr leaf, is still spendable by an ECDLP-capable adversary?

## FND-000009 — A 0xc2 SHRINCS leaf under P2TR leaves the output spendable through its secp256k1 key path

- Severity: **medium** · Reviews: 2
- Full record: [FND-000009](https://shrincs.review/findings/FND-000009/)

The 0xc2 draft permits SHRINCS leaves under P2TR and cites post-quantum security as a motive, but P2TR publishes an elliptic-curve output key that a key-path spend needs only a BIP 340 signature for. An ECDLP-capable adversary spends the output without the leaf. Neither pinned text says so.

## FND-000021 — A sibling 0xc0 leaf in the same tree is an ECDLP-forgeable spend path under any carrier, though 0xc2 calls coexistence safe

- Severity: **medium** · Reviews: 0
- Full record: [FND-000021](https://shrincs.review/findings/FND-000021/)

The 0xc2 draft says 0xc0 and 0xc2 leaves may safely coexist in one script tree, but its argument covers only signature replay. A 0xc0 Schnorr leaf beside a SHRINCS leaf can be spent by an ECDLP-capable adversary who knows that leaf, also under script-only output types. Neither pinned text says so.
