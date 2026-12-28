# Reproduction — State the cached-midstate and constant-sum assumptions behind the cost tables

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `docs/performance-assumptions.md`
- `tests/unit/test_performance_assumptions_doc.py`

## Cited source locations

- `bip-XXXX.md:101-118` (`Performance section and verification compression table`) — FND-165120
- `bip-XXXX.md:289-296` (`Maximum-depth stateful 509 and stateless 2792 compression statements`) — FND-165120
- `bip-XXXX.md:476-479` (`pk_seed padding note: midstate can be cached and reused`) — FND-165120
- `bip-XXXX.md:1016-1020` (`H_grind note: single compression given the cached pk_seed input`) — FND-165120
- `bip-XXXX.md:1224-1232` (`Implementation Notes: padded pk_seed should be absorbed into a cached midstate`) — FND-165120
- `bip-XXXX.md:103-118` — FND-197607
- `bip-XXXX.md:1652-1664` — FND-197607
- `bip-XXXX.md:1820-1832` — FND-197607
- `bip-XXXX.md:3277-3333` — FND-197607
- `bip-XXXX/impl/shrincs.py:825-853` — FND-197607
- `bip-XXXX/impl/shrincs.py:961-988` — FND-197607
- `bip-0363.md:104-119` — FND-197607
- `bip-0363.md:1680-1692` — FND-197607
- `bip-0363.md:1848-1860` — FND-197607
- `bip-0363.md:3320-3376` — FND-197607
- `bip-0363/impl/shrincs.py:828-856` — FND-197607
- `bip-0363/impl/shrincs.py:964-991` — FND-197607

## Suggested fix for FND-165120

State the cached `pk_seed`-midstate assumption in the Performance section next to "SHA-256 compression counts" (lines 103-106) and alongside the 509/2792 sentences (lines 295-296), and say whether caching is required or an optional optimisation.

## Suggested fix for FND-197607

State in the Performance section that the stateful range covers only candidate signatures whose counter yields the constant sum and whose verification reaches the root comparison, and either exclude malformed and non-constant-sum candidates explicitly or report their lower cost.
