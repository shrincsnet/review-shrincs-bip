# Recorded evidence — Align the security analysis H_grind definition with the specified 116-byte input

Question: Should SHRINCS-Security-Analysis.pdf be updated to define H_grind with 8 zero bytes (116 bytes, len=928, W_12) as the normative spec does, instead of 4 zero bytes (112 bytes)?

## FND-017745 — SHRINCS-Security-Analysis.pdf specifies and proves 112-byte H_grind (0^4) instead of R1's 116-byte zeros(8)

- Severity: **medium** · Reviews: 3
- Full record: [FND-017745](https://shrincs.review/findings/FND-017745/)

SHRINCS-Security-Analysis.pdf (pp. 7-8, 12, 109, Fig. 11) defines H_grind with 4 zero bytes (112 B, len=896, W_11) and proves Lemma 4.3 domain separation for that function, whereas normative SHRINCS.md (L1011-1016) uses zeros(8) (116 B, len=928, W_12).

### What is happening

The security analysis specifies and proves domain separation (`Lemma 4.3` and `Figure 11`) for a different `H_grind` function than the normative specification (`0^4` vs `zeros(8)`), reflecting an older pre-R0 draft. Because the SHA-256 block-2 layout, zero-fill (`0^7` vs `0^3`), length trailer (`896` vs `928` bits), and counter word (`W_11` vs `W_12`) all differ, `Lemma 4.3` does not literally cover the normative `H_grind`.

### Why it matters

First, `Lemma 4.3` and `Theorems 4.1–4.2` prove domain separation for a non-normative function (though 116 bytes remains disjoint from the other padded-seed lengths `{102, 118, 246, 598, 646}`). Second, any implementation built from `SHRINCS-Security-Analysis.pdf` fails to verify 100% of normative stateful signatures.
