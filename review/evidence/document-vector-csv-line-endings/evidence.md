# Recorded evidence — Document or normalize CSV line endings for vector fingerprints

Question: Should the vector generator write CSVs with an explicit line terminator, or should the CRLF requirement be documented, so independent tools can reproduce the .fp fingerprints?

## FND-148216 — Vector fingerprint files hash undocumented CRLF CSV line endings while .fp files use LF

- Severity: **informational** · Reviews: 4
- Full record: [FND-148216](https://shrincs.review/findings/FND-148216/)

tools/gen_test_vectors.py writes keygen.csv and signatures_valid.csv using Python csv.writer's default CRLF dialect before hashing raw bytes into LF-terminated .fp files, without documenting CRLF anywhere; LF CSV writers fail both committed SHA-256 fingerprints.

### What is happening

Python's default CSV dialect terminates every row with carriage-return plus line-feed (CRLF), while the fingerprint helper writes each hash file with a Unix line-feed (LF). Neither the README, the specification, nor the generator comments state that CRLF endings are required. Independent generators in Rust, Go, or Unix tools—which default to LF—emit identical cryptographic values yet fail both committed SHA-256 fingerprint checks.

### Why it matters

Informational severity. The cryptographic outputs are unaffected, and callers running the Python reference script reproduce both hashes. Any non-Python harness or newline-normalized workflow comparing against the committed fingerprints hits a spurious digest mismatch until it inspects the Python writer source.
