# Changes and sources — Add a negative signature vector set to R1

The generator only emits valid signatures, so verifiers that mask leaf_index, ignore corrupted chain values under a valid grinding counter, or mishandle 1- and 255-byte contexts can pass the suite. Add a signatures_invalid.csv with fingerprint, and extend the context-binding tests.

| File | Reason | Findings |
| --- | --- | --- |
| `tools/gen_test_vectors.py` | Adds a generator that builds and writes signatures_invalid.csv (with fingerprint), covering leaf_index high bits, corrupted chains with an intact counter, and context-length mismatches, asserting each is rejected. | [FND-149706](https://shrincs.review/findings/FND-149706/) · [FND-153714](https://shrincs.review/findings/FND-153714/) · [FND-197836](https://shrincs.review/findings/FND-197836/) |
| `tests/unit/test_negative_vectors.py` | Rebuilds the negative vectors in memory, checks every row fails verification, and checks that each required category is present. | [FND-149706](https://shrincs.review/findings/FND-149706/) · [FND-153714](https://shrincs.review/findings/FND-153714/) · [FND-197836](https://shrincs.review/findings/FND-197836/) |