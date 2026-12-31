# Changes and sources — Reject invalid argument types and ranges in the parameter-analysis helpers and public-key extraction

Several helpers accept values outside their annotated domain and then return wrong numbers or wrong-typed results. Examples are float or bool widths, cache hits across int and float keys, negative leaf counts returning invalid probabilities, and non-bytes secret keys returning 48-element non-byte values. Add explicit entry checks with consistent errors and tests.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/meta/common.py` | sha256_compressions and num_messages_sum now raise explicit errors for non-int (bool, float) arguments, and sha256_compressions rejects negative sizes. | [FND-366054](https://shrincs.review/findings/FND-366054/) |
| `impl/meta/stateful_params.py` | StatefulParameterSet validates in __post_init__ that log_w is an exact int within 1..128. | [FND-366054](https://shrincs.review/findings/FND-366054/) |
| `impl/meta/stateless_params.py` | The WOTS-TW helper caches are now keyed by argument type and validate log_w, so a float width can no longer reuse an integer cache entry; compute_sigma and qhitprob reject non-positive leaf counts. | [FND-366598](https://shrincs.review/findings/FND-366598/) · [FND-371404](https://shrincs.review/findings/FND-371404/) · [FND-371419](https://shrincs.review/findings/FND-371419/) |
| `tests/unit/test_input_validation.py` | Adds tests covering each rejected input and confirming valid inputs still produce the same results. | [FND-366054](https://shrincs.review/findings/FND-366054/) · [FND-366598](https://shrincs.review/findings/FND-366598/) · [FND-371404](https://shrincs.review/findings/FND-371404/) · [FND-371419](https://shrincs.review/findings/FND-371419/) |