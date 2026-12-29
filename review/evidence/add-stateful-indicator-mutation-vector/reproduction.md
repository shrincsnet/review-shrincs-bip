# Reproduction — Add verify.csv rows that change only the stateful indicator byte

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `tests/unit/test_stateful_indicator_retag.py`

## Cited source locations

- `notes/000011-bitcoin-upgrade/scripts/vectors/verify.csv:1-157` — FND-206702
- `notes/000011-bitcoin-upgrade/scripts/vectors/verify.csv:86-98` — FND-206702
- `notes/000011-bitcoin-upgrade/scripts/vectors/generate.py:102-120` — FND-206702
- `notes/000011-bitcoin-upgrade/scripts/vectors/verify.c:105-131` — FND-206702
- `notes/000011-bitcoin-upgrade/scripts/vectors/faults.py:81-88` — FND-206702
- `notes/000011-bitcoin-upgrade/14-testing.md:17-27` — FND-206702
- `bip-XXXX.md:3250-3266` — FND-206702
- `bip-XXXX.md:3296-3320` — FND-206702

## Suggested fix for FND-206702

Add a verify.csv row that takes a valid 548-byte stateful signature and changes only its first byte to 0x00 or 0x02, keeping length and body. The expected result is false because the new height requires another length; a 0xfd row covers the adjacent height.
