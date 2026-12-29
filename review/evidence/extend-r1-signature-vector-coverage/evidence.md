# Recorded evidence — Extend the R1 signature and keygen vectors to cover index widths, the last counter and WOTS-TW checksums

Question: Should the R1 vector generator add signatures with 2-7 byte leaf indexes, indexes above 22, the final UXMSS counter and 26 additional WOTS-TW messages so that incorrect implementations fail?

## FND-001349 — R1's six signature vectors never use a 2- to 7-byte leaf index or an index above 22, so wrong index decoders pass them

- Severity: **informational** · Reviews: 0
- Full record: [FND-001349](https://shrincs.review/findings/FND-001349/)

R1's six signature vectors use leaf indexes 1 and 22 at 1-byte widths and 1 at 8 bytes only. Seven verifier variants with wrong index widths, byte order or truncation pass all six rows. They reject 6 to 23 of 27 valid signatures at depths 8 to 64 that the reference accepts.

## FND-001971 — R1's published vectors pass a signer whose last UXMSS counter reuses the previous counter's one-time leaf

- Severity: **informational** · Reviews: 0
- Full record: [FND-001971](https://shrincs.review/findings/FND-001971/)

Answer to TASK-003097. No R1 vector signs a UXMSS key's last counter (counter = depth). A signer that maps it to the previous counter's leaf reuses a WOTS+C key yet reproduces both official fingerprints. Nine other mutants also pass, among them five keygen checks and two index widths.

## FND-006014 — The valid signature examples miss 285 swaps in a WOTS-TW checksum computed one byte at a time

- Severity: **informational** · Reviews: 0
- Full record: [FND-006014](https://shrincs.review/findings/FND-006014/)

The five WOTS-TW messages use 68 different byte values. Among these, 285 pairs give the same five checksums if their unequal contributions are exchanged. Exactly 26 more messages catch any two wrong contributions and exercise every possible digit at each index.

### What is happening

A port can compute the checksum by adding a fixed amount for each byte. For example, hexadecimal 03 contributes 27 and hexadecimal 78 contributes 15. The five messages contain each of these bytes equally often in every layer. Exchanging their contributions leaves every checksum unchanged. There are 285 such pairs among the byte values that occur.

### Why it matters

This is informational. A test can use both affected byte values and still miss two errors that cancel. I found no error in the reference implementation.
