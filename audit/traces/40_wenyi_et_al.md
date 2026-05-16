# Study 40 — Wenyi et al(2024)

> **Status:** `STUB` — to be populated as the primary PDF is acquired and effect sizes are re-extracted.
> **Mapping confidence:** 🟡 `GIVEN_NAME`
> **Linked forensic findings:** F-001

## 1. What the supplementary file (MOESM5) recorded

| Column | Value |
|---|---|
| Author(Year) (as in MOESM5) | `Wenyi et al(2024)` |
| Publication type | Article |
| Language | English |
| Experimental group n (EG) | 55 |
| Control group n (CG) | 55 |
| Grade level | College |
| Type of course | STEM and related courses |
| Duration | 1-4week |
| Learning model | Personalized learning |
| Role of ChatGPT | Intelligent learning tool |
| Area of ChatGPT application | Tutoring |

## 2. What the published reference list says

**Best-match reference (#14 of 43 starred):**

> Gan W, Ouyang J, Li H, Xue Z, Zhang Y, Dong Q, Huang J, Zheng X, Zhang Y (2024) Integrating ChatGPT in orthopedic education for medical under- graduates: randomized controlled trial. J Med Internet Res 26:e57037. https:// doi.org/10.2196/57037

- DOI: `10.2196/57037`
- Note from mapping pass: *Possibly Gan W = Wenyi Gan (ref #14). Medium confidence.*


## 3. What Wang & Fan reported for this study (from Table 3)

| Outcome family | W&F reported g | Notes |
|---|---|---|
| Learning performance | 1.374 | Table-3 author label: `An et al. ( 2025)` |
| Learning performance | 0.281 | Table-3 author label: `Gan et al. (2024)` |

*Note: sample-size match returned multiple Table-3 rows in the SAME outcome family — likely duplicate inclusion (see `FORENSIC_FINDINGS.md`).*
## 4. What the primary paper itself shows

| Field | Value | Source |
|---|---|---|
| Acquisition status | `HAVE_PDF` (✅ via user browser download) | `corpus/manifest.csv` |
| Primary paper title | Integrating ChatGPT in orthopedic education for medical undergraduates: randomized controlled trial | |
| Actual EG / CG sample sizes | EG = 55, CG = 55 | primary paper |
| Outcome construct measured | Orthopedics test (post-intervention multiple-choice exam) | |
| EG mean / SD | M = 141.2, SD = 26.68 | primary paper |
| CG mean / SD | M = 130.8, SD = 25.56 | primary paper |
| **Our recomputed Hedges' g** | **0.395** | computed from primary paper |

## 5. Verdict — does W&F's coding match the primary paper?

| Dimension | W&F coding | Primary paper | Match? |
|---|---|---|---|
| Sample size EG | (see §1) | 55 | check |
| Sample size CG | (see §1) | 55 | check |
| Effect-size value | 0.281 | 0.395 | 🟠 |

**Summary verdict:** MILD MAGNITUDE DISCREPANCY (~30%). Sample matches (110 analytic from 129 initial). Paper: ChatGPT M=141.20 SD=26.68 vs Control M=130.80 SD=25.56, P=0.04. Our g=0.395 vs W&F g=0.281. Direction matches; magnitude differs.

**Discrepancies flagged:**
- Magnitude difference (F-034)

## 6. In plain English — the layman summary

> Gan 2024 was an RCT with 129 medical undergraduates initially recruited (110 completed the trial after 19 withdrawals). 55 used ChatGPT to study orthopedics; 55 did not. On the post-intervention orthopedics test, the ChatGPT group scored higher on average (mean 141.20, SD 26.68) than the control group (mean 130.80, SD 25.56), a difference significant at p = 0.04. Computing Hedges' g from these numbers gives 0.395. Wang and Fan record g = 0.281 — about 30 percent smaller. The direction matches; the magnitude does not. The discrepancy is plausibly explained by Wang and Fan using one of the sub-measures (different question types) rather than the overall test score.
## 7. Audit trail

- 2026-05-11: Stub generated from MOESM5 row 40.
- 2026-05-11: Mapping confidence assessed as `GIVEN_NAME` (see `corpus/moesm5_to_refs_mapping.md`).
