# Finding F02 — Sample-size inflation

**Severity:** Critical
**Category:** Sample
**Manuscript location:** Wang & Fan (2025), Table 3 + MOESM5 — multiple rows
**Status:** Confirmed by independent re-extraction (internal forensic pipeline, Stage A; cross-checked against primary PDFs).

## What the audit found

Multiple primary studies are entered into the meta-analysis with sample sizes substantially larger than the primaries actually report. The three largest cases:

| Study (MOESM5 row) | Primary N | W&F coded N | Inflation |
|---|---|---|---|
| **An et al. (2025)**, row 33 | 30 (10 groups of 3; 5 EG vs 5 CG) | EG = 55, CG = 55 (110) | **+267%** + unit-of-analysis error |
| **Hu (2024)**, row 16 | 70 (35 EG / 35 CG) | EG = 67, CG = 68 (135) | **+93%** |
| **Liao et al. (2024)**, row 46 | 22 EG / 22 CG (analytic sample on CTS) | EG = 26, CG = 26 | **+18%** + outcome family misclassification |

An (2025) is the most extreme: the primary used a cluster-randomised design with 10 small groups, and the natural unit of analysis is the group, not the individual student. Coding 110 independent observations dramatically over-states precision and inflates the study's weight in the inverse-variance pool.

## What the source says (verbatim)

**An et al. (2025)** — primary Participants section:
> "A total of 30 student teachers were the participants, including 10 groups of 3 students. 5 experimental groups employed the GAI tool and mind mapping based collaborative environment (GMMCE) and 5 control groups employed the conventional mind mapping based collaborative environment (MMCE)."
> — An S, Zhang S, Guo T, Lu S, Zhang W, Cai Z (2025) *Comput Educ* 227:105227

**Hu (2024)** — primary Methods:
> "In total, 70 third-year students from a university of technology in Taiwan were recruited as participants. These participants were randomly divided into an experimental group and a control group. The experimental group comprised 35 participants ... The control group comprised the other 35 participants."
> — Hu Y-H (2024) *Educational Technology & Society* 27(3):356–373

**Liao et al. (2024)** — primary Methods:
> "Twenty-two pairs of secret numbers were matched between the pre-test and post-test in both groups. Therefore, 22 participants for each group were selected for the data analysis of CTS."
> — Liao et al. (2024) *IEEE Trans Learning Technologies* 17:1668–1682

## Provenance trail

- Source URLs:
  - An: primary PDF `study_33_an_2025.pdf` (Stage A row 32; |Δeg| = 25, |Δcg| = 25)
  - Hu: primary PDF `study_16_hu_2024.pdf` (Stage A row 15; |Δeg| = 32, |Δcg| = 33)
  - Liao: primary PDF `study_46_liao_2024.pdf` (Stage A row 52; |Δeg| = 4, |Δcg| = 4)
- Cross-check method: internal-pipeline Stage A (`N_MISMATCH_GROUP`) on every primary; manual re-extraction from each Methods section.
- Confidence: high (deterministic — direct quote-vs-cell comparison).

## Impact on the pooled estimate

These three studies are the dominant contributors to the LP V0 → V5' Δg = −0.065 bundle. Removing their inflated weights and re-pooling brings the Learning Performance estimate from g = +0.867 (W&F published) to g = +0.759 (V5' corrected). See `audit/CALCULATION_LEDGER.md` rows "V2_LP_n_correct" and "V5_prime_LP".

## Commentary

A primary paper with 70 students cannot legitimately appear in a meta-analysis with 135 students recorded. A cluster-randomised primary with 10 groups cannot enter as 110 independent observations. These are not subtle methodological judgments — they are direct contradictions between the primary's Methods section and the supplementary coding cell.
