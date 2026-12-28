# Reproduction — Fix counter-width, RBF and context reuse rules in the state guide

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `docs/state.md`

## Cited source locations

- `docs/state.md:18-19` (`Problems: 1-byte counter per keypair for full UXMSS utility`) — FND-005913
- `docs/state.md:185-186` (`Fresh Addresses: 2 bits of state per key for 4 stateful signatures`) — FND-005913
- `SHRINCS.md:2979-2994` (`On Managing State: state counter and mandatory exhaustion record`) — FND-005913
- `impl/shrincs.py:1774-1785` (`shrincs_sf_leaf_select: UXMSS depth 255 has 256 usable counters 0..255`) — FND-005913
- `bip-XXXX/docs/state.md:18-19` (`BIP PR 2407 byte-identical copy of docs/state.md`) — FND-005913
- `bip-XXXX/docs/state.md:36-47` (`Store-then-Sign requirement to commit state before signing`) — FND-125861
- `bip-XXXX/docs/state.md:177-184` (`Fresh Addresses RBF case and unqualified reuse assurance`) — FND-125861
- `docs/state.md:16` (`Problems`) — FND-157694
- `docs/state.md:177-184` (`Fresh Addresses`) — FND-157694
- `SHRINCS.md:1136-1138` (`PRF_msg_sf`) — FND-157694
- `SHRINCS.md:2965-3000` (`Contexts; On Managing State`) — FND-157694
- `SHRINCS.md:3170-3175` (`shrincs_sign CAUTION`) — FND-157694

## Suggested fix for FND-005913

Clarify on `docs/state.md` lines 19 and 186 that `N` stateful signatures need `N + 1` states: either reserve the top value as exhausted (255 signatures in 1 byte, 3 in 2 bits) or allocate 9 bits / 3 bits.

## Suggested fix for FND-125861

State that every RBF replacement must be signed at a fresh counter committed before signing, and limit the no-consequence assurance explicitly to reuse after confirmation or keys with no received UTXOs.

## Suggested fix for FND-157694

State throughout the guide and the main specification's context and state sections that every distinct message-and-context pair requires a fresh state counter, clarify that identical deterministic retries reveal no new chain values, and remove the incomplete list of fresh-address reuse scenarios.
