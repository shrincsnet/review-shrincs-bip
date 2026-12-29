# Changes and sources — Align the reference implementation's cost model, comments and error boundaries with the spec

hypertree_sign does an extra top-layer xmss_pubkey_from_sig whose result is discarded, which the performance model and FIPS 205 Algorithm 12 do not count. The stateful parameter helper mislabels F iterations and PRF starts as checksum and message chains. Its failing-target range also omits the symmetric upper tail 431..480. This PR makes the code, comments and model agree.

| File | Reason | Findings |
| --- | --- | --- |
| `impl/meta/stateful_params.py` | Relabel the four sign-cost comments: constant_sum counts hash-chain iterations and chain_count counts chain-start PRF calls, since WOTS+C has no checksum chains. | [FND-151100](https://shrincs.review/findings/FND-151100/) |
| `impl/meta/stateful_params.py` | Document that the grinding failure probability rounds to 1.0 (and expected attempts raise ZeroDivisionError) for targets 0..49 and 431..480 plus out-of-range targets, with 50..430 finite. | [FND-145051](https://shrincs.review/findings/FND-145051/) |
| `tests/unit/test_stateful_params_boundaries.py` | Add a test covering both failing tails, the symmetric counts, and the finite 50..430 region. | [FND-145051](https://shrincs.review/findings/FND-145051/) |