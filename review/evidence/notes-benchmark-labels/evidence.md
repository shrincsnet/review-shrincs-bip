# Recorded evidence — Clarify what the Appendix J and FAEST benchmark numbers measure

Question: Should the benchmark appendix and comparison output state exactly what each timing includes (minimum vs. worst case, with or without witness preparation)?

## FND-260571 — Appendix J calls custom verification worst-case without fixing the PORS path work

- Severity: **informational** · Reviews: 3
- Full record: [FND-260571](https://shrincs.review/findings/FND-260571/)

Appendix J reports 0.11 ms for the 3,100-byte set. The benchmark keeps minimum times without checking the PORS+FP work. Two paths through the verifier with all 97 authentication nodes cost 300 and 305 calls on eight lanes.

### What is happening

This concerns the comparison benchmark only. For the custom set, the timer uses the last signature produced in each signing run. The verifier follows the PORS+FP paths that signature happens to need. Even using all 97 authentication nodes leaves the number of calls on eight lanes variable.

### Why it matters

A reader choosing a verification budget cannot tell whether the reported minimum came from a signature requiring the most work. The difference in calls need not change the rounded time.

## FND-261059 — FAEST whole runs reuse the witness that the signing estimate rebuilds

- Severity: **informational** · Reviews: 2
- Full record: [FND-261059](https://shrincs.review/findings/FND-261059/)

The two FAEST signing columns in compare.out silently change what is timed. The estimate includes computing the witness from the secret. The mean of 300 signatures starts with a ready witness. A reader reproducing the comparison needs both starting conditions.

### What is happening

This concerns the FAEST measurements in the comparison. The heading leaves out a change in what the signer starts with. In bench.c, line 33, the timer starts before the signer computes the witness from the secret. At lines 43-48 every timed signature uses a witness already in memory.

### Why it matters

A reader timing both columns from the secret would perform 300 extra key schedules and block encryptions inside the second timer for each set. The difference between columns cannot isolate the effect of interruptions or the number of tries.
