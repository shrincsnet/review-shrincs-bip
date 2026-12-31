# Recorded evidence — Reject invalid argument types and ranges in the parameter-analysis helpers and public-key extraction

Question: Should the parameter-estimation helpers and shrincs_pubkey_from_seckey validate their arguments instead of silently accepting floats, bools, negative leaf counts or non-bytes input?

## FND-366054 — impl/meta common.py helpers and StatefulParameterSet do not enforce their int annotations

- Severity: **low** · Reviews: 2
- Full record: [FND-366054](https://shrincs.review/findings/FND-366054/)

sha256_compressions returns a float (nan for nan/inf) from a float size and 1 from True/False; num_messages_sum raises TypeError for floats but reads bools as 0/1; StatefulParameterSet has no type check: 4.0 gives float metrics and late TypeError, 3.5 changes values, True builds a 128-chain set.

### What is happening

Python does not enforce annotations, so these are documentation. A float size returns a float count from sha256_compressions (55.5 gives 1.0) and nan or inf gives nan; only a string or None raises. num_messages_sum rejects floats, but coerces bools: w=True and l1=True give 0, p=True equals p=1, and w=False divides by zero. StatefulParameterSet accepts any log_w: 4.0 returns correct values as floats from eight methods and TypeError or AttributeError from six, 3.5 returns different values, True is read as a one-bit chain width giving a complete 128-chain integer set, and nan or False fail only on two bare asserts in ceildiv that python -O removes, after which nan reaches signature_size.

### Why it matters

impl/meta is an offline parameter model and every caller in the pinned tree passes an int, so no shipped path is affected. A tool driving it from configuration instead gets a late crash or a float or nan count.

## FND-366598 — lru_cache without typed=True lets float log_w reuse integer WOTS-TW cache entries

- Severity: **low** · Reviews: 3
- Full record: [FND-366598](https://shrincs.review/findings/FND-366598/)

After chain_counts(4), chain_costs(bytes(16),4.0) and checksum_index_avg(4.0,32,3) hit integer cache entries and return cached results; chain_counts(4.0) misses and raises AttributeError. Empty cache raises for all three; typed=True or int validation fixes cache-order dependence.

### What is happening

This finding is about the Python helper module, not SHRINCS itself. Python
considers integer `4` and float `4.0` equal with the same hash. After an
integer call fills the cache, `wots_tw_chain_costs(bytes(16), 4.0)` and
`wots_tw_checksum_index_avg(4.0, 32, 3)` hit the integer cache entries and
return the previously computed result without running their bodies. In
contrast, `wots_tw_chain_counts(4.0)` misses because its single integer
argument uses a bare-int cache key while the float uses a different key; it
runs the body and raises `AttributeError` on `bit_length`.

### Why it matters

Whether a float width is accepted depends on which helper and cache entries
were called earlier. A parameter script can pass in one run and fail in
another, hiding an invalid non-integer `log_w`; with an empty cache all three
calls fail (`AttributeError` or `TypeError` from `range`). The inconsistent
cache behavior undermines reproducible validation of parameter sets.

## FND-371404 — compute_sigma accepts negative leaf counts and can return values above one or overflow

- Severity: **low** · Reviews: 3
- Full record: [FND-371404](https://shrincs.review/findings/FND-371404/)

compute_sigma has no leaves>0 guard: negative leaves flip the L105 base above one; -2**45 returns1.57e-40, -1000 returns a value above1 (adjusted exponent582579), and -10 raises decimal.Overflow, never ValueError. Direct callers can receive non-probabilities.

### What is happening

When the leaf count is negative, dividing by a negative Decimal flips the subtraction into addition, so the base exceeds one and exponentiation grows with the signature budget instead of shrinking. The function does not raise ValueError as math.comb does for invalid integer arguments. With the shipped parameters, leaves equal to -2**45 returns 1.57e-40, leaves equal to -1000 returns a number above one with adjusted exponent 582579, and leaves equal to -10 raises decimal.Overflow during exponentiation.

### Why it matters

The estimator is non-normative parameter-search tooling, not the consensus signing path, and normal callers pass positive leaf capacity. A direct caller or search that supplies an unchecked negative leaf count, however, receives a value above one or an unhandled Overflow instead of a validation error. Earlier validation defects in the same tool show that its outputs are consumed as a security estimate gate, so silent non-probability values can mislead a parameter decision.

## FND-371419 — qhitprob accepts negative leaf counts and returns negative or above-one probabilities

- Severity: **low** · Reviews: 2
- Full record: [FND-371419](https://shrincs.review/findings/FND-371419/)

qhitprob has no leaves>0 guard: p=1/Decimal(-10) flips sign; qhitprob(-10,5,1) returns -0.73205 and qhitprob(-10,5,0) returns1.61051, while math.comb rejects only negative qs/r. Direct callers receive out-of-range probabilities instead of ValueError.

### What is happening

A negative leaf count makes the reciprocal p negative, so p raised to the hit count alternates sign and one minus p exceeds one. The helper then returns values outside the probability interval instead of rejecting the input: with leaf count -10, budget 5 and hit count 1 the result is -0.73205, and with hit count 0 it is 1.61051. The standard library binomial coefficient raises ValueError for a negative budget or hit count but cannot catch a negative leaf denominator, so no exception is raised.

### Why it matters

This is reference and parameter-search tooling, not the consensus verification path, and normal callers use positive leaf capacities. A direct caller or search supplying a zero or negative leaf count receives an impossible signed or above-one probability rather than an error, which can corrupt a parameter estimate or gate.

## FND-356212 — Public-key extraction returns non-byte 48-element values for non-byte sequence input

- Severity: **low** · Reviews: 2
- Full record: [FND-356212](https://shrincs.review/findings/FND-356212/)

With a hexadecimal string or integer list, shrincs_pubkey_from_seckey silently returns a 48-character string or 48-element list: its two-slice concatenation has no runtime byte-string check and the output violates the annotated 48-byte type. Byte-string callers are unaffected.

### What is happening

This issue is in the Python reference implementation, not the scheme. The function body only slices and concatenates, with no runtime check that the argument is a byte string. Given a hexadecimal text string or an integer list of at least 82 elements, slicing keeps the input type and addition succeeds, so the function silently returns a 48-character string or 48-element list instead of a 48-byte public key or an error. Entry points that hash these slices fail on the same values.

### Why it matters

The reference implementation is the executable specification that ports copy. A caller keeping a secret key as hexadecimal text or an integer list receives a length-48 value that is not a byte string, with no error; code checking only length can accept or serialize a mangled public key. Callers passing an 82-byte byte string, as the annotations require, are unaffected.
