# Study 03 — Avello et al(2023)

> **Status:** `STUB` — to be populated as the primary PDF is acquired and effect sizes are re-extracted.
> **Mapping confidence:** 🟠 `YEAR_MISMATCH`
> **Linked forensic findings:** F-008, F-009

## 1. What the supplementary file (MOESM5) recorded

| Column | Value |
|---|---|
| Author(Year) (as in MOESM5) | `Avello et al(2023)` |
| Publication type | Article |
| Language | English |
| Experimental group n (EG) | 20 |
| Control group n (CG) | 21 |
| Grade level | College |
| Type of course | Skills and competencies development |
| Duration | ≤1week |
| Learning model | Personalized learning |
| Role of ChatGPT | Intelligent learning tool |
| Area of ChatGPT application | Personalized recommendation |

## 2. What the published reference list says

**Best-match reference (#2 of 43 starred):**

> Avello-Martínez R, Gajderowicz T, Gómez-Rodríguez VG (2024) Is ChatGPT helpful for graduate students in acquiring knowledge about digital storytelling and reducing their cognitive load? An experiment. Revista de Educación a Distancia 24(78):8. https://doi.org/10.6018/red.604621

- DOI: `10.6018/red.604621`
- Note from mapping pass: *Ref #2 is Avello-Martinez 2024 -- MOESM5 says 2023. Likely same study, year miscoded.*


## 3. What Wang & Fan reported for this study (from Table 3)

| Outcome family | W&F reported g | Notes |
|---|---|---|
| Learning performance | 0.062 | Table-3 author label: `Avello-Martínez et al. ( 2023)` |
## 4. What the primary paper itself shows

| Field | Value | Source |
|---|---|---|
| Acquisition status | `HAVE_PDF` (✅) | `corpus/manifest.csv` |
| Primary paper title | Is ChatGPT helpful for graduate students in acquiring knowledge about digital storytelling and reducing their cognitive load? An experiment | |
| Actual EG / CG sample sizes | EG = 20, CG = 21 | primary paper text + tables |
| Outcome construct measured (for W&F outcome family) | Digital storytelling skill (post-test) | |
| EG mean / SD | M = 0.9, SD = 0.166 | primary paper |
| CG mean / SD | M = 0.817, SD = 0.166 | primary paper |
| **Our recomputed Hedges' g** | **0.487** | computed from primary paper |

## 5. Verdict — does W&F's coding match the primary paper?

| Dimension | W&F coding | Primary paper | Match? |
|---|---|---|---|
| Sample size EG | (see §1) | 20 | check |
| Sample size CG | (see §1) | 21 | check |
| Effect-size value | 0.062 | 0.487 | 🟠 |

**Summary verdict:** METHODOLOGICAL DEVIATION. Post-test between-group g = 0.487 (not 0.062). W&F's 0.062 is consistent with a 'difference in within-group pre-post standardised changes' formula, which is methodologically unusual.

**Discrepancies flagged:**
- Non-standard effect-size formula (F-023)
- 8× magnitude gap between standard post-test g and W&F g

## 6. In plain English — the layman summary

> Avello 2024 randomised 41 master's students into a ChatGPT group (n=20) and a control group (n=21) and measured digital-storytelling skill at post-test. The ChatGPT group scored 0.900 (SD=0.166), the control group scored 0.817 (SD=0.166). Computing the standard between-group effect size (Hedges' g) from these numbers gives g = 0.487 — a moderate effect, although not statistically significant by the paper's Mann-Whitney test (p = 0.060). Wang & Fan record this study with g = 0.062 — essentially zero, eight times smaller than the standard calculation. The most likely explanation is that they used a non-standard 'difference in within-group changes' formula. That choice is mathematically defensible but it is not the standard formula used in education meta-analyses, and the paper does not document which formula was used. A reader cannot reconstruct 0.062 from the methods section.
## 7. Audit trail

- 2026-05-11: Stub generated from MOESM5 row 3.
- 2026-05-11: Mapping confidence assessed as `YEAR_MISMATCH` (see `corpus/moesm5_to_refs_mapping.md`).
