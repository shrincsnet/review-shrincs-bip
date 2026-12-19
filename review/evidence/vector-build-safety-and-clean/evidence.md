# Recorded evidence — Make default build verify vector fingerprints and make clean remove generated CSVs

Question: Should the default make target verify tracked vector fingerprints instead of silently rewriting them, and should make clean remove generated vectors/*.csv?

## FND-028964 — Default build silently rewrites tracked vector fingerprints and exits zero

- Severity: **informational** · Reviews: 2
- Full record: [FND-028964](https://shrincs.review/findings/FND-028964/)

Answer to ASK-003131: yes. The default target runs the vector generator after tests and lint; it overwrites both tracked fingerprint files in place with no comparison or warning, so a byte-changing edit that passes tests exits zero.

### What is happening

Nothing reads the old fingerprint, compares it with the new one, warns, or
fails when they differ. So an edit that changes generated key or signature
bytes, while tests and lint still pass, is absorbed into the tracked
fingerprints and the build exits zero.

### Why it matters

This is a process hazard, not a scheme break. A contributor can commit an
unintended breaking vector change without any signal from the build itself.
Only inspecting the version-control diff afterwards would reveal it.

## FND-029089 — make clean leaves stale vectors/*.csv hidden from git status

- Severity: **informational** · Reviews: 3
- Full record: [FND-029089](https://shrincs.review/findings/FND-029089/)

make vectors writes vectors/*.csv and rewrites their .fp files; .gitignore ignores the CSVs, and make clean removes only caches and SHRINCS.new.md. After switching commits and cleaning, stale CSVs remain hidden and no longer match the checked-out .fp files.

### What is happening

The question is whether `make clean` leaves hidden, stale `vectors/*.csv` files after a commit switch. It does. The CSVs are ignored, so `git checkout` leaves them in place, and `make clean` does not remove them. Their hashes no longer match the checked-out `.fp` files.

### Why it matters

Yes, for local testing. A downstream harness that reads `vectors/*.csv` after switching commits could silently test against vectors from the previous commit. Git status shows nothing, and the `.fp` mismatch is easy to miss.
