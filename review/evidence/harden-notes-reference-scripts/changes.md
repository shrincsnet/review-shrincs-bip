# Changes and sources — Add missing input validation to the notes' Python and C++ reference tools

slh_dsa_sign and slh_dsa_verify accept a 256-byte ctx and encode 0x0100. shrincs_sign and shrincs_sf_leaf_select skip the shape and depth checks that keygen performs. The frontier hashsig tool shifts by a negative count for large WOTS+C sets. This PR adds the missing checks so the reference tools fail loudly like the spec.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_reference_input_limits.py` | New test that pins the context, depth, shape and WOTS+C digit limits of the reference implementation, so the notes' tools have a fixed target to match. | [FND-223233](https://shrincs.review/findings/FND-223233/) · [FND-236987](https://shrincs.review/findings/FND-236987/) · [FND-235409](https://shrincs.review/findings/FND-235409/) |