# Recorded evidence — Add runtime length and type checks to reference implementation and spec pseudocode

Question: Should the reference implementation and the spec pseudocode assert exact byte lengths for seeds, digests, messages and signatures, and reject bool/float state counters, before hashing or signing?

## FND-154458 — shrincs_sf_leaf_select and shrincs_sign accept bool and float state_ctr without type validation

- Severity: **low** · Reviews: 3
- Full record: [FND-154458](https://shrincs.review/findings/FND-154458/)

In SHRINCS/shrincs-bip impl/shrincs.py, shrincs_sf_leaf_select and shrincs_sign do not enforce that state_ctr is a non-boolean int, so bool and exact-depth float silently sign statefully, NaN/inf silently fall back to stateless SLH-DSA, and in-range floats crash in to_bytes.

### What is happening

Python does not enforce `Annotated[int, UINT(64)]` at runtime, `bool` subclasses `int`, and `float` compares silently with `int`. As a result, four unintended behaviors occur when non-integer counters reach `shrincs_sf_leaf_select` or `shrincs_sign`:

1. `False` and `True` silently select leaves `0` and `1` and emit valid stateful signatures.
2. On UXMSS depth `d`, `float(d)` matches `state_ctr == tree_depth` (line 1775) and silently emits a valid stateful signature at leaf `(0, 255 - d)`.
3. `float("nan")`, `float("inf")`, and out-of-range floats fail all comparisons, return `None`, and silently fall back to 5,777-byte stateless SLH-DSA signing.
4. In-range floats (`0.0`, `1.0`, `1.5`) yield `float` coordinates that crash inside `to_bytes` (line 46) with `AttributeError`.

### Why it matters

Passing a boolean flag or parsed floating-point counter silently reuses one-time WOTS+C leaves 0/1, triggers unexpected stateless fallback on `NaN`, or crashes signing instead of failing fast at entry.

## FND-156126 — xmss_pubkey_from_sig, xmss_sign, and hypertree_sign omit signature and message length checks

- Severity: **low** · Reviews: 3
- Full record: [FND-156126](https://shrincs.review/findings/FND-156126/)

In impl/shrincs.py and bip-XXXX.md, xmss_pubkey_from_sig accepts oversized 705-804 B signatures and hashes truncated 0-703 B slices without error, while xmss_sign and hypertree_sign zero-pad 1 B messages and truncate 17 B messages to byte-identical signatures.

### What is happening

Python does not enforce `Bytes[N]` at runtime, and these three routines omit byte-length checks. `xmss_pubkey_from_sig` slices fixed offsets, ignoring trailing bytes past 704 B and returning the valid XMSS root on 705 B, 708 B, and 804 B signatures; on 0-703 B inputs it hashes empty or short slices without raising. All three pass `message` to `base_2b`, which zero-pads short inputs and truncates past 16 B, aliasing 1 B, 16 B, and 17 B messages into byte-identical signatures and roots.

### Why it matters

Low severity. Top-level `slh_dsa_verify` checks the full 5,776 B length, and `slh_dsa_sign` supplies fixed 16 B FORS roots. However, direct callers or ports mirroring these standalone routines accept oversized signatures, hash truncated slices, and alias distinct messages.

## FND-156128 — fxmss_sign, fxmss_pubkey_from_sig, and wots_c routines omit message_digest length checks

- Severity: **low** · Reviews: 2
- Full record: [FND-156128](https://shrincs.review/findings/FND-156128/)

In impl/shrincs.py and bip-XXXX.md, fxmss_sign, fxmss_pubkey_from_sig, wots_c_sign, wots_c_grind_to_constant_sum, and wots_c_map_digest never check len(message_digest) == 32. Direct calls accept 0 B, 1 B, 31 B, 33 B, and 100 B digests and produce verifying signatures.

### What is happening

Python does not enforce `Bytes[32]` at runtime, and none of these functions check that the digest is 32 bytes. `H_grind` directly concatenates `digest + zeros(8) + to_bytes(counter, 2)`. Empty (`0 B`), short (`1 B`, `31 B`), and overlong (`33 B`, `100 B`) digests are all accepted silently without raising, grind to valid sum-240 index sets, produce 514 B WOTS+C signatures that pass `wots_c_pubkey_from_sig`, and produce 530 B FXMSS signatures that pass `fxmss_pubkey_from_sig`.

### Why it matters

Low severity. Top-level `shrincs_sign` and `shrincs_verify` always pass the fixed 32-byte output of `H_msg_sf`, so full SHRINCS unforgeability is unaffected. However, direct callers, component tests, or ports that check only signature length silently hash malformed digests and cross the single-block `H_grind` compression boundary when `len(digest) >= 36`.

## FND-156369 — fors_sign and fors_pubkey_from_sig omit signature and digest length checks

- Severity: **low** · Reviews: 2
- Full record: [FND-156369](https://shrincs.review/findings/FND-156369/)

In impl/shrincs.py and bip-XXXX.md, fors_sign and fors_pubkey_from_sig omit len(message_digest) == 17 and len(signature) == 2240 checks. Direct calls accept 2241-2340 B signatures, hash 0-2239 B slices without error, and alias 0/1/16/17/18/32 B digests.

### What is happening

Python ignores `Bytes[N]` annotations at runtime, and neither routine checks byte lengths. `fors_pubkey_from_sig` slices fixed offsets across 10 trees, ignoring trailing bytes past 2240 B and recovering the valid public key for 2241 B, 2244 B, and 2340 B inputs; on 0-2239 B inputs it hashes truncated slices without raising. Both pass `message_digest` to `base_2b`, zero-padding short inputs and truncating long ones, aliasing 0 B, 1 B, 16 B, 17 B, 18 B, and 32 B digests into identical signatures and keys.

### Why it matters

Low severity. Top-level `slh_dsa_verify` rejects wrong-length full signatures before slicing 2240 B, and `slh_dsa_digest_message` slices 17 B. Still, direct callers or ports mirroring these normative routines accept oversized signatures, silently hash truncated slices, and collide distinct digest lengths.

## FND-157195 — T_sl, T_sf, T_k, F, H, and PRF omit pk_seed, sk_seed, and message length checks

- Severity: **low** · Reviews: 2
- Full record: [FND-157195](https://shrincs.review/findings/FND-157195/)

In bip-XXXX/impl/shrincs.py and bip-XXXX.md, T_sl, T_sf, T_k, F, H, and PRF perform no runtime byte-length assertions. Direct calls accept 0 B, 15 B, 20 B, and oversized inputs (shifting the padded prefix off 64 B), and F collides with H on ForsTree with 32 B input.

### What is happening

Python ignores type annotations at runtime, and none of these six functions checks operand lengths. Direct calls with 0-byte, 15-byte, or 20-byte `pk_seed` and empty or oversized message or `sk_seed` inputs return 16-byte hashes without raising. Non-16-byte `pk_seed` values turn the 64-byte padded prefix into 63 or 68 bytes, shifting the address off the SHA-256 block boundary. Furthermore, `F` and `H` share the `ForsTree` address type, so passing a 32-byte input to `F` produces the exact same 16-byte digest as `H`.

### Why it matters

Low severity. Top-level key generation, signing, and verification always pass fixed 16-byte seeds and fixed-width slices, so full signature security is unaffected. Still, standalone callers and ports mirroring these normative helpers silently accept malformed lengths and collapse `F` and `H` on shared FORS addresses.

## FND-164041 — H_msg_sl, H_msg_sf, PRF_msg_sl, PRF_msg_sf, and slh_dsa_digest_message omit Bytes[16] checks

- Severity: **low** · Reviews: 3
- Full record: [FND-164041](https://shrincs.review/findings/FND-164041/)

In impl/shrincs.py and bip-XXXX.md, H_msg_sl, H_msg_sf, PRF_msg_sl, PRF_msg_sf, and slh_dsa_digest_message omit runtime 16-byte checks on sk_prf, pk_seed, R, sl_root, and sf_root, collapsing stateful/stateless PRF domain separation and allowing field-boundary collisions.

### What is happening

Python does not enforce `Bytes[16]` annotations at runtime, and none of the five functions checks operand lengths. Passing `sk_prf || 0xFF^48` to `PRF_msg_sl` reproduces the exact output of `PRF_msg_sf`. Passing a 17-byte `sk_prf` to `PRF_msg_sf` raises `AssertionError` in `zeros(-1)` under default Python or silently drops the last `0xFF` byte under `python3 -O`; a 15-byte `sk_prf` appends a trailing `0x00` byte. `PRF_msg_sl` collides keys differing by trailing zero bytes, and `H_msg_sl`, `H_msg_sf`, and `slh_dsa_digest_message` collide across shifted field boundaries.

### Why it matters

Top-level signing and verification slice fixed 16-byte fields from well-formed keys, so full SHRINCS unforgeability holds for compliant callers. At `low` severity, direct callers of these normative primitives get silent domain-separation collapse, cross-field collisions, and `-O`-dependent pad truncation instead of rejection.

## FND-164288 — wots_c_sign and wots_c_pubkey_gen omit runtime sk_seed length checks

- Severity: **low** · Reviews: 4
- Full record: [FND-164288](https://shrincs.review/findings/FND-164288/)

wots_c_pubkey_gen (L882-916) and wots_c_sign (L918-959) annotate sk_seed: Bytes[16] but never check its length; PRF (L497-513) hashes it with no length prefix. Direct calls accept 0, 1, 15, 17, or 100-byte seeds and return a key or 514-byte signature that verifies against the derived key.

### What is happening

Neither function checks the seed length at run time. Python does not enforce type annotations, so a direct call with a zero-length, short or overlong seed raises no error. Key generation and signing still return a 16-byte public key and a 514-byte signature. The two agree with each other: the key recovered from the signature equals the generated key for the same wrong-length seed, so the non-16-byte seed works instead of being rejected.

### Why it matters

Full signing derives a 16-byte seed first, so the protocol and unforgeability are unaffected. The deviation is in the standalone component contract, matching companion omissions already filed for this implementation for signature and message-digest lengths and for top-level seed slicing. The signature verifier asserts its signature length; these two helpers enforce neither signature nor seed length.

## FND-246194 — Stateless signer helpers in impl/shrincs.py omit runtime sk_seed length checks

- Severity: **low** · Reviews: 3
- Full record: [FND-246194](https://shrincs.review/findings/FND-246194/)

All nine stateless signer helpers in impl/shrincs.py and bip-XXXX.md annotate sk_seed: Bytes[16] without runtime length checks. Direct calls with 0-, 15-, 17-, or 100-byte seeds return verifying keys and signatures without raising; b'' hashes public inputs only.

### What is happening

In `impl/shrincs.py` and `bip-XXXX.md`, none of these nine stateless helpers checks `len(sk_seed) == 16` at run time, though four assert index or height bounds. Python ignores type annotations at run time and `PRF` hashes `sk_seed` without length framing, so direct calls with 0-, 15-, 17-, or 100-byte seeds never raise. Every wrong-length seed silently returns distinct 16-byte keys/nodes and standard-sized signatures (560 to 5,776 bytes) that verify against the same-seed key or root.

### Why it matters

Top-level `shrincs_keygen` and `shrincs_sign` slice 16-byte seeds from compliant inputs, so full SHRINCS unforgeability holds for top-level callers. Still, `slh_dsa_sign` matches FIPS 205 Algorithm 22 (`bip-XXXX.md`, line 95); a wrapper passing `b""` gets a verifying root and signatures whose every secret preimage depends on public inputs alone.

## FND-261280 — fxmss_node, fxmss_sign, and fxmss_pubkey_from_sig omit runtime sk_seed and pk_seed length checks

- Severity: **low** · Reviews: 3
- Full record: [FND-261280](https://shrincs.review/findings/FND-261280/)

In impl/shrincs.py and bip-XXXX.md, fxmss_node, fxmss_sign, and fxmss_pubkey_from_sig annotate sk_seed and pk_seed as Bytes[16] with no runtime length checks. Direct calls accept 0-, 15-, 17-, and 100-byte seeds and emit self-consistent roots and recovering signatures.

### What is happening

None of the three functions checks at runtime that `sk_seed` or `pk_seed` is 16 bytes. Python does not enforce `Annotated` length hints, and the downstream hash helpers concatenate `pk_seed`, 48 zero bytes, the serialized node address, and `sk_seed` without length framing. Direct calls with 0-, 15-, 17-, or 100-byte seeds raise no error and return agreeing roots and recovering signatures. An empty `sk_seed` derives every leaf's secrets solely from public inputs; a non-16-byte `pk_seed` breaks 64-byte SHA-256 block alignment across every tree and grinding hash call.

### Why it matters

Top-level keygen, signing, and verification slice 16-byte seeds from valid keys, so compliant top-level unforgeability is unaffected. This is a low-severity defence-in-depth gap for direct callers and differential harnesses invoking the standalone stateful tree helpers.

## FND-274983 — Reference H_msg_sf does not enforce the 16-byte randomiser length

- Severity: **low** · Reviews: 3
- Full record: [FND-274983](https://shrincs.review/findings/FND-274983/)

In the pinned Python reference implementation, H_msg_sf annotates R as Bytes[16] but performs no length check; a 15- or 17-byte randomiser shifts the public-seed field and silently changes the digest. PRF_msg_sf always emits 16 bytes, so the specified sign and verify paths are unaffected.

### What is happening

The body contains no check on the randomizer length. The annotation is documentation only, and the function hashes whatever byte string it is given. A randomizer one byte short or one byte long shifts the public seed and every following field by one byte, so the digest silently differs from the canonical layout instead of being rejected.

### Why it matters

The specified sign and verify paths always pass exactly 16 bytes: the randomizer derivation truncates its output to 16 bytes, and verification slices 16 bytes from the signature header. So signatures produced through those paths are unaffected. The gap only matters for direct callers, test harnesses, and independent implementations that expect a malformed randomizer to be rejected rather than hashed.

## FND-276294 — slh_dsa_verify accepts non-16-byte pk_seed and sl_root and reaches hypertree_verify

- Severity: **low** · Reviews: 3
- Full record: [FND-276294](https://shrincs.review/findings/FND-276294/)

No pk_root or key parser exists: the 48-byte key is pk_seed || sl_root || sf_root; shrincs_verify rejects non-48-byte keys before slicing 16/16/16. slh_dsa_verify/slh_dsa_sign omit runtime 16-byte checks on pk_seed/sl_root; 15-, 17-, 32-byte values pass and slh_dsa_verify calls hypertree_verify.

### What is happening

This concerns the standalone SLH-DSA entry points in the reference implementation and pseudocode, not the scheme. Both annotate pk_seed and sl_root as 16 bytes but do not check their lengths. Direct verify calls with a valid 5,776-byte signature and 15-, 17-, or 32-byte fields proceed through message hashing and FORS recovery to the hypertree call; direct signing also accepts them. Only the outer verifier enforces the 48-byte total and fixed slices.

### Why it matters

Callers through the top-level verifier or node implementation are protected by the 48-byte gate. Direct callers of the standalone component, defined as the standard algorithms, get no rejection of wrong field lengths; variable-length fields shift hash prefix boundaries and reach the hypertree stage. No signature forgery or acceptance follows at the top-level boundary.
