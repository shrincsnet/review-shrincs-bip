# Recorded evidence — Document where pk_seed is zero-padded and where it is used raw

Question: Should the spec state that zero-padding of pk_seed applies only to tweakable hash inputs, and that the signing randomness function and the message digest use the raw 16-byte seed?

## FND-071234 — The pk_seed padding rule never names its exceptions: the randomness and digest hashes use the raw seed

- Severity: **informational** · Reviews: 2
- Full record: [FND-071234](https://shrincs.review/findings/FND-071234/)

The padding rule says pk_seed is zero-padded to 64 bytes in most cases but never lists the exceptions. The signing randomness function hashes pk_seed raw as opt_rand and the message digest hashes it raw in both SHA-256s; uniform padding then computes different digests than the reference.

### What is happening

The padding section never says which inputs are padded and which are raw: "in most cases" is the only scoping, and no exception list appears anywhere. The pseudocode shows raw uses beside the padded ones: the signing randomness function takes pk_seed as its raw 16-byte opt_rand inside an HMAC message, and the message digest hashes pk_seed raw in both SHA-256 inputs. An implementer who pads uniformly computes different randomizers and digests than the reference, and nothing marks the raw uses as deliberate exceptions.

### Why it matters

An implementer trap, not a security break. Raw and padded forms never agree, so a uniformly padded implementation produces signatures no conforming verifier accepts; the divergence surfaces only after digest code is written and tested against the reference. The fix costs one sentence listing the exceptions.
