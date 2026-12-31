# Reproduction — Clarify storage, encryption and rollback wording in the state management guide

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `bip-XXXX/docs/state-clarifications.md`
- `tests/unit/test_state_clarifications.py`

## Cited source locations

- `bip-XXXX/docs/state.md:153-175` (`Redundancy and Remote Media`) — FND-357453
- `bip-XXXX/docs/state.md:149-176` (`Redundancy and Remote Media`) — FND-357459
- `bip-XXXX/docs/state.md:163-176` (`Remote Media: write and read risks at lines 167-169, authenticated encryption remedy at line 171`) — FND-367583
- `bip-XXXX/docs/state.md:36-48` (`Store-then-Sign confidence and all-media commit`) — FND-369053
- `bip-XXXX/docs/state.md:8-34` (`Problems and Robust Storage medium properties`) — FND-369053
- `bip-XXXX.md:2974-3000` (`On Managing State`) — FND-369053
- `bip-XXXX/docs/state.md:112-127` (`Packing defines p counters per leaf and includes the counter packet in state proofs`) — FND-371885
- `bip-XXXX/docs/state.md:59-72` (`Untrusted host stores raw counters and sends an opening proof to the device`) — FND-371885
- `bip-XXXX/docs/state.md:163-171` (`Remote Media counter disclosure and authenticated-encryption guidance`) — FND-371885

## Suggested fix for FND-357453

State the condition inside line 174: the remaining medium must return the most recent authentic counter the signer wrote to it: no rollback, deletion or withholding. Say read secrecy is not required here, only for line 169.

## Suggested fix for FND-357459

One sentence at line 153 saying that media count as separate sites only if no single compromise, account, operator or rollback can change several of them at once.

## Suggested fix for FND-367583

Require an AEAD or Encrypt-then-MAC, verified before decryption or
parsing, with one indistinguishable failure for every invalid
record, and bind the record length and context into the
authentication. Say plainly that MAC-then-Encrypt does not meet
line 171.

## Suggested fix for FND-369053

Name the evidence required: a trusted medium must acknowledge a durable rollback-resistant commit of the new state. A monotonic hardware counter or a state-bound signed response with fresh randomness can serve only when produced by that trusted medium; a second read alone should not suffice. Put the test beside lines 44-47.

## Suggested fix for FND-371885

Explain that each packet reveals all its counters and distinguish the host, device and link observer. Recommend
account-aware key assignment where useful, and describe how partially filled packets are handled.
