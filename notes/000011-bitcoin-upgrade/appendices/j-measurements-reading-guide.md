# Reading guide for the Appendix J and FAEST timings

This note explains what the benchmark numbers in the measurements appendix and in the comparison output actually measure. It does not change any number.

## Custom hash-based signature verification

* The custom-set rows (for example the 3,100-byte set at 0.11 ms) are **minimum** times taken over the sampled signatures. They are not worst-case figures.
* For the custom set, the timer uses the last signature produced in each signing run. The verifier follows whichever authentication paths that signature happens to need, so the amount of hashing work is not pinned down by the benchmark.
* Even when all 97 authentication nodes are used, the number of hash calls on eight lanes varies with the path shape. The two 97-node paths examined cost 300 and 305 calls.
* To report a worst case, a future run should choose and document the path distribution by level, and print the hash-call count next to each time.

## FAEST signing

The two signing columns in the comparison output start from different states:

* The **estimate** column includes computing the witness from the secret key. The timer starts before the witness is built.
* The **whole-run mean** column (the mean over 300 signatures) reuses a witness that is already in memory, so it excludes witness preparation.

The two columns are therefore not the same work. To compare them directly, compute the witness inside both timers or outside both.
