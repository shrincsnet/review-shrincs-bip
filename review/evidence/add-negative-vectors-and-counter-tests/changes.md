# Changes and sources — Add negative test vectors and WOTS+C counter/index-map tests

The current vectors and tests only exercise valid cases, so a mutated grinding counter, boundary counters 65,534/65,535, invalid structure encodings, or a bit-permuted index map would all go undetected. This PR adds negative vectors and targeted unit tests for these cases.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_negative_and_counter_cases.py` | New tests for invalid structures in keygen and sign, tampered counters, the 65,534 and exhausted counter boundaries, and exact digest-to-index mapping. | [FND-147811](https://shrincs.review/findings/FND-147811/) · [FND-153877](https://shrincs.review/findings/FND-153877/) · [FND-196726](https://shrincs.review/findings/FND-196726/) · [FND-283050](https://shrincs.review/findings/FND-283050/) |
| `tests/integration/test_sign_verify.py` | Flip bits in the two grinding counter bytes (offsets 144 and 159) during the tamper test. | [FND-153877](https://shrincs.review/findings/FND-153877/) |