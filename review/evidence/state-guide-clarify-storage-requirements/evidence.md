# Recorded evidence — Clarify storage, encryption and rollback wording in the state management guide

Question: Should docs/state.md define what a secure and independent storage medium is, require verify-before-decrypt for remote counters, and name acceptable evidence of a rollback-resistant commit?

## FND-357453 — The state guide never defines 'secure' for the one medium that the n-1 guarantee depends on

- Severity: **informational** · Reviews: 3
- Full record: [FND-357453](https://shrincs.review/findings/FND-357453/)

state.md line 174 promises a correct signer state if one of n media 'remains secure', but never says what secure means. The sentence needs that medium to keep the latest authentic counter (no rollback, loss or withholding); it does not need read secrecy.

### What is happening

This is about the state guide, not the signing algorithm. The word "secure" is never defined. The text can be read as write-secure only, or as also read-secure. The guarantee as written needs the one medium to keep the latest authentic counter: not rolled back, lost or withheld. It does not need read secrecy, which lines 169-171 treat as a separate concern.

### Why it matters

An implementer choosing media needs to know what the remaining medium must resist. A medium that is private but can be reset to an older authentic record, or that is silently unavailable, breaks the sentence. A medium that anyone can read does not, given authenticated encryption. Line 156 only says "should".

## FND-357459 — The state guide never says whether the n redundant storage media must be independent of one another

- Severity: **informational** · Reviews: 2
- Full record: [FND-357459](https://shrincs.review/findings/FND-357459/)

docs/state.md lines 153 and 174-175 promise safety when up to n-1 of n storage sites fail, but nowhere define when two media count as different sites; replicas sharing one account or fate may count as one, and the guide is silent.

### What is happening

This is about the state guide for SHRINCS itself. The guide never says what makes two media different sites. Replicas under one cloud account, one provider or one device could be rolled back or taken over together, so counting them as separate sites would overstate the tolerance. The guide does not say they count once.

### Why it matters

An implementer choosing how many providers to use, or reading n as the number of copies, has no stated rule. Overcounting gives a false sense of safety against reuse of a one-time signing position.

## FND-367583 — Remote state guide does not forbid MAC-then-Encrypt or distinct decryption errors

- Severity: **informational** · Reviews: 3
- Full record: [FND-367583](https://shrincs.review/findings/FND-367583/)

docs/state.md L169-171 promises authenticated encryption hides remote counters, but never requires verify-before-decrypt or uniform failure. MAC-then-Encrypt with a distinct padding error gives the host a padding oracle that recovers the counters.

### What is happening

The guide never says how the encryption and authentication must be
combined, in which order they are checked, or what a failure may
reveal. An implementer can read line 171 as CBC encryption with an
HMAC inside the plaintext. Padding is then checked before the MAC,
and a distinct padding error lets the host recover the hidden
counters byte by byte through repeated attempts.

### Why it matters

Yes, for the hiding goal itself. The active host is exactly the
adversary lines 167-169 describe, and counters mostly stay between
0 and 2 (line 190), so guesses are cheap. No key and no counter
reuse is at stake: the inner MAC still stops forged records from
being accepted. Only confidentiality of the counters is lost.

## FND-369053 — State guide sets no observable acceptance test for confidence that storage cannot be rolled back

- Severity: **informational** · Reviews: 2
- Full record: [FND-369053](https://shrincs.review/findings/FND-369053/)

docs/state.md L44-45 requires confidence that storage cannot be rolled back but names no test. A hardware counter increment works only if it is the trusted rollback-resistant store; a signed fresh-random reply proves liveness, not durability; a second read proves neither.

### What is happening

The guide gives no observable test for that confidence. A hardware counter that has grown by one shows a change only if the counter itself is the trusted rollback-resistant store and the state update is bound to it. A signed answer containing a fresh random value shows a live responder, not that the update is durable or cannot later be rolled back. A second read of the same store can return a cache or the same rolled-back value and proves neither durability nor rollback resistance. Implementers can accept very different devices while claiming confidence.

### Why it matters

The choice of observation decides whether a signer may release a stateful signature. Accepting a plain readback or a liveness reply can let a rolled-back counter return after a signature is released, reusing a one-time leaf; line 16 warns that reuse enables forgery. This is a documentation precision gap, not a contradiction.

## FND-371885 — Packed state proofs lack account-aware grouping guidance for sibling-counter correlation

- Severity: **informational** · Reviews: 2
- Full record: [FND-371885](https://shrincs.review/findings/FND-371885/)

Packed proofs include all p counters, but the guide lacks account-aware grouping advice. A proof reveals p-1 sibling signing counts to the device and link observers, permitting correlation when accounts share a packet. The host already stores all counters; no on-chain exposure is claimed.

### What is happening

This is a documentation issue in the state-management guide, not a defect in signature verification. Neither Packing
nor the rest of the guide recommends assigning keys to packets by wallet account. When unrelated accounts share a
packet, one signing exchange reveals all their sibling signing counts. An observer that knows the packet layout can
correlate their activity.

The host gains no new information, and no on-chain disclosure or invalid Merkle update is claimed.

### Why it matters

Implementers optimizing only tree height may interleave unrelated accounts without noticing the extra disclosure.
Account-aware assignment can limit correlation when packet positions are meaningful to an observer. The exposure still
requires a readable packet and known positions; transport confidentiality can reduce it.
