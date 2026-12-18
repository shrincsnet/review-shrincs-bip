# Recorded evidence — Separate universal custom-shape rules from shape-specific assertions

Question: Should the custom-shape guidance stop telling implementers to keep UXMSS-specific spine and depth-zero constraints for every custom FXMSS shape?

## FND-065125 — Spec misclassifies shape-specific assertions as universal custom-shape geometry

- Severity: **medium** · Reviews: 0
- Full record: [FND-065125](https://shrincs.review/findings/FND-065125/)

Guidance for custom FXMSS shapes incorrectly instructs retaining UXMSS-specific spine and depth-zero constraints, which would reject spec-compliant custom shapes, causing a spec/implementation discrepancy.

### What is happening

The specification's guidance for implementing custom FXMSS shapes (SHRINCS.md lines 2355-2360, 2419-2426) incorrectly classifies shape-specific structural assertions (spine constraint for unbalanced shape, depth-zero rejection) as universal geometry checks that must be kept unchanged, which would cause a compliant custom-shape signer to reject spec-valid custom leaf sets and depth-byte encodings.

### Why it matters

This is a spec ambiguity/discrepancy that can cause independent implementations to disagree on the validity of custom shapes, a core interoperability property. The spec permits custom shapes that the prescribed guidance would reject, creating a measurable risk of consensus divergence.
