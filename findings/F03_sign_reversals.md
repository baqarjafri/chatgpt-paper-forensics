# Finding F03 — Sign reversals (three studies)

**Severity:** Critical
**Category:** Sign
**Manuscript location:** Wang & Fan (2025), Table 3 — three rows
**Status:** Confirmed by independent re-extraction via the internal forensic pipeline (Stage E sign cross-check) + manual ledger entries F-025, F-026, F-036.

## What the audit found

Three primary studies whose own results favour the *control* condition are entered into the meta-analysis with **positive** Hedges' *g*, as if they favoured the ChatGPT condition. The direction of effect is inverted in each case.

| Study (MOESM5 row) | Outcome (W&F) | Primary's direction | W&F coded g |
|---|---|---|---|
| **Küchemann et al. (2023)**, row 34 | Learning performance | Favours textbook (control) | **+0.688** |
| **Yang et al. (2025)**, row 38 | Learning performance + Learning perception | ChatGPT group *lower* on flow, self-efficacy, learning achievement | **+0.315** (LP), **+0.486** (LPerc) |
| **Kareem et al. (2025)**, row 51 | Higher-order thinking | EG mean 90.87 < CG mean 96.12 | **+0.448** |

## What the source says (verbatim)

**Küchemann et al. (2023)** — primary Results:
> "In both cases [clarity and context], students who worked with the textbook achieved higher scores."
> — Küchemann et al. (2023) *Phys Rev Phys Educ Res* 19:020128

Reported Cohen's *d* in the primary: d = 0.38 (clarity) and d = 1.04 (context), both *favouring the textbook condition*. W&F record +0.688.

**Yang et al. (2025)** — primary Abstract:
> "The results from MANCOVA and ANCOVA analyses revealed that students using ChatGPT reported lower levels of flow experience, self-efficacy, and learning achievement compared to those utilizing conventional methods."
> — Yang et al. (2025) *Interactive Learning Environments* 33(6):3726–3743

W&F record positive g on both performance (+0.315) and perception (+0.486). Both signs reversed.

**Kareem et al. (2025)** — primary Results:
> "Experimental group (M=90.87, SD=8.59, SE=1.65) and control group (M=96.12, SD=7.74, SE=1.18) significantly vary in the posttest. While utilizing ChatGPT apps, average scores were low, and the experimental group showed less development."
> — Kareem et al. (2025) *J Hospitality Tourism Educ*

Computed from these means: g ≈ −0.640 (favouring control). W&F record +0.448.

## Provenance trail

- Source URLs:
  - Küchemann: primary PDF `study_34_küchemann_2023.pdf`; published version <https://journals.aps.org/prper/abstract/10.1103/PhysRevPhysEducRes.19.020128>
  - Yang: primary PDF `study_38_yang_2025.pdf`
  - Kareem: primary PDF for Kareem 2025
- Cross-check method: manual ledger (F-025, F-026, F-036) + internal-pipeline Stage E sign cross-check (rows 33, 37, 58, 66)
- Confidence: high (verbatim direction-of-effect quotes from each primary)

## Impact on the pooled estimate

These sign reversals are the principal driver of the Higher-Order Thinking Δg = −0.147 shift (V0 → V5') and a substantial share of the Learning Perception Δg = −0.076 shift. Correcting all three signs is the V4 step in the audit's sign-correction pass. See `audit/CALCULATION_LEDGER.md` rows "V4_HOT_signs" and "V5_prime_LPerc".

## Commentary

Reading the abstract of each primary is enough to catch these. The recorded effect points in the opposite direction to the paper's explicit conclusion in every case. For Higher-Order Thinking specifically, this single class of error is what moves the corrected confidence interval to cross zero (V5' g = +0.309 [−0.021, +0.640]) — flipping the conclusion from "ChatGPT helps higher-order thinking" to "the evidence does not exclude no effect or harm."
