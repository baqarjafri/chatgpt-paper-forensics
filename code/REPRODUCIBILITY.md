# Reproducibility — Regenerate every number in this audit

This audit is reproducible end-to-end from `code/` plus the public primary
studies (acquisition URLs listed in `audit/COVERAGE.md`). One Python call
regenerates every pooled estimate, confidence interval, and prediction
interval that appears in the carousel, the `findings/` files, and the
audit ledger.

## Prerequisites

- Python 3.10 or later
- `numpy >= 1.24`, `scipy >= 1.10`, `pandas >= 2.0`

Install:

    pip install numpy scipy pandas

## One-command reproduction

From the `code/` directory:

    python meta.py

This regenerates all V0 → V5' pooled estimates for all three outcomes
(learning performance, learning perception, higher-order thinking). The
script writes two summary CSVs to `code/meta_output/`:

- `pooled_estimates_by_version.csv` — full version × outcome grid (pooled
  *g*, CI, Cochran's Q, *I²*, *τ²*, prediction interval, k).
- `version_comparison_summary.csv` — compact per-version row.

## Headline values you should see

The published carousel and the `findings/` files quote the **V5'** column
(V5 with Chen rows 7 and 44 restored after Phase-B' multi-outcome
verification). When you run `python meta.py`, the V5' block at the end of
the console output should print:

| Outcome | k | g | 95% CI |
|---|---|---|---|
| Learning performance | 40 | +0.759 | [+0.556, +0.962] |
| Learning perception | 18 | +0.386 | [+0.179, +0.592] |
| Higher-order thinking | 8 | +0.309 | [−0.021, +0.640] |

These match the numbers in `findings/F01..F05.md` and the audit ledger
`audit/CALCULATION_LEDGER.md` (the six-field provenance rows for the V5'
pool).

## Why V5 *and* V5'?

V5 drops the second Chen and Chang (2024) row in each outcome pool, on
the hypothesis that those rows are within-outcome duplicates. A targeted
re-read of the Chen primary during Phase B' showed those rows are
legitimate multi-outcome coding rather than duplicates, so V5' restores
them. The carousel and findings files use V5' throughout. The V5 row is
retained in the script's output for transparency about the correction
path.

## What each input file contains

- `table3_extracted.csv` — every effect size from Wang & Fan (2025)
  Table 3, re-extracted independently from the manuscript. Schema:
  `row_idx, outcome, study, eg, cg, g`.
- `extraction.csv` — per-study extraction notes; each row records the
  primary verification step for one MOESM5 row.
- `meta.py` — the random-effects pipeline:
  - Hedges' *g* with small-sample correction (Borenstein et al. 2009).
  - DerSimonian–Laird random-effects pooling.
  - Higgins–Thompson–Spiegelhalter prediction intervals.
  - V0 → V5' correction passes applied by `row_idx`, never by author
    substring (audit-trail safe — re-runs against the same CSV always
    produce the same numbers).
- `figures.py` — regenerates the four paper figures from the V0/V5' pool.

## Verifying provenance

Every number reported in this repo has a corresponding row in
`audit/CALCULATION_LEDGER.md` containing the six provenance fields:

1. The number itself.
2. What it represents.
3. How it was computed (formula + library + version).
4. Inputs (study row indices, effect sizes, variances).
5. Why this calculation rather than another.
6. What was *not* done, and why (e.g., what was not imputed).

If you find a number in the repo that does not appear in
`CALCULATION_LEDGER.md`, please open an Issue.

## Verifying against the primary studies

`audit/COVERAGE.md` lists every one of Wang & Fan's 51 declared studies
with its inclusion or exclusion status in the corrected pool and the
acquisition URL for the primary PDF. The 51 per-study trace files in
`audit/traces/` record the per-study re-extraction step.

This repo does NOT redistribute the primary-study PDFs themselves —
most are under publisher copyright. To verify any single finding,
follow the URL in `COVERAGE.md`, download the primary PDF yourself, and
compare against the verbatim quote in the corresponding `findings/F0X_*.md`
case file.

## The audit pipeline

The audit-finding files in `findings/` and the consolidated ledger in
`audit/FORENSIC_FINDINGS.md` were produced by an internal forensic
audit pipeline whose source is in private development pending a
peer-reviewed methods paper. The numerical results in this repo are
fully reproducible from `code/` without the pipeline; only the *finding*
generation depends on it.
