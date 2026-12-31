# State Management Clarifications

This addendum tightens wording in the state management guide. Each section names the part of the guide it clarifies.

## Independent storage media (Redundancy and Remote Media)

Storage media count as separate sites only if no single compromise, account, operator or rollback can change several of them at once. Replicas under one cloud account, one provider or one device count as a single site when judging how many failures can be tolerated.

## What the surviving medium must provide

The guarantee that the signer state stays correct when one of n media remains secure depends on that medium returning the most recent authentic counter the signer wrote to it. It must not roll back, delete or withhold that counter. Read secrecy is not required for this guarantee. Read secrecy only matters for the protection of remote counters described under authenticated encryption below.

## Authenticated encryption of remote records

Remote records must be protected with an AEAD scheme or with Encrypt-then-MAC. The authentication tag must be verified before any decryption or parsing takes place. Every invalid record must produce one indistinguishable failure, so that the error does not reveal whether padding, length, tag or content was wrong. The record length and its context must be bound into the authentication. MAC-then-Encrypt does not meet this goal, because it forces decryption and padding checks before authentication and can give the host a padding oracle that recovers the hidden counters.

## Evidence of a rollback-resistant commit (Store-then-Sign)

Confidence that storage cannot be rolled back requires that a trusted medium acknowledges a durable, rollback-resistant commit of the new state. A monotonic hardware counter, or a signed response bound to the new state and containing fresh randomness, counts as evidence only when it is produced by that trusted medium. Reading the value a second time does not qualify, because it may return a cached or rolled-back value.

## Packed state and counter visibility (Packing)

Each packet reveals all of the counters it contains. Three observers are affected differently:

- The host already stores every counter, so it learns nothing new.
- The device sees all counters in each packet it is given a proof for.
- An observer on the link between host and device sees the same packets.

When unrelated accounts share a packet, one signing exchange reveals the signing counts of all of them, which allows correlation of activity. Where this matters, assign keys to packets by account so that each packet holds keys from only one account. Packets that are only partly filled should be padded with unused counters kept at their initial value, so that they do not expose extra information and remain valid state.
