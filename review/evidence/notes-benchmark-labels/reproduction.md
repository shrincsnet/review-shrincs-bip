# Reproduction — Clarify what the Appendix J and FAEST benchmark numbers measure

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `notes/000011-bitcoin-upgrade/appendices/j-measurements-reading-guide.md`
- `tests/unit/test_benchmark_reading_guide.py`

## Cited source locations

- `notes/000011-bitcoin-upgrade/appendices/j-measurements.md:7-32` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/compare.py:84-282` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/compare.py:411-414` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/hashsig.cpp:150-325` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/hashsig.cpp:388-534` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/hashsig_test.out:1-24` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/search.py:22-115` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/timings.json:5-116` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/compare.out:17-25` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/vectors/verify.c:79-132` — FND-260571
- `notes/000011-bitcoin-upgrade/lean/Spec/Shrincs/Build.lean:7-78` — FND-260571
- `notes/000011-bitcoin-upgrade/lean/Spec/Shrincs.lean:67-72` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/frontier/reconcile.py:100-134` — FND-260571
- `bip-XXXX.md:101-118` — FND-260571
- `bip-XXXX.md:405-451` — FND-260571
- `bip-XXXX.md:2159-2165` — FND-260571
- `bip-XXXX.md:3293-3319` — FND-260571
- `notes/000011-bitcoin-upgrade/scripts/faest/measure.py:64-71` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/faest/bench.c:11-48` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/faest/relations.h:13-305` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/faest/voleith.h:332-439` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/faest/params.py:20-101` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/faest/measure.out:10-14` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/frontier/compare.py:40-288` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/frontier/timings.json:55-128` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/frontier/compare.out:17-53` — FND-261059
- `notes/000011-bitcoin-upgrade/appendices/j-measurements.md:7-30` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/frontier/search.py:22-257` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/frontier/search.out:12-59` — FND-261059
- `notes/000011-bitcoin-upgrade/scripts/frontier/hashsig.cpp:118-470` — FND-261059
- `bip-XXXX.md:103-145` — FND-261059
- `bip-XXXX.md:271-275` — FND-261059
- `bip-XXXX.md:1230-1232` — FND-261059
- `bip-XXXX.md:3058-3067` — FND-261059

## Suggested fix for FND-260571

Describe the custom rows as minima over sampled signatures. To report worst-case work, select and document the path distribution by level and retain the call count alongside the time.

## Suggested fix for FND-261059

Label the first column as including witness preparation and the second as reusing the witness for FAEST. To compare the same work, compute the witness inside both timers or outside both.
