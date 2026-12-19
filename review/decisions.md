# Proposal & Decision Index — `SHRINCS/shrincs-bip`

| Bucket | Slug | Severity | Findings | Title / Question | Rationale |
| --- | --- | --- | --- | --- | --- |
| `draft_pr` | `document-lint-python-version` | informational | FND-034204 | Document the Python 3.10 requirement for make lint | A single, unambiguous docs or one-line fix. |
| `draft_pr` | `harden-spec-tooling-scripts` | informational | FND-053029, FND-006104 | Harden pydoc_insert and rewrite_bip_links tooling against silent corruption | Both are small tool scripts in tools/ with concrete fixes and unit-testable behavior. |
| `draft_pr` | `vector-build-safety-and-clean` | informational | FND-028964, FND-029089 | Make default build verify vector fingerprints and make clean remove generated CSVs | Both findings are the same Makefile/generator workflow, with a specific, testable fix. |
| `decision_issue` | `seed-derivation-and-pkseed-uniqueness` | medium | FND-000018, FND-000004 | Define per-key seed derivation and pk_seed uniqueness rules for SHRINCS | Both findings concern key and seed independence and shared stateless-key budget. Fixing them requires a policy or design choice (derivation scheme, whether keygen should bind the structure into the stateless derivation), so this is a decision issue rather than a PR. |
| `dossier_only` | `depth6-signature-vector-lineage` | informational | FND-002517 | Depth-6 signature vector rows use a keypair not produced by any keygen row | The finding is informational and has no clear single fix, so it is documented in the dossier without a PR or issue. |
