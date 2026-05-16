# Study 44 — Ji et al(2023)

> **Status:** `STUB` — to be populated as the primary PDF is acquired and effect sizes are re-extracted.
> **Mapping confidence:** 🔁 `MATCH_DUP`
> **Linked forensic findings:** F-006

## 1. What the supplementary file (MOESM5) recorded

| Column | Value |
|---|---|
| Author(Year) (as in MOESM5) | `Ji et al(2023)` |
| Publication type | Article |
| Language | English |
| Experimental group n (EG) | 21 |
| Control group n (CG) | 15 |
| Grade level | College |
| Type of course | STEM and related courses |
| Duration | 4-8week |
| Learning model | Project-based learning |
| Role of ChatGPT | Intelligent learning tool |
| Area of ChatGPT application | Mixed |

## 2. What the published reference list says

**Best-match reference (#21 of 43 starred):**

> Ji Y, Zou X, Li T, Zhan Z (2023) The effectiveness of ChatGPT on pre-service teachers' STEM teaching literacy, learning performance, and cognitive load in a teacher training course. The 6th International Conference on Educational Technology Management , Guangzhou, China

- DOI: `nan`
- Note from mapping pass: *Ji Y (ref #21). Identical n to MOESM5 #41 -- same study double-coded.*


## 3. What Wang & Fan reported for this study (from Table 3)

| Outcome family | W&F reported g | Notes |
|---|---|---|
| Learning performance | 4.009 | Table-3 author label: `Ji et al. ( 2023)` |
| Learning perception | 0.342 | Table-3 author label: `Ji et al. ( 2023)` |
| Learning perception | 1.533 | Table-3 author label: `Ji et al. ( 2023)` |

*Note: sample-size match returned multiple Table-3 rows in the SAME outcome family — likely duplicate inclusion (see `FORENSIC_FINDINGS.md`).*
## 4. What the primary paper itself shows

| Field | Value | Source |
|---|---|---|
| Acquisition status | `HAVE_PDF` (✅ via user) | `corpus/manifest.csv` |
| Primary paper title | The Effectiveness of ChatGPT on Pre-service Teachers' STEM Teaching Literacy, Learning Performance and Cognitive Load in STEM Teacher Training Courses | |
| Actual EG / CG sample sizes | EG = 21, CG = 15 | primary paper |
| Outcome construct measured | Learning performance (post-test on STEM teaching content) | |
| EG mean / SD | M = 85.0, SD = 4.243 | primary paper |
| CG mean / SD | M = 68.67, SD = 3.055 | primary paper |
| **Our recomputed Hedges' g** | **+4.203** | computed from primary paper |

## 5. Verdict — does W&F's coding match the primary paper?

| Dimension | W&F coding | Primary paper | Match? |
|---|---|---|---|
| Sample size EG | (see §1) | 21 | check (W&F vs paper) |
| Sample size CG | (see §1) | 15 | check (W&F vs paper) |
| Effect-size value | +4.009 | +4.203 | ✅ |

**Summary verdict:** VERIFIED MATCH (within 5%). Sample (21/15) matches. Paper t=5.610 p=0.002. Our g=4.203 vs W&F 4.009. Note: extreme magnitude (g~4) is an outlier and pulls W&Fs pool upward disproportionately. Also: this same paper is double-coded under MOESM5 row #41 (Yu et al(2023)) -- see F-006.

**Discrepancies flagged:**
- Mathematically faithful match
- But: outlier-magnitude study from small sample (N=36) inflates pooled g
- Also: double-counted at corpus level via row #41 -- see F-006

## 6. In plain English — the layman summary

> Ji and colleagues 2023 is a small conference paper from a Chinese educational-technology conference. They had 21 students using ChatGPT in small-group collaborative learning and 15 students in a conventional collaborative-learning control, for 36 students total. On the post-test, the ChatGPT group scored very high (M=85.00, SD=4.243) compared to the control (M=68.67, SD=3.055), a difference that's significant at p=0.002. Computing Hedges' g from these numbers gives 4.20 — a number rarely seen in education research, where typical effect sizes are between 0 and 1. Wang and Fan's recorded g of 4.009 matches our recomputation within rounding tolerance. This is a faithful extraction. However, the magnitude itself is statistically suspect: extreme effect sizes from very small samples tend to be inflated, and this single study (a 36-student conference paper) contributes disproportionately to Wang and Fan's overall pooled g of 0.867. A corrected meta-analysis would want to either down-weight this study or analyse it separately. Separately, this study appears twice in Wang and Fan's data table — once under 'Ji et al' (row 44) and once under 'Yu et al' (row 41) with identical sample sizes — a clear case of the same primary paper being double-counted (forensic finding F-006).
## 7. Audit trail

- 2026-05-11: Stub generated from MOESM5 row 44.
- 2026-05-11: Mapping confidence assessed as `MATCH_DUP` (see `corpus/moesm5_to_refs_mapping.md`).
