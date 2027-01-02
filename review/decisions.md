# Proposal & Decision Index — `SHRINCS/shrincs-bip`

| Bucket | Slug | Severity | Findings | Title / Question | Rationale |
| --- | --- | --- | --- | --- | --- |
| `draft_pr` | `fors-pubkey-invariance-tests` | informational | FND-375353 | Add FORS public-key invariance and tree-root unit tests | This is a specific, self-contained test addition that can be verified by running the suite. It touches a different repository and subsystem than the docs finding, so it is a separate PR. |
| `draft_pr` | `state-compressed-counter-block-safety` | informational | FND-375356, FND-385343 | Add atomic-update and integrity rules for compressed counter blocks in state.md | Both findings target the same paragraph of the same file and describe complementary robustness gaps in compressed counter storage. Merging them gives one small, reviewable docs PR instead of two overlapping edits. |
