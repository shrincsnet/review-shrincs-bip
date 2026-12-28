# Recorded evidence — State the cached-midstate and constant-sum assumptions behind the cost tables

Question: Should the Performance section state that the compression counts assume a cached pk_seed midstate and cover only constant-sum, complete-path signatures?

## FND-165120 — SHRINCS cost tables count a cached pk_seed midstate without saying so

- Severity: **informational** · Reviews: 5
- Full record: [FND-165120](https://shrincs.review/findings/FND-165120/)

The Performance tables and 509/2792 statements in bip-XXXX.md count tweakable hashes with the 64-byte pk_seed block pre-hashed as a cached midstate, an assumption stated only in the H_grind note and Implementation Notes; a non-caching implementation exceeds those exact counts.

### What is happening

Those numbers hold only if the first 64-byte SHA-256 block, `pk_seed` followed by 48 zero bytes, is absorbed once and treated as a cached midstate. That assumption is written only in the `H_grind` note (lines 1018-1019), the padding paragraph (lines 478-479) and the Implementation Notes (line 1231, "should"); the Performance section and the 509/2792 sentences never state it.

### Why it matters

An implementation that hashes the padded `pk_seed` block afresh in every tweakable hash pays one extra compression per invocation. For FORS verification alone the count rises from 143 to 284, and every table total moves accordingly, so the published "exact" counts describe only a caching implementation. Nothing in the document makes caching mandatory, so a non-caching implementation remains conformant while exceeding the published figures.

## FND-197607 — BIP 363 stateful verification cost table omits its constant-sum and complete-path domain

- Severity: **informational** · Reviews: 4
- Full record: [FND-197607](https://shrincs.review/findings/FND-197607/)

BIP 363 states exact stateful verification cost 255-509 SHA-256 compressions but does not state that the range covers only constant-sum complete paths. A non-constant-sum counter is rejected after H_msg_sf and H_grind at 5 compressions under the same assumptions, below 255.

### What is happening

The table does not say that it counts only candidate stateful signatures whose counter passes the constant-sum check and that reach the root comparison. In the same document, wots_c_map_digest returns null when the 32 chain indexes do not sum to 240 (lines 1652-1664), and wots_c_pubkey_from_sig returns before the loop over the chains (lines 1820-1832). Under the table's assumptions, such a candidate is rejected after H_msg_sf (4 compressions) and H_grind (1), for 5 compressions, below 255; a candidate with a bad length or leaf index returns before any hash.

### Why it matters

An implementer or resource analysis treating 255 as the minimum work of any stateful verification call would overstate the cost of a rejected counter by a factor of 51. Verification correctness and security are unchanged; only the performance table's domain is unclear.
