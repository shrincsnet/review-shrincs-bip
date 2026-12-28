# Changes and sources — Stop hardcoding message length and security level in the parameter calculators

verify_compressions assumes an empty ctx and a 32-byte message, so counts are wrong for longer inputs. The stateless version also omits the zeros(4) term. StatelessParameterSet accepts tsec but silently returns 128-bit metrics for 192 or 256. The PR parameterizes the compression count and rejects unsupported tsec values.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/meta/stateless_params.py` | Metrics now take msg_len and ctx_len, compute the message-hash cost instead of a literal 4, count zeros(4) in the outer hash, and reject tsec other than 128. | [FND-154699](https://shrincs.review/findings/FND-154699/) · [FND-151098](https://shrincs.review/findings/FND-151098/) |
| `impl/meta/stateful_params.py` | verify_compressions takes msg_len and ctx_len and computes the message-hash cost instead of a literal 4. | [FND-154699](https://shrincs.review/findings/FND-154699/) |
| `tests/unit/test_message_length_params.py` | Covers the 45-byte stateful and 54-byte stateless thresholds, the 255-byte context case, unchanged defaults, and tsec rejection. | [FND-154699](https://shrincs.review/findings/FND-154699/) · [FND-151098](https://shrincs.review/findings/FND-151098/) |