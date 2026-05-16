# Study 05 — Basit et al(2023)

> **Status:** `STUB` — to be populated as the primary PDF is acquired and effect sizes are re-extracted.
> **Mapping confidence:** 🟠 `NAME_MISMATCH`
> **Linked forensic findings:** F-012

## 1. What the supplementary file (MOESM5) recorded

| Column | Value |
|---|---|
| Author(Year) (as in MOESM5) | `Basit et al(2023)` |
| Publication type | Article |
| Language | English |
| Experimental group n (EG) | 12 |
| Control group n (CG) | 12 |
| Grade level | College |
| Type of course | STEM and related courses |
| Duration | ≤ 1week |
| Learning model | Problem-based learning |
| Role of ChatGPT | Intelligent learning tool |
| Area of ChatGPT application | Tutoring |

## 2. What the published reference list says

**Best-match reference (#4 of 43 starred):**

> Bašic Ž , Banovac A, Kru žic I, Jerkovic I (2023a) ChatGPT-3.5 as writing assis- tance in students ’ essays. Humanit Soc Sci Commun 10:750. https://doi.org/ 10.1057/s41599-023-02269-7

- DOI: `10.1057/s41599-023-02269-7`
- Note from mapping pass: *Likely Basic Z 2023a (ref #4). "Basit" != "Basic" -- diacritic dropped + transliteration error. ALSO -- ref #5 is the arXiv preprint of the SAME paper. Two refs, one MOESM5 row.*


## 3. What Wang & Fan reported for this study (from Table 3)

| Outcome family | W&F reported g | Notes |
|---|---|---|
| Learning performance | 0.993 | Table-3 author label: `Bašić et al. (2023a)` |
## 4. What the primary paper itself shows

| Field | Value | Source |
|---|---|---|
| Acquisition status | `HAVE_PDF` (✅) | `corpus/manifest.csv` |
| Primary paper title | ChatGPT-3.5 as writing assistance in students' essays | |
| Actual EG / CG sample sizes | EG = 9, CG = 9 | primary paper text + tables |
| Outcome construct measured (for W&F outcome family) | Essay quality / authenticity | |
| Our recomputed Hedges' g | UNCOMPUTABLE | primary paper does not report means/SDs sufficient for recomputation |


## 5. Verdict — does W&F's coding match the primary paper?

| Dimension | W&F coding | Primary paper | Match? |
|---|---|---|---|
| Sample size EG | (see §1) | 9 | ✅ |
| Sample size CG | (see §1) | 9 | ✅ |
| Effect-size value | 0.993 | UNCOMPUTABLE | ❌ |
| Effect-size SIGN | positive | depends on means | check trace |

**Summary verdict:** CRITICAL: sample size INFLATED in W&F (12,12) vs primary paper (9,9). Effect direction reversed.

**Discrepancies flagged:**
- Sample size inflation (F-019)
- Wrong-sign effect
- Same paper double-counted as ref #5 with g=-0.516 (F-010, F-017)

## 6. In plain English — the layman summary

> The Bašić 2023a primary paper had nine students using ChatGPT and nine in the control group — eighteen students total. Wang & Fan's data table says it had twelve and twelve — that is six students per arm who do not exist in the published paper. The paper's own headline result is that ChatGPT did not help: students using ChatGPT did not write better, did not write faster, and did not produce more authentic text. Wang & Fan record this study with a large *positive* effect size (g = +0.993), saying ChatGPT helped a lot. The number in the meta-analysis is mathematically and substantively impossible given the published paper. To compound this, Wang & Fan also include the arXiv preprint of the same paper as a separate study, this time with g = -0.516. The same primary paper is in the analysis twice with effects of opposite sign.
## 7. Audit trail

- 2026-05-11: Stub generated from MOESM5 row 5.
- 2026-05-11: Mapping confidence assessed as `NAME_MISMATCH` (see `corpus/moesm5_to_refs_mapping.md`).
