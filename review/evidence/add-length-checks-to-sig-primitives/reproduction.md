# Reproduction — Reject wrong-length inputs in hypertree, WOTS+C, WOTS-TW and SLH-DSA primitives

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/shrincs.py`
- `tests/unit/test_wots_tw_length_checks.py`

## Cited source locations

- `impl/shrincs.py:1166-1201` (`hypertree_verify`) — FND-152495
- `bip-XXXX.md:2148-2165` (`hypertree_verify`) — FND-152495
- `impl/shrincs.py:1084-1125` (`xmss_pubkey_from_sig`) — FND-152495
- `impl/shrincs.py:1318-1350` (`fxmss_pubkey_from_sig`) — FND-152495
- `impl/shrincs.py:961-997` (`wots_c_pubkey_from_sig`) — FND-152818
- `bip-XXXX.md:1820-1842` (`wots_c_pubkey_from_sig`) — FND-152818
- `impl/shrincs.py:48-52` (`from_bytes`) — FND-152818
- `impl/shrincs.py:1345-1350` (`fxmss_pubkey_from_sig`) — FND-152818
- `impl/shrincs.py:754-824` (`wots_tw_sign, wots_tw_pubkey_from_sig`) — FND-152874
- `impl/shrincs.py:686-707` (`wots_tw_message_to_indexes`) — FND-152874
- `bip-XXXX.md:1538-1595` (`wots_tw_sign, wots_tw_pubkey_from_sig`) — FND-152874
- `impl/shrincs.py:1592-1684` (`slh_dsa_sign and slh_dsa_verify contextualized_msg construction`) — FND-153713
- `impl/shrincs.py:39-47` (`to_bytes assertion and int.to_bytes conversion`) — FND-153713
- `SHRINCS.md:2845-2935` (`SLH-DSA slh_dsa_sign and slh_dsa_verify specification`) — FND-153713

## Suggested fix for FND-152495

Add `assert len(signature) == HYPERTREE_SIGNATURE_SIZE` (or `if len(signature) != HYPERTREE_SIGNATURE_SIZE: return False`, matching `slh_dsa_verify`) at the top of `hypertree_verify` in both `impl/shrincs.py` and `bip-XXXX.md`, matching the explicit length assertion already used in `fxmss_pubkey_from_sig`.

## Suggested fix for FND-152818

Add `assert len(signature) == 2 + WOTS_C_CHAINS_SIZE` (or `if len(signature) != 2 + WOTS_C_CHAINS_SIZE: return None`) at the start of `wots_c_pubkey_from_sig` in `impl/shrincs.py` and `bip-XXXX.md`, matching `fxmss_pubkey_from_sig`.

## Suggested fix for FND-152874

Add `assert len(message) == 16` in `wots_tw_message_to_indexes` (or at the start of `wots_tw_sign` and `wots_tw_pubkey_from_sig`) and `assert len(signature) == WOTS_TW_CHAINS_SIZE` in `wots_tw_pubkey_from_sig` in both `impl/shrincs.py` and `bip-XXXX.md`, matching `fxmss_pubkey_from_sig`.

## Suggested fix for FND-153713

Guard `if len(ctx) > 255:` at entry to `slh_dsa_sign` (returning `Err(ContextTooLong())`) and `slh_dsa_verify` (returning `False` before building `contextualized_msg`), matching `shrincs_sign`, `shrincs_verify`, and FIPS 205 Algorithms 22 and 24.
