# Changes and sources — Separate universal custom-shape rules from shape-specific assertions

The text treats shape-specific assertions as universal geometry, so a spec-compliant custom shape would be rejected. The PR splits the rules into those required for all shapes and those that apply only to particular shapes, and adds a test vector.

| File | Reason | Findings |
| --- | --- | --- |
| `SHRINCS.md` | Separates universal custom-shape checks from checks that only apply to the unbalanced shape, so compliant custom shapes are not rejected. | [FND-065125](https://shrincs.review/findings/FND-065125/) |