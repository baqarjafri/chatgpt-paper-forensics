# Finding F04 — Preprint-published duplicate (same study, two rows)

**Severity:** Critical
**Category:** Duplicate
**Manuscript location:** Wang & Fan (2025), References #4 and #5; MOESM5 rows for Bašić 2023a and Bašić 2023b
**Status:** Confirmed by independent re-extraction (internal-pipeline Stage B rows 5, 41) and by post-Block-1 duplicate verification: same four authors (Bašić, Banovac, Kružić, Jerković; University of Split), same n = 9/9 sample, arXiv preprint + published HSSC version.

## What the audit found

Two MOESM5 rows enter the pool as if they were separate studies:

- **Reference #4** — Bašić 2023a, the published version in *Humanities & Social Sciences Communications*, DOI <https://doi.org/10.1057/s41599-023-02269-7>
- **Reference #5** — Bašić 2023b, the arXiv preprint of the same paper, arXiv:2302.04536

They share four authors, the same University of Split affiliation, the same n = 9 experimental / n = 9 control sample, and the same study design. Both are starred in the W&F bibliography and both are coded into the meta-analysis with separate Hedges' *g* values for the same underlying experiment.

The same primary paper is also entered with **inconsistent N** and **opposite-signed effects** across the two rows (one reflects the paper's own null-to-negative substantive conclusion; the other does not). The 33% sample inflation on the published row is treated separately in `F02_sample_inflation.md` — here we focus on the duplicate inclusion.

## What the source says

The primary itself, on sample size:
> "In our study, nine bachelor students of business administration participated... The control group (n=9, GPA=3.92, SD=0.46) wrote the essay traditionally, while the experimental group (n=9, GPA=3.92, SD=0.57) used ChatGPT."
> — Bašić et al. (2023a) *Humanit Soc Sci Commun* 10:750

W&F record the published row at 12/12 (not 9/9) and the preprint row at 9/9 — internal contradiction *within* the same supplement.

The duplication itself is documented in the bibliography:
- Ref #4: Bašić Ž, Banovac A, Kružić I, Jerković I. ChatGPT-3.5 as writing assistance in students' essays. *Hum Soc Sci Commun*. 2023; **10**: 750.
- Ref #5: Bašić Ž, Banovac A, Kružić I, Jerković I. Better by you, better than me, ChatGPT3 as writing assistance in students' essays. *arXiv preprint* arXiv:2302.04536. 2023.

Same four authors, same topic, same year — the second is the preprint of the first.

## Provenance trail

- Source URLs:
  - Published: <https://doi.org/10.1057/s41599-023-02269-7>
  - Preprint: <https://arxiv.org/abs/2302.04536>
- Page reference: References #4, #5 of the retracted paper
- Cross-check method: manual + internal-pipeline Stage B (`BIB_YEAR_MISMATCH` rows 5, 41) + duplicate verification (`_block1_workdir/_duplicate_verification.md` confirms via author overlap + n match)
- Why the automated Stage C duplicate detector missed this: the surname `Bašić` and its ASCII fold `Basic` were not collapsed by the matcher (no NFKD diacritic fold); the arXiv ID prefix was not parsed as a same-work signal. Both are tracked as Skill v0.2 backlog items.
- Confidence: high

## Impact on the pooled estimate

Removing the duplicate row drops the LP pool by one effect and is part of the V0 → V5' k change from 42 → 40. Inverse-variance pooling weights small-n studies modestly, so the *direct* effect on the LP pooled g is small, but the inclusion of the same study with opposite-signed g values is a transparency failure independent of weight. See `audit/CALCULATION_LEDGER.md` row "V5_prime_LP".

## Commentary

Duplicate inclusion of preprint-and-published pairs is the canonical meta-analytic hygiene failure. A bibliography-level same-authors-same-year scan would have caught it; the editorial review evidently did not. This is a single-pass automated check.
