# Reproduction — Fix Decimal precision and underflow in forgeryprob and qhitprob

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `impl/meta/stateless_params.py`
- `tests/unit/test_stateless_params_precision.py`

## Cited source locations

- `impl/meta/stateless_params.py:272-275` (`forgeryprob: base case only k == 1 and recursive k-1 step, evaluated in default decimal context`) — FND-366949
- `impl/meta/stateless_params.py:80-110` (`sigma_context 232 digits and compute_sigma using localcontext(sigma_context)`) — FND-366949
- `impl/meta/stateless_params.py:264-291` (`qhitprob, forgeryprob, sigmalimit, donelimit, compute_sigma_bhk19`) — FND-369535
- `impl/meta/stateless_params.py:80-110` (`sigma_context and compute_sigma`) — FND-369535

## Suggested fix for FND-366949

Run `forgeryprob` inside `localcontext(sigma_context)`, or derive precision from `a` and `k`. Alternatively compute the base from exact integer arithmetic or `Decimal` power with enough precision, and never let a rounded base of exactly one produce a zero forgery probability.

## Suggested fix for FND-369535

Compute the binomial term in log space, or wrap qhitprob and compute_sigma_bhk19 in a local context with a much lower Emin (for example -10**7), or both.
