# Test vectors

This directory holds the CSV test vectors and a matching `.fp` fingerprint file for each one.

## Fingerprints

Each `<name>.csv.fp` file contains the lowercase hex SHA-256 digest of the raw bytes of `<name>.csv`, followed by a single LF.

The digest covers every byte of the CSV file, including line endings. The CSV files use **CRLF** (`\r\n`) after every row, including the last one. There is no byte order mark and the encoding is UTF-8.

A tool that writes the same values with LF line endings will produce a different digest. If you regenerate the vectors in another language or tool, use CRLF to reproduce the committed fingerprints.

## Regenerating

Run `python3 -m tools.gen_test_vectors` from the repository root. The generator sets the CRLF line terminator explicitly.
