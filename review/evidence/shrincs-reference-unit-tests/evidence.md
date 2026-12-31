# Recorded evidence — Add unit tests pinning xmss_node tree_address and fors_sign index mapping

Question: Should the reference implementation have tests that fix xmss_node's tree_address use and fors_sign's digest-to-leaf-index mapping, so that changing either does not still pass?

## FND-357111 — xmss_node tree_address words are untested: ignoring them passes all 56 tests

- Severity: **informational** · Reviews: 3
- Full record: [FND-357111](https://shrincs.review/findings/FND-357111/)

No test calls xmss_node or fixes its tree_address words. Replacing tree_address with 0 at impl/shrincs.py line 1032 or 1041 passes all 56 tests while changing stateless signature bytes; the committed vector files are only uncompared SHA-256 fingerprints.

### What is happening

This concerns the reference implementation's test suite, not the scheme. No test calls xmss_node or fixes its tree_address words; the only address assertion (tests/unit/test_addresses.py lines 82-87) serializes a hand-built XmssTree with arbitrary constants. Key generation calls xmss_node only for layer 4 and tree_address 0 (line 1725). Lower-layer siblings are opaque, and replacing tree_address with 0 at line 1032 or 1041 passes all 56 tests while changing stateless signatures.

### Why it matters

The BIP text requires the address to depend on layer and tree_address. Ignoring tree_address changes a specified computed value: a fixed signature's SHA-256 changes (91bb2a01... to b6a8dbb1...) at line 1041 while every test passes. An implementation whose xmss_node drops tree_address passes the suite and disagrees with the reference on signature bytes.

## FND-357129 — No test pins fors_sign's digest-to-leaf-index mapping with a known digest

- Severity: **informational** · Reviews: 2
- Full record: [FND-357129](https://shrincs.review/findings/FND-357129/)

At commit aba7b302 no test asserts the ten 13-bit indices or forest-wide leaf indices that fors_sign derives from a message digest. base_2b is tested directly and signing tests only round-trip; a width change in both signer and verifier passes all 56 tests.

### What is happening

No test pins this mapping. No test calls fors_sign directly or asserts its ten indices. The base_2b unit and fuzz tests call base_2b directly with their own arguments, so they miss a wrong width or offset chosen at the FORS call sites. Integration and fuzz signing tests only check that signing and verification agree with the same mapping; the test-vector tool rewrites signatures and fingerprints from the implementation rather than comparing stored indices.

### Why it matters

A wrong width or offset applied to both signer and verifier changes which leaves are signed and which nodes enter every authentication path, yet no named test fails. Changing the width passed to base_2b from 13 to 12 at both call sites left all 56 tests passing, while a known digest's ten leaf indices changed (first 5799 to 2899, tenth 77073 to 74291).
