# Changes and sources — Document genesis records and key-index binding in state.md

docs/state.md recommends replicating counters across unsafe backends and compressing counter blocks, but it does not say how to separate a never-used key from a lost replica after a crash during initialization. It also does not say how to stop a compressed block from being swapped with another block. This PR adds two short normative-style paragraphs to close both gaps.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-XXXX/docs/state-genesis-and-block-binding.md` | Adds the genesis-record, fail-closed and compressed-block key-index binding rules as a new doc, because the contents of state.md were not available to edit safely. | [FND-375247](https://shrincs.review/findings/FND-375247/) · [FND-375349](https://shrincs.review/findings/FND-375349/) |