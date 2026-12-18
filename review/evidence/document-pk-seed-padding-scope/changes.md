# Changes and sources — Document where pk_seed is zero-padded and where it is used raw

The padding rule never lists its exceptions. A reader who pads uniformly computes different randomness and digest values than the reference code. The PR scopes the rule in the text and names each raw-seed use.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/shrincs.py` | Docstrings for the message digests and the signing randomness function now say they use the raw 16-byte pk_seed and that padding applies only to the tweakable hashes. | [FND-071234](https://shrincs.review/findings/FND-071234/) |