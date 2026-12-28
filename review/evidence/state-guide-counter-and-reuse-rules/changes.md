# Changes and sources — Fix counter-width, RBF and context reuse rules in the state guide

The guide recommends counter widths with no exhaustion state, which risks wrap-around reuse. It never requires a fresh counter for each RBF replacement. It omits ctx from the reuse rule and mislabels identical deterministic re-signing as reuse. The PR corrects these rules to match the main spec.

| File | Reason | Findings |
| --- | --- | --- |
| `docs/state.md` | Explains that N stateful signatures need N+1 states, so the 1-byte and 2-bit counter recommendations now reserve an exhausted value or use 9 and 3 bits. | [FND-005913](https://shrincs.review/findings/FND-005913/) |
| `docs/state.md` | Requires a fresh, pre-committed counter for every RBF replacement and limits the no-consequence assurance to reuse after confirmation or keys with no received UTXOs. | [FND-125861](https://shrincs.review/findings/FND-125861/) |
| `docs/state.md` | Adds the signing context to the reuse rule and stops calling an identical deterministic retry state reuse. | [FND-157694](https://shrincs.review/findings/FND-157694/) |