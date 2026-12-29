# Changes and sources — Document or normalize CSV line endings for vector fingerprints

gen_test_vectors.py writes keygen.csv and signatures_valid.csv with Python csv.writer's default CRLF terminator and hashes the raw bytes, while the .fp files use LF. A tool that writes LF-terminated CSVs fails both fingerprints, and nothing documents this. The PR makes the line ending explicit and documents it.

| File | Reason | Findings |
| --- | --- | --- |
| `tools/gen_test_vectors.py` | Pass an explicit CRLF line terminator to both csv writers and document in the code that the fingerprints hash the raw bytes. | [FND-148216](https://shrincs.review/findings/FND-148216/) |
| `vectors/README.md` | New file stating that the .fp files are SHA-256 over the raw CSV bytes and that CSV rows end with CRLF. | [FND-148216](https://shrincs.review/findings/FND-148216/) |