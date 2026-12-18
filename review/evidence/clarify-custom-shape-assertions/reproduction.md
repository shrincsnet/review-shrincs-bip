# Reproduction — Separate universal custom-shape rules from shape-specific assertions

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `SHRINCS.md`

## Cited source locations

- `SHRINCS.md:2352-2368` (`fxmss_node: enumeration assertion versus structural assertions`) — FND-065125
- `SHRINCS.md:2296-2312` (`Leaf selection function contract and validity rules for structures`) — FND-065125
- `SHRINCS.md:3046-3056` (`Key generation's structure validation`) — FND-065125
- `SHRINCS.md:2170-2178` (`The verifier is agnostic to leaf positions`) — FND-065125
- `SHRINCS.md:3442` (`Footnote: the 64-bit node-index bound exists to keep a fixed-width encoding`) — FND-065125

## Suggested fix for FND-065125

Update the affected specification text, proof argument, or implementation logic to close the gap described above and add regression checks covering the failing boundary.
