# Reproduction — Reject invalid argument types and ranges in the parameter-analysis helpers and public-key extraction

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/meta/common.py`
- `impl/meta/stateful_params.py`
- `impl/meta/stateless_params.py`
- `tests/unit/test_input_validation.py`

## Cited source locations

- `impl/meta/common.py:5-23` — FND-366054
- `impl/meta/stateful_params.py:8-20` — FND-366054
- `impl/shrincs.py:16-23` — FND-366054
- `bip-XXXX.md:545-550` — FND-366054
- `impl/meta/stateless_params.py:11-17` (`wots_tw_chain_counts @lru_cache(maxsize=None) with log_w: int; float 4.0 misses bare-int key and rai`) — FND-366598
- `impl/meta/stateless_params.py:32-35` (`wots_tw_chain_costs @lru_cache(maxsize=256) keyed by (message, log_w); equal float log_w hits int ca`) — FND-366598
- `impl/meta/stateless_params.py:45-60` (`wots_tw_checksum_index_avg @lru_cache(maxsize=None) keyed by (log_w,l1,l2); equal float log_w hits i`) — FND-366598
- `impl/meta/stateless_params.py:98-110` (`compute_sigma definition and L105 division by Decimal(leaves)`) — FND-371404
- `impl/meta/stateless_params.py:123-130` (`StatelessParameterSet.__post_init__ and sigma() call passing 2**self.h`) — FND-371404
- `impl/meta/stateless_params.py:267-271` (`qhitprob definition: p=1/Decimal(leaves), return comb(qs,r)*p**r*(1-p)**(qs-r)`) — FND-371419
- `impl/meta/stateless_params.py:283-291` (`compute_sigma_bhk19 reference caller context (uncalled)`) — FND-371419
- `impl/shrincs.py:1732-1742` — FND-356212
- `bip-XXXX.md:482-518` — FND-356212
- `bip-XXXX.md:3072-3087` — FND-356212
- `impl/shrincs.py:171-181` — FND-356212

## Suggested fix for FND-366054

Reject non-int arguments at each entry point: a __post_init__ on StatefulParameterSet requiring type(log_w) is int and a permitted range, plus a type check in both helpers; the ceildiv asserts vanish under python -O.

## Suggested fix for FND-366598

Use `@lru_cache(..., typed=True)` on these helpers, or validate that
`log_w` is an exact `int` (not a bool/float) before cache lookup, and raise a
consistent error for invalid widths.

## Suggested fix for FND-371404

Add an entry validation that leaves is a positive integer, raising ValueError for zero, negative, or non-integer leaf counts before entering the local Decimal context, or validate it in every wrapper that calls the estimator.

## Suggested fix for FND-371419

Check that the leaf count is a positive integer at the start of the helper and raise ValueError otherwise; optionally add explicit non-negative and ordered checks for the budget and hit count so all inputs fail uniformly.

## Suggested fix for FND-356212

Check at entry that the argument is a byte string of length 82 and reject other types with a type error before slicing, mirroring the verifier's explicit length checks. No scheme change is needed, because the annotations already place the requirement on callers.
