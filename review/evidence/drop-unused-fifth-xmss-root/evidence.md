# Recorded evidence — Stop the stateless signer from recovering an unused fifth XMSS root

Question: Should the reference hypertree signer skip the final-layer root recovery, since no later layer signs that root?

## FND-028041 — The stateless signer computes and discards a fifth XMSS root absent from the signing cost model

- Severity: **informational** · Reviews: 3
- Full record: [FND-028041](https://shrincs.review/findings/FND-028041/)

The reference hypertree signer recovers five XMSS roots although only four feed subsequent signatures. The unused final recovery costs at least 55 hash invocations and is absent from the specification's signing cost calculator.

### What is happening

The signer also recovers the root of the fifth layer. It immediately returns the assembled signature without reading that root or comparing it with the public key.

### Why it matters

Every stateless signature incurs at least 55 unnecessary hash invocations. The published calculation omits that work. The signature itself is unaffected.
