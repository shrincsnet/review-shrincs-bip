# Changes and sources — Add unit tests pinning xmss_node tree_address and fors_sign index mapping

Replacing tree_address with 0 in xmss_node passes all 56 tests while changing signature bytes. A width change applied in both signer and verifier for fors_sign also passes. Add deterministic tests with explicit expected values.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_stateless_internal_mapping.py` | Records addresses during one stateless signing run to pin the tree address used for XMSS nodes in every layer, and checks that the FORS leaves signed match an independent split of the digest into ten 13-bit indices. | [FND-357111](https://shrincs.review/findings/FND-357111/) · [FND-357129](https://shrincs.review/findings/FND-357129/) |