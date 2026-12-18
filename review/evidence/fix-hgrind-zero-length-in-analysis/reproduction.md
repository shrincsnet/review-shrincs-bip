# Reproduction — Align the security analysis H_grind definition with the specified 116-byte input

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_h_grind_input_layout.py`

## Cited source locations

- `SHRINCS-Security-Analysis.pdf` (`Section 2.2 H_grind (pp. 7-8, 12), Appendix D.4 Lemma 4.3 (p. 109) & Figure 11 (p. 111)`) — FND-017745
- `SHRINCS.md:1011-1016` (`H_grind definition with zeros(8)`) — FND-017745
- `impl/shrincs.py:480-498` (`H_grind implementation with zeros(8)`) — FND-017745

## Suggested fix for FND-017745

Update `SHRINCS-Security-Analysis.pdf` Section 2.2 (pages 7–8, 12), Appendix D.4 (page 109), and Figure 11 (page 111) from `0^4` (112 bytes, `len = 896`, `0^7`, `W_11`) to `0^8` (116 bytes, `len = 928`, `0^3`, `W_12`) and re-verify the length-disjointness table in `Lemma 4.3`.
