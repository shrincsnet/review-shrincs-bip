# Checking test vectors

Run `make check-vectors` from the repository root. It generates fresh CSV files in a temporary directory, checks their SHA-256 hashes against the checked-out `.csv.fp` files and compares any local copies of the same CSVs byte for byte. The default build runs this check too. A clean checkout needs only the fingerprints.

The CSVs are ignored by Git and can survive a branch switch or `make clean`. A stale local CSV and a changed fingerprint have different diagnostics. If only a local copy is stale, move it aside and rerun the check. The check leaves local CSVs and fingerprints alone.

Run `make vectors` when you intend to write the CSVs and replace their fingerprints. Review the fingerprint diff alongside the inputs and generator changes. A matching fingerprint establishes reproducibility for these examples. It does not independently establish the correctness of the algorithm.
