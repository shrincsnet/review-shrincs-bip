# Recorded evidence — Clarify node-position tuple order and state the baselines behind the BIP's computed metrics

Question: Should the spec state which element comes first in a custom shape's leaf position, and should the BIP draft state the baselines behind its templated metrics?

## FND-268018 — A node position is (height, index) for custom shapes but (index, height) for leaf selection

- Severity: **informational** · Reviews: 3
- Full record: [FND-268018](https://shrincs.review/findings/FND-268018/)

SHRINCS.md defines a custom shape leaf position as (height, index) and requires its leaf selection function to be a bijection to those leaf nodes, while the prescribed leaf-selection function computes the position (index, height). No sentence says which order a custom function must return.

### What is happening

The word position carries opposite orders in the two places, and no sentence
reconciles them. A custom shape implementer must supply the function, so the
choice is unavoidable: follow the leaf node definition and return height
first, or follow the named function and return index first. One pinned
reimplementation already chose height first.

### Why it matters

Verification does not depend on the shape, so signatures are judged the same
either way. The risk is inside the signer: a caller shaped like the signing
function unpacks index first, so a height-first custom function hands it a
swapped pair, which usually names no leaf of the tree and fails. The fix is
one sentence, but today two careful readers can implement opposite returns.

## FND-148210 — Packaging bip-XXXX.md strips impl/meta and leaves 35 templated CONST metrics unverifiable

- Severity: **informational** · Reviews: 3
- Full record: [FND-148210](https://shrincs.review/findings/FND-148210/)

make bip-shrincs deletes bips/bip-XXXX/impl/meta after pydoc_insert.py populates 39 CONST placeholders (35 unique symbols) exclusively from impl.meta, leaving comparison ratios, compression tables, and probability bounds without stated baselines or formulas in bip-XXXX.md.

### What is happening

Of the 78 templated placeholders across 66 unique names in the specification, 35 unique names (39 occurrences) exist only in the deleted metadata package. The BIP text omits several underlying inputs and formulas needed to verify them, including ML-DSA-44 key and signature sizes, SLH-DSA-SHA2-128s baseline compression counts and public key size, the SHA-256 compression-counting formulas behind the performance tables, and the block-rate assumptions behind the 200-year budget share.

### Why it matters

Informational severity. Normative cryptographic constants remain defined in the packaged reference implementation, so consensus and interoperability are unaffected. Independent BIP reviewers cannot verify 35 derived performance and comparison figures from the packaged BIP draft alone without consulting the external drafting repository.
