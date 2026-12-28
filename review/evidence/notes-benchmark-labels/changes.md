# Changes and sources — Clarify what the Appendix J and FAEST benchmark numbers measure

Appendix J calls the custom verification numbers worst-case, but the benchmark keeps minimum times over sampled signatures without recording the PORS path work. The FAEST signing columns also time different things: one includes witness computation and the other reuses a ready witness. Relabel the rows and columns and report call counts so readers can reproduce the comparison.

| File | Reason | Findings |
| --- | --- | --- |
| `notes/000011-bitcoin-upgrade/appendices/j-measurements-reading-guide.md` | New note stating that the custom-verification timings are minima over sampled signatures, with the 300 and 305 call counts for the 97-node paths, and that the FAEST estimate includes witness preparation while the whole-run mean reuses the witness. | [FND-260571](https://shrincs.review/findings/FND-260571/) · [FND-261059](https://shrincs.review/findings/FND-261059/) |
| `tests/unit/test_benchmark_reading_guide.py` | Checks that the reading guide keeps the minimum-versus-worst-case wording, the call counts, and the witness labels. | [FND-260571](https://shrincs.review/findings/FND-260571/) · [FND-261059](https://shrincs.review/findings/FND-261059/) |