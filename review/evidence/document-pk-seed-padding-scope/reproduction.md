# Reproduction — Document where pk_seed is zero-padded and where it is used raw

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/shrincs.py`

## Cited source locations

- `bip-XXXX.md:476-481` — FND-071234
- `bip-XXXX.md:899-901` — FND-071234
- `bip-XXXX.md:1092-1098` — FND-071234
- `bip-XXXX.md:1170-1172` — FND-071234
- `impl/shrincs.py:563-581` (`PRF_msg_sl`) — FND-071234
- `impl/shrincs.py:1629-1632` (`slh_dsa_sign deterministic opt_rand`) — FND-071234

## Suggested fix for FND-071234

State the scope: the zero-padding applies to the tweakable hash inputs; the signing randomness function and the message digest's two hashes use the raw 16-byte seed, because the seed enters an HMAC message or a mid-block position rather than starting a SHA-256 input. The reference already matches that.
