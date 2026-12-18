# Changes and sources — Align the security analysis H_grind definition with the specified 116-byte input

The analysis defines and proves domain separation for a 112-byte H_grind, while the spec and reference code use a 116-byte one. The PR updates the analysis sections, appendix and figure to match the spec and re-checks the length-disjointness table.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/unit/test_h_grind_input_layout.py` | Pins the H_grind hash input to 116 bytes (8 zero bytes before the 2-byte counter) so the security analysis document can be corrected against a tested reference. | [FND-017745](https://shrincs.review/findings/FND-017745/) |