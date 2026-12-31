# Recorded evidence — Fix count_target_sum_messages hang and ValueError when log_w divides 128

Question: Should count_target_sum_messages use a single num_messages_sum call when no padding bits remain, instead of looping 2**log_w times?

## FND-366591 — StatefulParameterSet count_target_sum_messages hangs at divisor widths and crashes at log_w 128

- Severity: **low** · Reviews: 2
- Full record: [FND-366591](https://shrincs.review/findings/FND-366591/)

When log_w divides128, count_target_sum_messages sums2**log_w calls with chain_count-1 chains instead of one call with chain_count chains. The single call is exact for every integer target; the loop needs2**64 terms at64 and at128 passes l1=0, so target0 raises ValueError instead of1.

### What is happening

When log_w divides 128, pad_bits=0 and trail_bits=log_w, so w=2**log_w and the sum is a convolution over trailing digits. Multiplying generating polynomials shows it equals num_messages_sum(w, chain_count(), target) for every integer target, including negative or out-of-range targets where both are zero. The loop sums 2**log_w terms: at log_w 32 or 64 that is 2**32 or 2**64 calls and hangs; at log_w 128 chain_count=1 so each term has l1=0; target 0 immediately raises ValueError from comb(-1,-1) instead of returning 1, target 1 raises on its second term; constant_sum only after 2**127 terms. The single call has l1=1 and returns 1 for targets 0 through w-1 and 0 otherwise without that crash.

### Why it matters

These divisor widths are accepted model inputs; log_w 32 and 64 are unusable and log_w 128 crashes on in-range targets despite a one-call exact count. Shipped log_w=4 uses 16 terms, so published constants are unaffected; no security or interoperability property changes.
