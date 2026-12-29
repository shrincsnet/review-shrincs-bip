# Recorded evidence — Add verify.csv rows that change only the stateful indicator byte

Question: Should verify.csv include invalid rows that retag a valid 548-byte stateful signature with a different indicator at unchanged length?

## FND-206702 — verify.csv lacks stateful indicator mutation at unchanged signature length

- Severity: **informational** · Reviews: 3
- Full record: [FND-206702](https://shrincs.review/findings/FND-206702/)

verify.csv covers stateful indicators 0-254 and stateless 255, but no invalid stateful row changes the indicator while keeping length. A verifier deriving stateful leaf height from length instead of the indicator passes all 156 rows and accepts a 548-byte 0xfe signature retagged 0x00, 0x02, or 0xfd.

### What is happening

verify.csv has no invalid row that changes a stateful signature's indicator byte to another valid leaf height while keeping its stateful length. Untruncated invalid stateful rows keep the build height; the 531-byte depth-zero row has indicator 255. A verifier that dispatches on 0xff but derives stateful height from length, ignoring the indicator, passes all 156 rows and accepts a 548-byte stateful signature retagged from 0xfe to 0x00, 0x02, or 0xfd.

### Why it matters

Such a port would accept signatures whose indicator contradicts their length, contrary to lines 3250-3266 and 3306-3320, so nodes could disagree on validity. The C verifier at verify.c lines 107-110 and the Python reference derive height from the indicator; this is vector coverage, not a verifier defect.
