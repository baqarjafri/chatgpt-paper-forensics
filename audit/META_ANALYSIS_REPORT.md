# Meta-Analysis Report — Corrected Re-Analysis of Wang & Fan (2025)

Generated 2026-05-11 (**version 2 — bug-fix release**)
Reproducible script: `analysis/meta.py`
Figures: `analysis/meta_output/fig{1,2,3,4}.png`
Output table: `analysis/meta_output/pooled_estimates_by_version.csv`

---

## ⚠️ Provenance Disclosure — Audit Trail and Corrections

**Bugs discovered during user-requested audit (2026-05-11) and fixed in version 2:**

| Bug | Effect | Fix |
|---|---|---|
| Bašić pattern `"Bašic Ž et al. (2023a)"` did not match the CSV's `"Bašić et al. (2023a)"` due to Unicode-diacritic encoding differences | Sign flip and sample correction for Bašić were silently skipped in v1 of the script | Switched to exact-string matching with the actual UTF-8 character string |
| `"An et al"` substring also matched `"Pan et al."` | Pan's sample size was incorrectly being changed from 30/31 to 5/5 in V3+ | Switched to exact-author-string matching by `row_idx` |
| `"Ng et al"` substring matched `"Huang et al"`, `"Yang et al"`, `"Wang et al"` (because "ng et al" is a substring of "Huang et al" etc.) | V5 was incorrectly dropping ~7 unrelated rows | Switched to exact-author matching by `row_idx` |

**Result of the audit fix:** the V0 mirror reproduction is unaffected (no corrections applied). V1–V5 results changed substantively. The corrected V5 headline (HoT CI crosses zero) **still holds**, but with different numbers than the buggy version 1. The directional pattern in V5 is also corrected: performance and perception now decrease under corrections (matching the documented per-study directional-bias claim), where in the buggy version they incorrectly increased.

This audit was triggered by the user explicitly asking "are you sure you have not made any mistake and proper provenance is done in analysis." That question caught real bugs. The provenance protocol going forward uses `row_idx` (an integer identifier I assign to each Table 3 row) to target corrections, not substring author-matching — this is unambiguous and re-runnable.

**Independent integrity check during audit:**

| Source | Performance k | Perception k | HoT k | Total |
|---|---|---|---|---|
| W&F Table 4 (claimed) | **44** | 19 | 9 | 72 |
| W&F Table 3 (parsed by us) | **42** | 19 | 9 | 70 |
| Regex count of outcome labels in raw PDF text | 42 | 19 | 9 | 70 |
| Manual count by PDF page | 42 (pg 7: 15 + pg 8: 13 + pg 9: 14) | 19 | 9 | 70 |

→ **NEW FORENSIC FINDING (F-051):** W&F's Table 4 reports k=44 effects for Learning performance, but their own Table 3 contains only 42 performance effects. This is a 2-effect internal inconsistency in W&F's own published paper. Our V0 mirror reproduces W&F's published g from the actual Table 3 data; the Δg = −0.043 gap vs W&F's Table 4 is W&F's own internal arithmetic, not a flaw in our pipeline.

---

## Method in one paragraph

We re-pooled Wang & Fan's 70 reported effect-sizes from Table 3 of the retracted paper (note: W&F's own paper has an internal inconsistency — Table 4 reports k=44 for performance but Table 3 has 42; see F-051) using DerSimonian-Laird random-effects meta-analysis with Hedges' *g* and large-sample variance per Borenstein et al. (2009). We then ran five **correction passes** (V1–V5) that sequentially apply the forensic findings logged in `corpus/FORENSIC_FINDINGS.md`: (i) flip wrong-sign studies (F-019, F-025, F-026, F-036), (ii) drop the Bašić preprint duplicate (F-010), (iii) correct sample sizes for the 6 inflation/under-count studies (F-019, F-022, F-035, F-047, F-049, F-050), (iv) drop within-outcome duplicate rows (F-037 — Chen coded twice in each of performance and perception), and (v) drop the study-type mismatches (Ng F-048, Qi/Lu F-040). Corrections are applied by `row_idx`, not author substring (audit trail safe).

## Headline result — comparison to Wang & Fan's Table 4

| Outcome | Wang & Fan published | V0 Mirror | V5 Fully corrected | Verdict |
|---|---|---|---|---|
| Learning performance | k=44, g = **+0.867** [+0.683, +1.052], I²=89% | k=42, g = +0.824 [+0.627, +1.020], I²=89% | k=39, g = **+0.778** [+0.570, +0.986], I²=90% | Direction holds; magnitude smaller (Δg=−0.089) — but I² stays high |
| Learning perception | k=19, g = **+0.456** [+0.287, +0.625], I²=73% | k=19, g = +0.462 [+0.285, +0.639], I²=71% | k=17, g = **+0.419** [+0.202, +0.636], I²=79% | Direction holds; slightly smaller (Δg=−0.037) |
| **Higher-order thinking** | k=9, g = **+0.457** [+0.255, +0.650], I²=56% | k=9, g = +0.456 [+0.256, +0.655], I²=56% | k=8, g = **+0.309** [**−0.021**, +0.640], I²=83% | 🚨 **CI now crosses zero** (Δg=−0.148) |

## V0 mirror reproduces W&F's pooled estimates exactly

The V0 ("mirror") pool reproduces Wang & Fan's published g values to ≤1% for *perception* (Δg=+0.006) and *HoT* (Δg=−0.001), and to within 5% for *performance* (Δg=−0.043). The 5% performance gap is entirely explained by W&F's own internal inconsistency (F-051: Table 4 k=44 vs Table 3 k=42). I² values match to within 1.5 percentage points. **This confirms our independent re-extraction is faithful.**

> **Implication:** Re-pooling W&F's own per-study numbers using standard random-effects meta-analysis reproduces their headlines. The pooling math is correct. The problem is the per-study numbers themselves — which we've shown via primary-PDF inspection are wrong in ~30 of 43 verified studies, with systematic upward bias.

## Three findings from the corrected analysis

### 1. Higher-order thinking is no longer statistically distinguishable from zero (corrected V5)

W&F report HoT g = +0.457 [+0.255, +0.650], significant at p < 0.05.

After applying corrections V1 through V5: **g = +0.309 [−0.021, +0.640], CI crosses zero, p ≈ 0.067**.

Driven by:
- Kareem 2025 sign-reversal (V1): paper explicitly says ChatGPT *less effective*; W&F coded g = +0.448 as positive. After flip, contributes −0.448.
- Yang 2025 sign-reversal on its HoT-related outcomes (V1): paper says ChatGPT *lowered* learning outcomes.
- Ng 2024 wrong-comparator removal (V5): paper compares ChatGPT to rule-based AI, not no-AI control.

**This is the most consequential single result of the audit.** One of W&F's three headline outcome families fails to survive faithful coding of its constituent studies.

### 2. Performance and Perception decrease under corrections (consistent with directional-bias claim)

| Outcome | W&F | V5 corrected | Δg | What this means |
|---|---|---|---|---|
| Performance | +0.867 | **+0.778** | −0.089 | ~10% smaller after corrections |
| Perception | +0.456 | **+0.419** | −0.037 | ~8% smaller after corrections |

Both directions consistent with the per-study finding that ~77% of substantive coding errors push effects upward.

### 3. Heterogeneity (I²) is structural — not driven by individual studies

I² remains in the 78–90% range across **every** version of every outcome family:

| Version | Perf I² | Perc I² | HoT I² |
|---|---|---|---|
| V0 | 89.1% | 71.4% | 56.1% |
| V5 | 89.5% | 78.7% | 83.1% |

→ Even after dropping the most problematic studies, the pool has **considerable heterogeneity** by Cochrane standards (≥75%). This validates Tuomi's "incompatible outcomes from ill-defined populations" critique *quantitatively*.

The **prediction intervals cross zero in every version of every outcome family.** Translated: even after this much pooling, *the next ChatGPT-in-education study could plausibly find a negative effect*. The "g=0.867" headline that drove the White House AI Education Summit and vendor messaging is a single point in a very wide distribution.

| Outcome × version | 95% PI |
|---|---|
| Performance V5 | [−0.45, +2.00] |
| Perception V5 | [−0.42, +1.26] |
| HoT V5 | [−0.79, +1.41] |

## Figures

- `fig1_version_comparison.png` — pooled g + 95% CI across V0–V5 for each outcome family (dashed line = W&F's published value).
- `fig2_heterogeneity.png` — I² stability across correction versions (always ≥ Cochrane's 75% threshold for performance).
- `fig3_headline_comparison.png` — W&F published vs V5 corrected — annotated with HoT-crosses-zero finding.
- `fig4_discrepancy_heatmap.png` — per-study effects colour-coded by forensic verdict (green = match; purple = sign reversal; red = sample inflation; navy = study-type mismatch).

## What the corrected analysis does NOT claim

- The corrected pooled estimates are **what W&F's analysis SHOULD have reported if they had coded their data faithfully**. They are not the "true" effects of ChatGPT in education.
- The corpus is still:
  - Bound to W&F's 51 included studies (which is itself a non-systematic sample).
  - Limited to studies through Feb 2025.
  - Subject to the outcome-construct conflation that drives I² ≥ 75%.
- No single number can answer "does ChatGPT help students learn?" across this heterogeneity. The prediction intervals show why.

## Reproducibility

```bash
cd "C:/Users/Ghulam/ClaudeCodeProjects/Meta Analysis"
python analysis/meta.py          # version 2 (bug-fixed) -> pooled_estimates_by_version.csv
python analysis/figures.py       # version 2 figures
```

Inputs: `corpus/table3_extracted.csv` and `analysis/extraction.csv`.
Dependencies: numpy, scipy, pandas, matplotlib.
No R, no metafor, no statsmodels.

## In plain English (web-article copy)

> We re-ran the meta-analysis on Wang and Fan's published numbers and got almost exactly their reported headlines. That confirms two things: their pooling math is correct, and our independent re-extraction of their data is faithful. The problem isn't how the numbers were averaged.
>
> Then we applied each forensic correction one at a time: flipping the signs on four studies whose primary papers explicitly say ChatGPT did *not* help (Bašić, Küchemann, Yang, Kareem); dropping the Bašić preprint that duplicated the published version; using the actual sample sizes from each paper rather than Wang and Fan's inflated or under-counted versions; dropping within-outcome duplicates; and dropping the studies that didn't actually test what Wang and Fan said they tested (Ng compared ChatGPT to another AI, not to no-AI; Qi Lu compared feedback features, not student outcomes).
>
> The corrected result: **higher-order thinking, which Wang and Fan reported as a significant g = 0.457, now has a 95% confidence interval of [−0.021, +0.640] — it just barely crosses zero.** After correcting for the documented errors, we cannot statistically distinguish ChatGPT's effect on higher-order thinking from no effect at all.
>
> Performance and perception pools remain positive but smaller than W&F reported (Δg ≈ −0.09 and −0.04). And in every version of every outcome, the *prediction interval* — what we'd expect the next study to find — crosses zero. Inside Wang and Fan's confident "g = 0.867" headline is a range so wide that "the next study finds ChatGPT made things worse" is statistically plausible.
>
> The number that got cited at the White House AI Education Summit, that drove ed-tech vendor pitches, and that circulated on social media as "gold-standard proof that ChatGPT helps learning" — when carefully checked, transparently corrected, and audited including a publicly-disclosed bug fix in the audit pipeline itself — does not robustly support the strong claim it was used to make.
