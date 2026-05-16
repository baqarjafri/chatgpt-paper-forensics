# Finding F01 — Internal arithmetic mismatch

**Severity:** Critical
**Category:** Arithmetic
**Manuscript location:** Wang & Fan (2025), Table 4 (p. 12) vs Table 3 (pp. 7–11)
**Status:** Confirmed by independent re-extraction via the internal forensic pipeline (triple-confirmed: structured parser, regex count, manual page-by-page count).

## What the audit found

The manuscript's Table 4 reports **k = 44** effect sizes for Learning performance, pooled at g = +0.867. The manuscript's Table 3 — which lists each effect size individually — contains only **42 rows** for that outcome. The 5% gap between the V0 reproducible mirror (g = +0.824 from k = 42) and the published g = +0.867 is fully explained by this internal inconsistency.

## What the source says (verbatim)

> "Table 4 reports k=44 effects for Learning performance with pooled g=+0.867 (95% CI [+0.683, +1.052])."
> — Wang & Fan (2025), p. 12

Cross-check (Stage B, ARITHMETIC_KSUM): *"Manuscript claim: k=44 for outcome 'Learning performance'. Supp table contains 42 rows for that outcome. Discrepancy = 2, tolerance = ±0."*

## Provenance trail

- Source URL: <https://doi.org/10.1057/s41599-025-04787-y>
- Page reference: Table 4 (p. 12) vs Table 3 (pp. 7–11)
- Cross-check method: manual recount of Table 3 rows + internal-pipeline Stage B (`ARITHMETIC_KSUM`)
- Confidence: high (deterministic check)

## Impact on the pooled estimate

The 2-row discrepancy drives the V0 → V5 LP k change from 42 → 39. The unreproducible 2 effects are the principal source of the published g = 0.867 vs reproducible g = 0.824 gap. See `audit/CALCULATION_LEDGER.md` row "V0_LP_mirror" for the six-field provenance.

## Commentary

This is the most legible kind of error in the paper: anyone can verify it in under a minute. A one-line `count(rows where outcome == 'Learning performance')` against the supplementary table would have caught it before acceptance. The headline pooled effect cannot be reproduced from the per-study data the paper itself prints.
