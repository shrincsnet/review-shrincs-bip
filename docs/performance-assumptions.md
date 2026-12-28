# Performance cost assumptions

This note states the assumptions behind the SHA-256 compression counts quoted in the Performance section of the specification. The same wording should be mirrored beside the compression-count table and beside the maximum-depth 509 (stateful) and 2792 (stateless) statements.

## Cached pk_seed midstate

Every tweakable hash begins with a 64-byte block made of `pk_seed` followed by 48 zero bytes. The quoted counts assume this first block is absorbed once and its SHA-256 midstate is cached and reused for every later call.

Caching is an optional optimisation, not a consensus requirement: it never changes any output. An implementation that does not cache pays one extra compression per tweakable hash call, so it will exceed the exact counts in the tables.

## Constant-sum, complete-path signatures only

The stateful verification range of 255-509 compressions applies only to candidate signatures that:

1. have a well-formed length and leaf index,
2. carry a counter whose derived chain indexes add up to the required constant sum, and
3. therefore reach the final root comparison.

## Cheaper rejections (not part of the 255-509 range)

| Candidate | Cost |
|-----------|------|
| Bad length or leaf index | 0 compressions (rejected before any hashing) |
| Counter whose chain indexes do not add up to the constant sum | about 5 compressions (4 for the message hash plus 1 for the grind hash) |

These early rejections are cheaper than the minimum of the stated range and are intentionally excluded from it.
