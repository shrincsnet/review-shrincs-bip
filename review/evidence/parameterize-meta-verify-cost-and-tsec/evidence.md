# Recorded evidence — Stop hardcoding message length and security level in the parameter calculators

Question: Should verify_compressions and the stateless metrics take message and context lengths as inputs, and should StatelessParameterSet reject tsec values other than 128?

## FND-154699 — Hardcoded 4-compression H_msg term breaks at len(ctx)+len(msg) >= 54 stateless and >= 45 stateful

- Severity: **informational** · Reviews: 3
- Full record: [FND-154699](https://shrincs.review/findings/FND-154699/)

In SHRINCS/shrincs-bip impl/meta/stateless_params.py and stateful_params.py, verify_compressions hardcodes 4 H_msg compressions assuming empty ctx and a 32-byte message, breaking at len(ctx)+len(msg) >= 54 bytes stateless and >= 45 bytes stateful; stateless_params.py L203 also omits zeros(4).

### What is happening

In `impl/shrincs.py` (lines 531, 558, 1672–1678, 1935, 1961–1965), `H_msg_sl` inner absorbs `66 + len(ctx) + len(message)` bytes and `H_msg_sf` inner absorbs `75 + len(ctx) + len(message)` bytes, while both outer hashes take 2 compressions (68 and 73 bytes). Because a third SHA-256 block begins at 120 bytes (`120 % 64 = 56`), the hardcoded `4` compressions break as soon as `len(ctx) + len(message) >= 54` bytes stateless (e.g. a 32-byte message with a 22-byte context) or `>= 45` bytes stateful (a 13-byte context). At the normative 255-byte context limit with a 32-byte message, both paths take 8 `H_msg` compressions (+4 above `2,792` and `509`). Separately, `stateless_params.py` line 203 passes `16 + 16 + 32` (64 bytes) for `H_msg_sl` outer, omitting `zeros(4)` (actual 68 bytes).

### Why it matters

Evaluators quoting `verify_compressions_max()` (`2,792` / `509`) as hard verification ceilings undercount real protocol contexts (`len(ctx) >= 13..22`) and longer messages.

## FND-151098 — StatelessParameterSet ignores tsec and hardcodes 128-bit WOTS-TW chains and 16-byte nodes

- Severity: **informational** · Reviews: 3
- Full record: [FND-151098](https://shrincs.review/findings/FND-151098/)

In impl/meta/stateless_params.py, StatelessParameterSet requires a tsec field, but compute_sigma ignores tsec and wots_tw_chain_counts, trailing_index_max, wots_tw_checksum_index_avg, and _metrics hardcode 128 bits and 16-byte nodes, silently returning 128-bit metrics for tsec=192/256.

### What is happening

Every calculation in the module ignores `tsec` and hardcodes a 128-bit digest and 16-byte hash nodes. The chain-count helper divides 128 by the chain bit width, the trailing-index and checksum-average helpers read the fixed 128-bit constant, the forgery-probability function never references its `tsec` argument, and the metrics routine multiplies every tree node and chain by 16 bytes. Constructing a parameter set with `tsec` set to 192 or 256 succeeds without error and silently returns 128-bit chain counts and 16-byte signature sizes.

### Why it matters

The 128-bit baseline parameters are unaffected, so signing and verification do not break. However, anyone reusing this reference calculator to evaluate 192-bit or 256-bit stateless parameter candidates receives silently underestimated signature sizes and chain costs.
