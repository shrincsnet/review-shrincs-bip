# Recorded evidence — Fix stateless parameter validation and metrics for large log_w

Question: Should StatelessParameterSet reject non-int fields and compute metrics correctly when log_w >= 128, instead of raising ValueError, TypeError or OverflowError, or returning float values?

## FND-356240 — Stateless metrics raise ValueError for every log_w >= 128, including signature_size and keygen

- Severity: **low** · Reviews: 2
- Full record: [FND-356240](https://shrincs.review/findings/FND-356240/)

For every log_w >= 128, count1 = 1 and _metrics calls wots_tw_checksum_index_avg(..., 1, ...), whose base_counts calls num_messages_sum(w, 0, 0). math.comb(-1, -1) raises ValueError, so all seven public accessors, including signature_size and keygen_compressions, fail on a constructed parameter set.

### What is happening

This defect is in the reference parameter calculator, not the signing scheme. For every log_w >= 128, count1 = 1, so _metrics calls wots_tw_checksum_index_avg with l1 = 1 at line 161. That helper calls num_messages_sum(w, 0, 0) at lines 56-57; common.py line 18 evaluates comb(-1, -1) and raises ValueError. Every public accessor raises, including signature_size and keygen_compressions.

### Why it matters

A constructed parameter set with log_w >= 128 returns no metric: every accessor raises ValueError, blocking exact signature size and keygen compression counts at those widths. The shipped parameter uses log_w = 4, so no scheme property or interoperability is affected.

## FND-356247 — StatelessParameterSet accepts floats and bools, yielding float metrics or crashes

- Severity: **low** · Reviews: 2
- Full record: [FND-356247](https://shrincs.review/findings/FND-356247/)

Whole-number floats and bools pass StatelessParameterSet.__post_init__ (checks only h>0, d>0, h%d==0). Float a/k/qs make sigma raise TypeError, float log_w makes metric methods raise AttributeError, float h/d/a yield float metrics (keygen off by 1), and bools silently act as 0/1.

### What is happening

This is about the Python parameter-analysis class, not the scheme. Python comparisons and modulo accept whole-number floats and booleans, so __post_init__ admits h=45.0, d=5.0 and d=True. Float a, k or qs makes sigma raise TypeError; float log_w makes trailing_index_max and the metric methods raise AttributeError; float h, d or a makes signature_size, keygen_compressions and verify_compressions_max return floats, with h=45.0, d=1 returning keygen 2.009027646272307e+16, one above 20090276462723071. Booleans act as 0 or 1: h=45, d=True yields layer count 1, signature_size 3537, keygen 20090276462723071 and verify_compressions_max 712 instead of 5777, 292351 and 2792.

### Why it matters

Configuration and parameter-search code that decodes whole-number floats or booleans gets no construction error, then either an unhandled TypeError or AttributeError, or a silently float or value-changed metric that breaks exact-integer consumers.
