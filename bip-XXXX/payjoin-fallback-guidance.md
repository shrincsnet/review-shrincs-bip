# Payjoin fallback signing guidance

This note is intended to sit in the privacy section, next to the discussion of unbalanced-tree keys.

## Payjoin fingerprint

In a Payjoin (BIP 78) exchange the sender signs twice: first a fallback transaction, then the Payjoin proposal. The receiver signs only once. If both parties use fresh unbalanced-tree keys and sign statefully in order, the sender's final signature is 16 bytes longer than the receiver's and its height byte is one lower. An observer can use these public fields to tell which input belongs to the sender.

## Recommendation

Payjoin senders SHOULD sign the fallback transaction statelessly. The fallback stays valid, no stateful leaf is consumed, and both parties then sign the proposal with their first leaf. The signature length and height byte are then identical for both roles.

## Alternative

Having the receiver skip one leaf also makes the two fields match. However, this marks the transaction as a Payjoin, so it is less preferred.
