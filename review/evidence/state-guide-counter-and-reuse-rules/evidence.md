# Recorded evidence — Fix counter-width, RBF and context reuse rules in the state guide

Question: Should the state guide require an exhaustion state for counters, a fresh counter for each RBF replacement, and a fresh counter for each distinct message-and-context pair?

## FND-005913 — docs/state.md recommends log2(N)-bit counters for N-leaf keys, leaving no exhaustion state

- Severity: **medium** · Reviews: 4
- Full record: [FND-005913](https://shrincs.review/findings/FND-005913/)

docs/state.md recommends a 1-byte counter per keypair for full UXMSS utility (L19) and 2 bits per key for 4 stateful signatures (L186). UXMSS-255 has 256 leaves needing 257 states (9 bits), and 4 signatures need 5 states (3 bits); omitting the exhaustion state risks wrap-around WOTS+C reuse.

### What is happening

An `N`-leaf stateful tree has `N` usable counter values (`0` to `N - 1`) plus an exhausted state, requiring `N + 1` distinct states (`ceil(log2(N + 1))` bits). UXMSS at depth 255 has 256 usable leaves (`0..255`), needing 257 states (9 bits), not 1 byte (256 states). Four stateful signatures (`0..3`) need 5 states (3 bits), not 2 bits (4 states).

### Why it matters

`SHRINCS.md` lines 2992–2993 require persistently recording exhaustion before signing with the last usable leaf. A wallet using 8 bits for UXMSS-255 or 2 bits for 4 signatures cannot encode exhaustion without forfeiting the last leaf; incrementing past `255` or `3` wraps to `0` (or saturates), causing WOTS+C one-time key reuse and forgery. Claimed severity is medium.

## FND-125861 — Fresh Addresses paragraph omits the fresh-counter rule for RBF replacements

- Severity: **informational** · Reviews: 3
- Full record: [FND-125861](https://shrincs.review/findings/FND-125861/)

The BIP copy of docs/state.md names RBF replacement as a reuse case but never requires a fresh counter for each replacement, and its 'Even if state is reused' sentence has no explicit post-confirmation qualifier. The reworded shrincs-bip copy narrows the assurance.

### What is happening

This is about a state-management guide, not SHRINCS itself. The paragraph never states that every RBF replacement must use a fresh counter, and its "Even if state is reused" assurance has no express post-confirmation qualifier, so it can be read as covering the unconfirmed RBF window. The reworded companion copy limits the assurance to keys with no received UTXOs but still omits the fresh-counter rule.

### Why it matters

Medium. Two signatures at one one-time leaf on conflicting unconfirmed spends let an observer forge a third spend. A wallet reader may take the assurance to cover the replacement window and reuse the counter.

## FND-157694 — docs/state.md omits ctx from state-reuse rule and misstates deterministic re-signing

- Severity: **low** · Reviews: 2
- Full record: [FND-157694](https://shrincs.review/findings/FND-157694/)

At SHRINCS/shrincs-bip (aba7b302), docs/state.md omits signing context ctx across all 195 lines—contradicting SHRINCS.md L3170—and L181 mislabels deterministic double-signing of the same transaction as state reuse (contradicting SHRINCS.md L1136-1138) while omitting distinct-ctx reuse.

### What is happening

That state management guide never mentions signing contexts anywhere in its text. It states that forgery follows from signing two different messages at one counter, and tells fresh-address wallets that counter reuse can only happen when double-signing the same transaction or replacing an unconfirmed transaction. Both statements conflict with the specification: re-signing the exact same transaction and context produces a bit-identical signature with zero leakage, whereas signing the same message under two different contexts at one counter leaks one-time signature secrets.

### Why it matters

Wallets that rely on the state management guide can treat context changes as harmless under a repeated counter, or assume single-output addresses avoid reuse outside fee replacements, while ignoring aborted transactions, reorganizations, and off-chain ownership proofs that share the same key.
