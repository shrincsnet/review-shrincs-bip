# Changes and sources — State the cached-midstate and constant-sum assumptions behind the cost tables

The 509/2792 and 255-509 figures rely on two assumptions that are not stated where the numbers appear. One is a pre-hashed pk_seed block. The other is that the signature has a constant-sum counter and reaches the root comparison. The PR adds both assumptions next to the tables and says whether caching is required or optional.

| File | Reason | Findings |
| --- | --- | --- |
| `docs/performance-assumptions.md` | Records that the compression counts assume a cached pk_seed midstate (optional optimisation) and that 255-509 covers only constant-sum candidates reaching the root comparison, with cheaper early-rejection costs listed. | [FND-165120](https://shrincs.review/findings/FND-165120/) · [FND-197607](https://shrincs.review/findings/FND-197607/) |
| `tests/unit/test_performance_assumptions_doc.py` | Checks that the note keeps stating the caching assumption, the constant-sum domain, and that the 5-compression rejection cost is below the range minimum. | [FND-165120](https://shrincs.review/findings/FND-165120/) · [FND-197607](https://shrincs.review/findings/FND-197607/) |