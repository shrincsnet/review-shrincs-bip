# Reproduction — Add runtime length and type checks to reference implementation and spec pseudocode

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/shrincs.py`

## Cited source locations

- `impl/shrincs.py:1744-1785` (`shrincs_sf_leaf_select missing runtime non-bool int check on state_ctr`) — FND-154458
- `impl/shrincs.py:1787-1865` (`shrincs_sign passes unvalidated state_ctr to shrincs_sf_leaf_select and to_bytes`) — FND-154458
- `impl/shrincs.py:39-46` (`to_bytes crashes with AttributeError when float coordinate reaches x.to_bytes`) — FND-154458
- `impl/shrincs.py:1044-1164` (`xmss_sign/xmss_pubkey_from_sig/hypertree_sign`) — FND-156126
- `bip-XXXX.md:1993-2122` (`xmss_sign/xmss_pubkey_from_sig/hypertree_sign`) — FND-156126
- `impl/shrincs.py:480-495` (`H_grind`) — FND-156128
- `impl/shrincs.py:825-959` (`wots_c_map_digest/wots_c_grind_to_constant_sum/wots_c_sign`) — FND-156128
- `impl/shrincs.py:1260-1369` (`fxmss_sign/fxmss_pubkey_from_sig`) — FND-156128
- `bip-XXXX.md:1011-1012` (`H_grind`) — FND-156128
- `bip-XXXX.md:1652-1794` (`wots_c_map_digest/wots_c_grind_to_constant_sum/wots_c_sign`) — FND-156128
- `bip-XXXX.md:2409-2507` (`fxmss_sign/fxmss_pubkey_from_sig`) — FND-156128
- `impl/shrincs.py:1462-1554` (`fors_sign/fors_pubkey_from_sig`) — FND-156369
- `bip-XXXX.md:2653-2755` (`fors_sign/fors_pubkey_from_sig`) — FND-156369
- `impl/shrincs.py:400-514` (`T_sl/T_sf/T_k/F/H/PRF`) — FND-157195
- `bip-XXXX.md:900-1070` (`T_sl/T_sf/T_k/F/H/PRF`) — FND-157195
- `bip-XXXX/impl/shrincs.py:400-514` (`T_sl/T_sf/T_k/F/H/PRF`) — FND-157195
- `impl/shrincs.py:515-606` (`H_msg_sl (L515-533), H_msg_sf (L535-561), PRF_msg_sl (L563-581), PRF_msg_sf (L583-606)`) — FND-164041
- `bip-XXXX.md:1097-1210` (`PRF_msg_sl, PRF_msg_sf (and L1133-1134 domain-separation rationale), H_msg_sl, H_msg_sf`) — FND-164041
- `impl/shrincs.py:383-395` (`hmac_sha256 (L393 zeros(64 - len(key)) right-padding and L394-395 xor)`) — FND-164041
- `impl/shrincs.py:1558-1589` (`slh_dsa_digest_message forwarding unchecked R, pk_seed, sl_root to H_msg_sl`) — FND-164041
- `bip-XXXX.md:2804-2817` (`slh_dsa_digest_message specification listing`) — FND-164041
- `bip-XXXX/impl/shrincs.py:515-606` (`byte-identical BIP-embedded copy of H_msg_sl, H_msg_sf, PRF_msg_sl, PRF_msg_sf`) — FND-164041
- `impl/shrincs.py:497-513` (`PRF`) — FND-164288
- `impl/shrincs.py:882-916` (`wots_c_pubkey_gen`) — FND-164288
- `impl/shrincs.py:918-959` (`wots_c_sign`) — FND-164288
- `bip-XXXX.md:1727-1746` (`wots_c_pubkey_gen`) — FND-164288
- `bip-XXXX.md:1770-1795` (`wots_c_sign`) — FND-164288
- `impl/shrincs.py:497-513` (`PRF`) — FND-246194
- `impl/shrincs.py:721-787` (`wots_tw_pubkey_gen, wots_tw_sign`) — FND-246194
- `impl/shrincs.py:1002-1164` (`xmss_node, xmss_sign, hypertree_sign`) — FND-246194
- `impl/shrincs.py:1374-1500` (`fors_sk_gen, fors_node, fors_sign`) — FND-246194
- `impl/shrincs.py:1592-1641` (`slh_dsa_sign`) — FND-246194
- `bip-XXXX.md:512-518` (`Normative input preconditions and runtime-check note`) — FND-246194
- `bip-XXXX.md:2851-2874` (`slh_dsa_sign`) — FND-246194
- `impl/shrincs.py:1206-1258` (`fxmss_node`) — FND-261280
- `impl/shrincs.py:1260-1316` (`fxmss_sign`) — FND-261280
- `impl/shrincs.py:1318-1369` (`fxmss_pubkey_from_sig`) — FND-261280
- `impl/shrincs.py:464-513` (`H, H_grind, PRF`) — FND-261280
- `bip-XXXX.md:512-518` (`Input preconditions and runtime checking`) — FND-261280
- `bip-XXXX.md:2346-2507` (`fxmss_node, fxmss_sign, fxmss_pubkey_from_sig`) — FND-261280
- `impl/shrincs.py:535-561` (`H_msg_sf`) — FND-274983
- `impl/shrincs.py:583-606` (`PRF_msg_sf`) — FND-274983
- `SHRINCS.md:1200-1209` (`H_msg_sf`) — FND-274983
- `impl/shrincs.py:1592-1641` — FND-276294
- `impl/shrincs.py:1643-1683` — FND-276294
- `impl/shrincs.py:1884-1925` — FND-276294
- `SHRINCS.md:73-88` — FND-276294
- `SHRINCS.md:508-518` — FND-276294
- `SHRINCS.md:2822-2875` — FND-276294
- `SHRINCS.md:2879-2924` — FND-276294
- `SHRINCS.md:2933-2948` — FND-276294
- `SHRINCS.md:3261-3298` — FND-276294
- `src/crypto/shrincs.h:23-24` — FND-276294
- `src/crypto/shrincs.cpp:108-116` — FND-276294
- `src/crypto/shrincs.cpp:335-348` — FND-276294
- `src/crypto/shrincs.cpp:22-22` — FND-276294

## Suggested fix for FND-154458

Add an explicit runtime check `assert state_ctr is None or (isinstance(state_ctr, int) and not isinstance(state_ctr, bool) and 0 <= state_ctr < 2**64)` at the entry of `shrincs_sf_leaf_select` (and `shrincs_sign`).

## Suggested fix for FND-156126

Assert `len(message) == 16` in `xmss_sign`, `xmss_pubkey_from_sig`, and `hypertree_sign`, and assert `len(signature) == SPHX_XMSS_SIGNATURE_SIZE` in `xmss_pubkey_from_sig` in both files.

## Suggested fix for FND-156128

Add `assert len(digest) == 32` inside `H_grind`, and assert `len(message_digest) == 32` at the top of `wots_c_map_digest`, `wots_c_grind_to_constant_sum`, `wots_c_sign`, `fxmss_sign`, and `fxmss_pubkey_from_sig` in both files.

## Suggested fix for FND-156369

Assert `len(message_digest) == FORS_DIGEST_SIZE` in both routines and `len(signature) == FORS_SIGNATURE_SIZE` in `fors_pubkey_from_sig`, in `impl/shrincs.py` and `bip-XXXX.md`.

## Suggested fix for FND-157195

Assert `len(pk_seed) == 16`, `len(sk_seed) == 16`, and each function's exact message byte length before hashing in `bip-XXXX/impl/shrincs.py` and `bip-XXXX.md`.

## Suggested fix for FND-164041

Add runtime `len(...) == 16` entry assertions for every `Bytes[16]` parameter in `H_msg_sl`, `H_msg_sf`, `PRF_msg_sl`, `PRF_msg_sf`, and `slh_dsa_digest_message`, mirrored in `bip-XXXX.md`.

## Suggested fix for FND-164288

Add a run-time check that the secret seed is 16 bytes at the entry of both functions and state the same precondition in the draft.

## Suggested fix for FND-246194

Add `assert len(sk_seed) == 16` at entry to `PRF` and all nine stateless signer helpers in `impl/shrincs.py` and `bip-XXXX.md` as defence-in-depth hardening.

## Suggested fix for FND-261280

Add `assert len(pk_seed) == 16` in `fxmss_node`, `fxmss_sign`, `fxmss_pubkey_from_sig`, and `H_grind`, and `assert len(sk_seed) == 16` in `fxmss_node` and `fxmss_sign` in `impl/shrincs.py` and `bip-XXXX.md`.

## Suggested fix for FND-274983

Add an assertion that the randomizer is exactly 16 bytes at the top of the function in the reference implementation, and state the same requirement explicitly in the specification pseudocode so independent implementations enforce it.

## Suggested fix for FND-276294

Check both field lengths equal 16 at entry to the signing and verification functions, before hashing, FORS, or hypertree calls, and show the checks in the specification.
