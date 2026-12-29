# Recorded evidence — Align the reference implementation's cost model, comments and error boundaries with the spec

Question: Should hypertree_sign skip the unused top-layer public-key recomputation, and should the stateful parameter helper's comments and failure-range description be corrected to match the actual behaviour?

## FND-153076 — hypertree_sign runs redundant top-layer xmss_pubkey_from_sig absent from sign_avg

- Severity: **informational** · Reviews: 2
- Full record: [FND-153076](https://shrincs.review/findings/FND-153076/)

In SHRINCS/shrincs-bip at aba7b302, hypertree_sign calls xmss_pubkey_from_sig on all 5 layers including top layer j = 4 and discards the result, adding 286.12 average SHA-256 compressions omitted by StatelessParameterSet._metrics sign_avg and FIPS 205 Algorithm 12.

### What is happening

Inside the five-layer loop of `hypertree_sign`, line 1159 calls `xmss_pubkey_from_sig` unconditionally on every iteration, including the top layer `j = 4`, and then discards the returned root when the loop ends. The reference script therefore performs five root-recovery calls per signature instead of four.

### Why it matters

The extra top-layer call does not change the output signature or weaken security, and it adds about 286 compressions (64 minimum, 529 maximum), which is 0.017 percent of the total signing cost. Even so, the normative reference code disagrees with both the performance model and Algorithm 12's top-layer omission, and the 255 figure mentioned in the question understates the real overhead of 286.12 compressions.

## FND-151100 — stateful_params.py mislabels WOTS+C F iterations and PRF starts as checksum and message chains

- Severity: **informational** · Reviews: 2
- Full record: [FND-151100](https://shrincs.review/findings/FND-151100/)

In impl/meta/stateful_params.py (L136-137, L156-157), uxmss_sign_compressions and bxmss_sign_compressions label self.constant_sum() as checksum chains and self.chain_count() as message chains, even though WOTS+C has no checksum chains and those terms count F steps and PRF calls.

### What is happening

The stateful one-time signature scheme eliminates checksum chains completely by grinding a counter until the message digits reach a fixed sum. During signing, the algorithm performs one pseudorandom call per chain to derive its secret starting point, and then performs a total number of hash-chain steps equal to the fixed constant sum across those chains. Calling those two terms checksum chains and message chains misdescribes what both numbers count.

### Why it matters

The arithmetic sum itself is correct (`240 + 32 = 272` compressions), so generated performance tables are unaffected. However, the misleading inline comments can confuse reviewers auditing the cost model against the signing routine.

## FND-145051 — ZeroDivisionError boundary omits symmetric upper tail 431..480

- Severity: **informational** · Reviews: 3
- Full record: [FND-145051](https://shrincs.review/findings/FND-145051/)

Confirms MIS-002913 overturning GRV-091232: for 32 uniform 4-bit digits, counts are symmetric about 240, so count(431)=count(49)<=2^74 and valid targets 431..480 (plus out-of-range targets) also raise ZeroDivisionError, refuting 'target <= 49' / 'largest target is 49'.

### What is happening

The count distribution of 32 uniform 4-bit digits over `0..480` is symmetric around `240`, a property `impl/meta/common.py` lines 12-18 explicitly mirror. Therefore `count(431) = count(49) = 14,251,865,117,702,916,002,880 <= 2**74`, so every valid target in `431..480` also rounds `r` to `1.0` and raises `ZeroDivisionError`, as do all out-of-range targets (`< 0` or `> 480`). Within `0..480`, the failing set is `0..49` union `431..480` (100 targets, largest `480`), not `target <= 49`.

### Why it matters

No runtime error occurs at the pinned parameter set, which only evaluates `constant_sum() = 240`. However, the audited record misstates the answer to the explicit boundary question by omitting half of the failing valid targets.
