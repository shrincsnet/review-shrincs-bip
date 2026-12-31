# Changes and sources — Clarify storage, encryption and rollback wording in the state management guide

The guide promises safety if one of n media stays secure, but does not define 'secure' or 'independent'. It also does not forbid MAC-then-Encrypt, does not name what proves a rollback-resistant commit, and gives no grouping advice for packed counter proofs. These are wording additions with clear answers.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-XXXX/docs/state-clarifications.md` | New addendum defining independent media, the surviving-medium requirement, verify-before-decrypt remote records, rollback-commit evidence and account-aware packing. | [FND-357453](https://shrincs.review/findings/FND-357453/) · [FND-357459](https://shrincs.review/findings/FND-357459/) · [FND-367583](https://shrincs.review/findings/FND-367583/) · [FND-369053](https://shrincs.review/findings/FND-369053/) · [FND-371885](https://shrincs.review/findings/FND-371885/) |
| `tests/unit/test_state_clarifications.py` | Checks that the addendum keeps each required statement. | [FND-357453](https://shrincs.review/findings/FND-357453/) · [FND-357459](https://shrincs.review/findings/FND-357459/) · [FND-367583](https://shrincs.review/findings/FND-367583/) · [FND-369053](https://shrincs.review/findings/FND-369053/) · [FND-371885](https://shrincs.review/findings/FND-371885/) |