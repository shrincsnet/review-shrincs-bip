# Changes and sources — Stop the stateless signer from recovering an unused fifth XMSS root

The signer computes a fifth XMSS root and discards it, spending at least 55 hash calls. That work is also missing from the spec's signing cost calculator. The PR removes the extra recovery and checks that signature bytes are unchanged.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_hypertree_sign_cost_model.py` | Pins the cost calculator's per-layer cost, which already counts only (layers - 1) root recoveries; the signer change itself is not made here. | [FND-028041](https://shrincs.review/findings/FND-028041/) |