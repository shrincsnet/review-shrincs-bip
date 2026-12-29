# Changes and sources — Document that P2TR key-path and sibling 0xc0 leaves bypass post-quantum protection of a 0xc2 leaf

The 0xc2 draft cites post-quantum security as a motive and says 0xc0 and 0xc2 leaves coexist safely. That argument covers only signature replay. The P2TR key path, and any known 0xc0 leaf in the same tree, remain forgeable by an adversary who can solve ECDLP. The PR adds the missing security notes and softens the coexistence wording.

| File | Reason | Findings |
| --- | --- | --- |
| `SHRINCS.md` | Documents that a P2TR key path or a sibling Schnorr leaf lets an elliptic-curve-capable adversary bypass a SHRINCS leaf, and recommends an unspendable internal key or a non-P2TR carrier. | [FND-000009](https://shrincs.review/findings/FND-000009/) · [FND-000021](https://shrincs.review/findings/FND-000021/) |