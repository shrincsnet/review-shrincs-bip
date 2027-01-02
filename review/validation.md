# Verification & Combined Compatibility — `SHRINCS/shrincs-bip`

Pinned commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0`

## Per-Proposal Sandbox Checks

| Branch | Files changed | Lines (+/-) | Command | Result |
| --- | --- | --- | --- | --- |
| `proposal/fors-pubkey-invariance-tests` | 1 | +89/-0 | `python3 -m unittest discover -s tests/unit -t .` | PASS |
| `proposal/state-compressed-counter-block-safety` | 2 | +76/-0 | `python3 -m unittest discover -s tests/unit -t .` | PASS |

## 3-Way Combined Merge Check

- Status: **CLEAN**
- Detail: All 2 proposal branches combined cleanly onto pinned main (3 total files touched).
- Combined changed files (3): `bip-XXXX/docs/state-compressed-blocks.md`, `tests/unit/test_fors.py`, `tests/unit/test_state_compressed_blocks_doc.py`
