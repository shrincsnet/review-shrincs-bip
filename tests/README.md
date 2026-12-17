# SHRINCS tests

Tests for the reference implementation in [`impl/shrincs.py`](../impl/shrincs.py),
organized by category:

- [`unit/`](./unit): individual pieces of the implementation (address serialization, type annotations, low-level primitives).
- [`integration/`](./integration): the highest-level API (`shrincs_keygen`, `shrincs_sign`, `shrincs_verify`) end to end.
- [`fuzz/`](./fuzz): generated data thrown at `shrincs_keygen`, `shrincs_sign`, `shrincs_verify`, and `base_2b` to see if and how they break. Each test is a `@fuzz(cases=N)` method whose body contains only input generation and assertions; the decorator, in [`fuzz/fuzz_case.py`](./fuzz/fuzz_case.py), provides a seeded RNG per case and labels every failure with its index and seed, so any break found is reproducible.

The test suite depends only on the Python standard library.

## Running

From the repository root:

```sh
make test                  # all tests
make fuzz                  # one category (unit | integration | fuzz)
make test ARGS="-k keygen" # tests whose id matches a pattern
make test ARGS=-v          # verbose
```

Or, equivalently, with plain `unittest` from the repository root:

```sh
python3 -m unittest discover -s tests -t .
```

A single module:

```sh
python3 -m unittest tests.unit.test_addresses
```

Type checking (uses the repository-root `.mypy.ini` and its plugin):

```sh
make lint
```

[Makefile recipes](../Makefile) are provided for the primary test entry points.

## Test vector suite checklist

The shared vectors in `vectors/` are produced by [`tools/gen_test_vectors.py`](../tools/gen_test_vectors.py). Only their fingerprints (`*.csv.fp`) are tracked; the CSV files themselves are regenerated. The specification should not leave Draft until the suite covers every item below. Items that are not yet generated are marked "missing".

- [ ] Every public algorithm (`shrincs_keygen`, `shrincs_sign`, `shrincs_verify`, public key derivation) and every internal algorithm (stateful tree, one-time signature, and stateless components) has at least one vector.
- [ ] Both tree shapes, balanced and unbalanced, at the boundary depths 1, 64 and 255, plus depths just below, at and above 64 (the point where the leaf index no longer fits in 64 bits).
- [ ] Leaf index widths of 1, 2 and 8 bytes, including a depth below 64 for the 8-byte case.
- [ ] Valid and invalid encodings: wrong key length, wrong signature length, wrong structure bytes, and trailing or missing bytes.
- [ ] Counter grind misses: signatures where the first counter values do not satisfy the grind condition, so the signer must try again.
- [ ] Non-canonical leaf indices, for example an index encoded with extra bytes or with bits set above the tree depth.
- [ ] Out-of-range leaf indices (missing): rows where the leaf index is just past the bound (`2**depth`), built from crafted keys that are valid in every other respect, so that only the index bound decides the outcome.
- [ ] Context and message length boundaries, including an empty context and the maximum context length.
- [ ] One negative vector for every check the verifier performs, so that removing any single check changes at least one vector outcome.
- [ ] A rejecting file (for example `signatures_invalid.csv`) exists, and its fingerprint is tracked alongside the others (missing).

## Fuzz knobs

The fuzz tests are deterministic unless configured otherwise:

- Each case draws from its own generator, seeded from `SHRINCS_FUZZ_SEED` (default `0x5eed`), the test id, and the case index. Failing cases are labeled with that index and seed, and reproduce two ways: re-run the test with the same `SHRINCS_FUZZ_SEED`, or drive the generation code directly with `random.Random(int(case_seed, 16))`.
- `SHRINCS_FUZZ_ITERS`: multiplier for the number of generated cases in each `@fuzz(cases=N)` test (default `1`). Sweep tests set `cases` to the size of the set they enumerate, and each repeated pass re-randomizes the other inputs (the case index, not the random draw, selects the swept element).

```sh
SHRINCS_FUZZ_SEED=1234 SHRINCS_FUZZ_ITERS=5 make fuzz
```
