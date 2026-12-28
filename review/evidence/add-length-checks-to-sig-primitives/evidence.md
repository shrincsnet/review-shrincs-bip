# Recorded evidence — Reject wrong-length inputs in hypertree, WOTS+C, WOTS-TW and SLH-DSA primitives

Question: Should hypertree_verify, wots_c_pubkey_from_sig, wots_tw_sign, wots_tw_pubkey_from_sig and the slh_dsa functions reject wrong-length signatures, messages and contexts over 255 bytes?

## FND-152495 — hypertree_verify omits signature length check and accepts oversized signatures

- Severity: **low** · Reviews: 3
- Full record: [FND-152495](https://shrincs.review/findings/FND-152495/)

In the reference implementation and BIP draft, hypertree_verify asserts tree_index and leaf_index bounds but never checks that len(signature) equals 3520 bytes. Direct callers see oversized signatures accepted as valid and truncated signatures silently hashed without raising an error.

### What is happening

`hypertree_verify` never checks `len(signature) == HYPERTREE_SIGNATURE_SIZE` at runtime, and Python does not enforce the `Bytes[HYPERTREE_SIGNATURE_SIZE]` type annotation. Its callees `xmss_pubkey_from_sig`, `wots_tw_pubkey_from_sig`, `F`, `T_l`, and `H` also omit length checks. When called directly outside `slh_dsa_verify`, `hypertree_verify` returns `True` for a valid 3,520-byte signature with arbitrary trailing bytes appended, and silently hashes empty or short slices for signatures shorter than 3,520 bytes without raising an error.

### Why it matters

Full SHRINCS verification is unaffected because `slh_dsa_verify` checks `len(signature) != SPHX_SIGNATURE_SIZE` before slicing out the 3,520-byte hypertree portion. However, `hypertree_verify` is presented as a standalone normative algorithm in the BIP draft and reference implementation. Downstream implementations or component tests that mirror its code literally without checking `len(signature)` will accept malleated oversized hypertree signatures or hash truncated slices instead of rejecting malformed lengths.

## FND-152818 — wots_c_pubkey_from_sig omits signature length check and hashes empty inputs

- Severity: **low** · Reviews: 3
- Full record: [FND-152818](https://shrincs.review/findings/FND-152818/)

In impl/shrincs.py and bip-XXXX.md, wots_c_pubkey_from_sig omits a runtime check that len(signature) equals 514 bytes. Direct callers see oversized signatures accepted as valid, and empty, 1-byte, or 2-byte inputs collide to counter 0 and return a non-None 16-byte digest.

### What is happening

`wots_c_pubkey_from_sig` never checks `len(signature) == 2 + WOTS_C_CHAINS_SIZE` at runtime, and Python does not enforce the `Bytes[2 + WOTS_C_CHAINS_SIZE]` type annotation. When invoked directly, it returns the exact valid public key for a 514-byte signature with arbitrary trailing bytes appended. Worse, because `from_bytes(signature[0:2])` evaluates to `0` on `b""`, `b"0x00"`, and `b"0x000x00"`, whenever counter `0` satisfies constant-sum `240` it returns the same non-`None` 16-byte digest for empty, 1-byte, and 2-byte inputs without raising an error.

### Why it matters

Top-level `shrincs_verify` and `fxmss_pubkey_from_sig` enforce exact lengths before calling `wots_c_pubkey_from_sig`, so full SHRINCS unforgeability is unaffected. However, `wots_c_pubkey_from_sig` is specified as a standalone algorithm in the BIP draft and reference implementation. Downstream implementations or unit tests mirroring its code directly will accept malleated trailing bytes or silently hash empty slices instead of returning `None` on wrong-length inputs.

## FND-152874 — wots_tw_pubkey_from_sig and wots_tw_sign omit signature and message length checks

- Severity: **low** · Reviews: 3
- Full record: [FND-152874](https://shrincs.review/findings/FND-152874/)

In impl/shrincs.py and bip-XXXX.md, wots_tw_sign and wots_tw_pubkey_from_sig never check len(message) == 16 or len(signature) == 560. Direct callers see 1-byte, 16-byte, and 18-byte messages collide to identical signatures, oversized signatures accepted, and truncated signatures silently hashed.

### What is happening

Neither `wots_tw_sign`, `wots_tw_pubkey_from_sig`, nor `wots_tw_message_to_indexes` checks `len(message) == 16` or `len(signature) == 560` at runtime. Because `base_2b` zero-pads short inputs and ignores trailing bytes past 128 bits, direct calls collide 1-byte, 16-byte, and 18-byte messages to identical signatures and recovered keys. Moreover, `wots_tw_pubkey_from_sig` accepts 564-byte oversized signatures and silently hashes empty or truncated inputs without raising.

### Why it matters

Top-level `slh_dsa_verify` checks the 5,776-byte total signature length and passes 16-byte hash outputs, so full SHRINCS unforgeability is unaffected. However, these functions are normative standalone algorithms in the BIP draft and reference implementation. Downstream implementations or component tests mirroring them directly will silently collide short or oversized messages and accept trailing bytes on WOTS-TW signatures.

## FND-153713 — slh_dsa_sign and slh_dsa_verify crash instead of rejecting contexts over 255 bytes

- Severity: **low** · Reviews: 3
- Full record: [FND-153713](https://shrincs.review/findings/FND-153713/)

In impl/shrincs.py, slh_dsa_sign and slh_dsa_verify omit a len(ctx) > 255 guard and call to_bytes(len(ctx), 1) directly, crashing with AssertionError (or OverflowError under python3 -O) instead of returning an error or False.

### What is happening

Neither `slh_dsa_sign` nor `slh_dsa_verify` checks `len(ctx) > 255` before calling `to_bytes(len(ctx), 1)`. Unlike FIPS 205 Algorithms 22 and 24—which reject `|ctx| > 255` by returning failure or `False`—both crash with `AssertionError` (from `to_bytes`, line 44) in standard Python and `OverflowError` under `-O`. In `slh_dsa_verify`, this crash precedes the signature-length check on line 1671.

### Why it matters

Full SHRINCS callers using `shrincs_sign` or `shrincs_verify` are protected by their outer guards. However, `impl/shrincs.py` is the normative reference: direct callers crash, and ports translating `slh_dsa_sign` or `slh_dsa_verify` verbatim can inherit panics or silent single-byte length wraparound.
