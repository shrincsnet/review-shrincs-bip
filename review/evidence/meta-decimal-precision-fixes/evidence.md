# Recorded evidence — Fix Decimal precision and underflow in forgeryprob and qhitprob

Question: Should forgeryprob and qhitprob run with a Decimal context wide enough to avoid rounding the base to 1 or underflowing to zero?

## FND-366949 — forgeryprob returns zero for every FORS height of 95 or more in default decimal precision

- Severity: **low** · Reviews: 3
- Full record: [FND-366949](https://shrincs.review/findings/FND-366949/)

In impl/meta/stateless_params.py L273-275, forgeryprob evaluates 1-(1-1/Decimal(2**a))**r under Python's default 28-digit context; for a>=95 the base rounds to 1, so k>=1 returns 0 for all r while compute_sigma's 232-digit context stays positive through a=771.

### What is happening

At Python's default 28-digit decimal precision, `Decimal(1) - Decimal(1) / Decimal(2**a)` rounds to exactly 1 starting at a = 95. Then `1 - base**r` is zero for every r >= 1, so `forgeryprob(a, r, k)` returns zero for every k >= 1 although the true probability is positive. At a = 94 the base rounds to 1 - 10^-28 instead of the exact 1 - 5.05e-29, inflating results.

### Why it matters

Low severity. The kept-for-reference estimator can report perfect security in parameter searches that try FORS heights of 95 or more; the chosen SHRINCS parameters use a = 13 and are unaffected. The same factor inside `compute_sigma`'s 232-digit context remains positive through a = 771 and rounds to 1 only at a >= 772, so the two helpers disagree.

## FND-369535 — qhitprob underflows (1-p)**(qs-r) to zero when qs/leaves exceeds 2.3e6, stalling compute_sigma_bhk19

- Severity: **low** · Reviews: 3
- Full record: [FND-369535](https://shrincs.review/findings/FND-369535/)

In impl/meta/stateless_params.py, (1 - p)**(qs - r) in qhitprob rounds to exactly Decimal(0) once qs/leaves passes about 2.3026e6 (Decimal Emin -999999); with p**r also flushed, every term is zero, done never reaches donelimit, and compute_sigma_bhk19 sweeps all sigs - 1 iterations returning 0.

### What is happening

This finding concerns the auxiliary parameter-analysis module, not the normative signer or verifier. qhitprob evaluates its (1 - p)**(qs - r) factor in the surrounding Decimal context, whose default exponent floor Emin is -999999 (underflow is not trapped). Once (qs - r)/leaves passes about 2.3026e6 the factor rounds to exactly Decimal(0), and companion factor p**r flushes to zero at the distribution's peak too: every term is zero, done never reaches donelimit(tsec), the loop runs all sigs - 1 iterations, and returns 0 where the true value is about 1 (compute_sigma returns 0.999...). The 232-digit context does not help: it sets precision only, leaving Emin at -999999.

### Why it matters

Only direct callers with a signature budget above about 2.3e6 per leaf are affected, for example parameter sweeps over small hypertrees with huge budgets. Nothing in the repository calls these helpers and the shipped estimator is unaffected, so there is no plausible path to a broken property; a cross-check author gets a confident zero and a very long loop.
