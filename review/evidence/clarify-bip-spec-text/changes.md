# Changes and sources — Clarify node-position tuple order and state the baselines behind the BIP's computed metrics

Custom shapes define a leaf position as (height, index), but the named leaf-selection function returns (index, height), and nothing says which order a custom function must use. Separately, packaging bip-XXXX.md removes impl/meta, so comparison ratios, compression counts and probability bounds appear without the baselines or assumptions that produced them. Add explicit sentences and footnotes.

| File | Reason | Findings |
| --- | --- | --- |
| `SHRINCS.md` | State the ML-DSA-44 and SLH-DSA-SHA2-128s key and signature sizes behind the size ratios, and the blocks-per-day and days-per-year assumptions behind the 200-year budget figure. | [FND-148210](https://shrincs.review/findings/FND-148210/) |
| `impl/meta/__init__.py` | Document the comparison baselines next to the ratio calculations so the templated numbers can be checked. | [FND-148210](https://shrincs.review/findings/FND-148210/) |