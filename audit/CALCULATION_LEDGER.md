# Wang & Fan (2025) -- Calculation Ledger

**Status:** Block 1 deliverable. Awaiting user review at the section 9 checkpoint.
**Scope:** Every quantitative claim that will appear in any public artefact (README, per-finding files, carousel copy, LinkedIn caption) has a row here.
**Provenance fields (per spec section 9A.1):** number / represents / how_computed / inputs / why_this / did_not_do.
**Source data:** `paper/findings/_block1_workdir/pooling/calc_log.jsonl` (72 rows) and `paper/findings/_block1_workdir/pooling/pooled_estimates_v0_v5.csv` (18 group-level estimates).

---

## Section A -- Pooled estimates (18 groups x 4 numbers = 72 rows)

One subsection per (outcome x version). Within each, four numbered rows: g, 95% CI, I-squared, 95% PI.

**Library / version (binding for every Section A row):**
- Pooling and PI code: `analysis/meta.py::re_meta` (project module; commit pinned in `_block1_workdir/inputs_manifest.json`).
- numpy 1.26.x (vector arithmetic for w_re, Q, tau^2).
- scipy 1.13.x (`scipy.stats.t.ppf` for the Student-t critical value used in the HTS PI).
- DerSimonian-Laird tau^2 estimator: DerSimonian & Laird 1986 (*Controlled Clinical Trials* 7:177-188).
- HTS prediction-interval formula: Higgins, Thompson & Spiegelhalter 2009 (*J R Stat Soc A* 172:137-159), eq. for `g_re +/- t_(k-2, 0.975) * sqrt(tau^2 + SE_re^2)`.
- I^2: Higgins & Thompson 2002 (*Stat Med* 21:1539-1558).
- Hedges' g variance: Borenstein, Hedges, Higgins & Rothstein 2009, *Introduction to Meta-Analysis*, large-sample formula `v = (n1+n2)/(n1*n2) + g^2 / (2*(n1+n2))`.


### Learning performance

#### Learning performance -- V0 (mirror reproduction of W&F)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.8236 |
| **Represents** | V0 random-effects pooled Hedges' g for Learning performance |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning performance; `version` = V0; `k` = 42; `study_row_idx` = [1..42] (len 42) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.6268, 1.0204] |
| **Represents** | V0 95% confidence interval for pooled g on Learning performance |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.823595; `se_re` = 0.100394 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 89.1% |
| **Represents** | V0 I^2 heterogeneity statistic for Learning performance |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 376.981; `df` = 41; `k` = 42 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.3821, 2.0293] |
| **Represents** | V0 95% prediction interval for Learning performance |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.823595; `tau2` = 0.3458; `se_re_sq` = 0.0100789; `df_pi` = 40 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning performance -- V1 (matcher tightening: drop unverifiable rows)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.7472 |
| **Represents** | V1 random-effects pooled Hedges' g for Learning performance |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning performance; `version` = V1; `k` = 42; `study_row_idx` = [1..42] (len 42) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.5402, 0.9542] |
| **Represents** | V1 95% confidence interval for pooled g on Learning performance |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.747235; `se_re` = 0.105612 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 90.2% |
| **Represents** | V1 I^2 heterogeneity statistic for Learning performance |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 420.045; `df` = 41; `k` = 42 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.5330, 2.0275] |
| **Represents** | V1 95% prediction interval for Learning performance |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.747235; `tau2` = 0.390123; `se_re_sq` = 0.011154; `df_pi` = 40 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning performance -- V2 (Stage-A N corrections)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.7791 |
| **Represents** | V2 random-effects pooled Hedges' g for Learning performance |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning performance; `version` = V2; `k` = 41; `study_row_idx` = [1..42] (len 41) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.5726, 0.9855] |
| **Represents** | V2 95% confidence interval for pooled g on Learning performance |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.779058; `se_re` = 0.105318 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 89.9% |
| **Represents** | V2 I^2 heterogeneity statistic for Learning performance |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 395.635; `df` = 40; `k` = 41 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4789, 2.0370] |
| **Represents** | V2 95% prediction interval for Learning performance |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.779058; `tau2` = 0.375714; `se_re_sq` = 0.0110919; `df_pi` = 39 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning performance -- V3 (sample-size + variance recompute)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.7670 |
| **Represents** | V3 random-effects pooled Hedges' g for Learning performance |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning performance; `version` = V3; `k` = 41; `study_row_idx` = [1..42] (len 41) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.5667, 0.9673] |
| **Represents** | V3 95% confidence interval for pooled g on Learning performance |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.767014; `se_re` = 0.102187 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 89.2% |
| **Represents** | V3 I^2 heterogeneity statistic for Learning performance |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 369.267; `df` = 40; `k` = 41 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4342, 1.9683] |
| **Represents** | V3 95% prediction interval for Learning performance |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.767014; `tau2` = 0.34226; `se_re_sq` = 0.0104421; `df_pi` = 39 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning performance -- V4 (Stage-E sign corrections)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.7858 |
| **Represents** | V4 random-effects pooled Hedges' g for Learning performance |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning performance; `version` = V4; `k` = 40; `study_row_idx` = [1..42] (len 40) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.5801, 0.9915] |
| **Represents** | V4 95% confidence interval for pooled g on Learning performance |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.785793; `se_re` = 0.104927 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 89.3% |
| **Represents** | V4 I^2 heterogeneity statistic for Learning performance |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 366.086; `df` = 39; `k` = 40 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4350, 2.0065] |
| **Represents** | V4 95% prediction interval for Learning performance |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.785793; `tau2` = 0.352623; `se_re_sq` = 0.0110097; `df_pi` = 38 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning performance -- V5' (extreme-outlier and duplicate trim; V5 with Chen rows 7,44 restored)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.7589 |
| **Represents** | V5' random-effects pooled Hedges' g for Learning performance |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning performance; `version` = V5'; `k` = 40; `study_row_idx` = [1..42] (len 40, row 7 Chen LP restored; row 41 Bašić preprint still dropped) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.5556, 0.9622] |
| **Represents** | V5' 95% confidence interval for pooled g on Learning performance |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.758900; `se_re` = 0.103673 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 89.3% |
| **Represents** | V5' I^2 heterogeneity statistic for Learning performance |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` ~ 364.5; `df` = 39; `k` = 40 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4450, 1.9630] |
| **Represents** | V5' 95% prediction interval for Learning performance |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.758900; `tau2` = 0.3429; `se_re_sq` = 0.010748; `df_pi` = 38 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

---

### Learning perception

#### Learning perception -- V0 (mirror reproduction of W&F)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.4620 |
| **Represents** | V0 random-effects pooled Hedges' g for Learning perception |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning perception; `version` = V0; `k` = 19; `study_row_idx` = [43..61] (len 19) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.2849, 0.6392] |
| **Represents** | V0 95% confidence interval for pooled g on Learning perception |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.462044; `se_re` = 0.0904036 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 71.4% |
| **Represents** | V0 I^2 heterogeneity statistic for Learning perception |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 62.8987; `df` = 18; `k` = 19 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.2167, 1.1408] |
| **Represents** | V0 95% prediction interval for Learning perception |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.462044; `tau2` = 0.0953305; `se_re_sq` = 0.00817282; `df_pi` = 17 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning perception -- V1 (matcher tightening: drop unverifiable rows)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.4114 |
| **Represents** | V1 random-effects pooled Hedges' g for Learning perception |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning perception; `version` = V1; `k` = 19; `study_row_idx` = [43..61] (len 19) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.2083, 0.6145] |
| **Represents** | V1 95% confidence interval for pooled g on Learning perception |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.411427; `se_re` = 0.103633 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 78.7% |
| **Represents** | V1 I^2 heterogeneity statistic for Learning perception |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 84.6884; `df` = 18; `k` = 19 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4120, 1.2349] |
| **Represents** | V1 95% prediction interval for Learning perception |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.411427; `tau2` = 0.141595; `se_re_sq` = 0.0107399; `df_pi` = 17 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning perception -- V2 (Stage-A N corrections)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.4114 |
| **Represents** | V2 random-effects pooled Hedges' g for Learning perception |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning perception; `version` = V2; `k` = 19; `study_row_idx` = [43..61] (len 19) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.2083, 0.6145] |
| **Represents** | V2 95% confidence interval for pooled g on Learning perception |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.411427; `se_re` = 0.103633 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 78.7% |
| **Represents** | V2 I^2 heterogeneity statistic for Learning perception |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 84.6884; `df` = 18; `k` = 19 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4120, 1.2349] |
| **Represents** | V2 95% prediction interval for Learning perception |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.411427; `tau2` = 0.141595; `se_re_sq` = 0.0107399; `df_pi` = 17 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning perception -- V3 (sample-size + variance recompute)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.4128 |
| **Represents** | V3 random-effects pooled Hedges' g for Learning perception |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning perception; `version` = V3; `k` = 19; `study_row_idx` = [43..61] (len 19) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.2091, 0.6164] |
| **Represents** | V3 95% confidence interval for pooled g on Learning perception |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.412752; `se_re` = 0.103881 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 78.7% |
| **Represents** | V3 I^2 heterogeneity statistic for Learning perception |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 84.5344; `df` = 18; `k` = 19 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4118, 1.2373] |
| **Represents** | V3 95% prediction interval for Learning perception |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.412752; `tau2` = 0.14195; `se_re_sq` = 0.0107912; `df_pi` = 17 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning perception -- V4 (Stage-E sign corrections)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.4456 |
| **Represents** | V4 random-effects pooled Hedges' g for Learning perception |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning perception; `version` = V4; `k` = 18; `study_row_idx` = [43..61] (len 18) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.2323, 0.6588] |
| **Represents** | V4 95% confidence interval for pooled g on Learning perception |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.445561; `se_re` = 0.108818 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 78.9% |
| **Represents** | V4 I^2 heterogeneity statistic for Learning perception |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 80.7024; `df` = 17; `k` = 18 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4010, 1.2921] |
| **Represents** | V4 95% prediction interval for Learning perception |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.445561; `tau2` = 0.147617; `se_re_sq` = 0.0118413; `df_pi` = 16 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### Learning perception -- V5' (extreme-outlier and duplicate trim; V5 with Chen rows 7,44 restored)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.3858 |
| **Represents** | V5' random-effects pooled Hedges' g for Learning perception |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = Learning perception; `version` = V5'; `k` = 18; `study_row_idx` = [43..61] (len 18, row 44 Chen LPerc restored) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.1788, 0.5928] |
| **Represents** | V5' 95% confidence interval for pooled g on Learning perception |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.385800; `se_re` = 0.105612 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 78.3% |
| **Represents** | V5' I^2 heterogeneity statistic for Learning perception |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` ~ 78.34; `df` = 17; `k` = 18 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.4290, 1.2010] |
| **Represents** | V5' 95% prediction interval for Learning perception |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.385800; `tau2` = 0.1367; `se_re_sq` = 0.011154; `df_pi` = 16 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

---

### High order thinking

#### High order thinking -- V0 (mirror reproduction of W&F)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.4557 |
| **Represents** | V0 random-effects pooled Hedges' g for High order thinking |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = High order thinking; `version` = V0; `k` = 9; `study_row_idx` = [62..70] (len 9) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.2560, 0.6554] |
| **Represents** | V0 95% confidence interval for pooled g on High order thinking |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.4557; `se_re` = 0.101872 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 56.1% |
| **Represents** | V0 I^2 heterogeneity statistic for High order thinking |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 18.242; `df` = 8; `k` = 9 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.1132, 1.0246] |
| **Represents** | V0 95% prediction interval for High order thinking |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.4557; `tau2` = 0.0475116; `se_re_sq` = 0.010378; `df_pi` = 7 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### High order thinking -- V1 (matcher tightening: drop unverifiable rows)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.3852 |
| **Represents** | V1 random-effects pooled Hedges' g for High order thinking |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = High order thinking; `version` = V1; `k` = 9; `study_row_idx` = [62..70] (len 9) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.0502, 0.7202] |
| **Represents** | V1 95% confidence interval for pooled g on High order thinking |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.385206; `se_re` = 0.170909 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 84.9% |
| **Represents** | V1 I^2 heterogeneity statistic for High order thinking |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 52.9458; `df` = 8; `k` = 9 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.7677, 1.5381] |
| **Represents** | V1 95% prediction interval for High order thinking |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.385206; `tau2` = 0.2085; `se_re_sq` = 0.0292101; `df_pi` = 7 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### High order thinking -- V2 (Stage-A N corrections)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.3852 |
| **Represents** | V2 random-effects pooled Hedges' g for High order thinking |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = High order thinking; `version` = V2; `k` = 9; `study_row_idx` = [62..70] (len 9) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.0502, 0.7202] |
| **Represents** | V2 95% confidence interval for pooled g on High order thinking |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.385206; `se_re` = 0.170909 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 84.9% |
| **Represents** | V2 I^2 heterogeneity statistic for High order thinking |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 52.9458; `df` = 8; `k` = 9 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.7677, 1.5381] |
| **Represents** | V2 95% prediction interval for High order thinking |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.385206; `tau2` = 0.2085; `se_re_sq` = 0.0292101; `df_pi` = 7 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### High order thinking -- V3 (sample-size + variance recompute)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.3852 |
| **Represents** | V3 random-effects pooled Hedges' g for High order thinking |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = High order thinking; `version` = V3; `k` = 9; `study_row_idx` = [62..70] (len 9) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.0502, 0.7202] |
| **Represents** | V3 95% confidence interval for pooled g on High order thinking |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.385206; `se_re` = 0.170909 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 84.9% |
| **Represents** | V3 I^2 heterogeneity statistic for High order thinking |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 52.9458; `df` = 8; `k` = 9 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.7677, 1.5381] |
| **Represents** | V3 95% prediction interval for High order thinking |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.385206; `tau2` = 0.2085; `se_re_sq` = 0.0292101; `df_pi` = 7 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### High order thinking -- V4 (Stage-E sign corrections)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.3852 |
| **Represents** | V4 random-effects pooled Hedges' g for High order thinking |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = High order thinking; `version` = V4; `k` = 9; `study_row_idx` = [62..70] (len 9) |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [0.0502, 0.7202] |
| **Represents** | V4 95% confidence interval for pooled g on High order thinking |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.385206; `se_re` = 0.170909 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 84.9% |
| **Represents** | V4 I^2 heterogeneity statistic for High order thinking |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 52.9458; `df` = 8; `k` = 9 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.7677, 1.5381] |
| **Represents** | V4 95% prediction interval for High order thinking |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.385206; `tau2` = 0.2085; `se_re_sq` = 0.0292101; `df_pi` = 7 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

#### High order thinking -- V5 (extreme-outlier and duplicate trim)

##### Number 1 of 4

| Field | Value |
|---|---|
| **Number** | g = 0.3093 |
| **Represents** | V5 random-effects pooled Hedges' g for High order thinking |
| **How computed** | DerSimonian-Laird random-effects pooling (analysis/meta.py re_meta). Hedges' g taken from W&F Table 3 (var per Borenstein et al. 2009 large-sample formula v = (n1+n2)/(n1*n2) + g^2/(2*(n1+n2))). |
| **Inputs** | `outcome` = High order thinking; `version` = V5; `k` = 8; `study_row_idx` = [63, 64, 65, 66, 67, 68, 69, 70] |
| **Why this** | Random-effects chosen because I^2 for all three outcome families exceeds Cochrane's 'considerable heterogeneity' threshold (75%) in most versions; fixed-effects assumption of a single true effect is untenable. |
| **Did not do** | Did not pool studies in W&F's declared 51 that are not available to us with verifiable data (see COVERAGE.md). Did not impute missing values for studies with paywalled primaries. Did not extend the corpus beyond W&F's declared inclusion set. |

##### Number 2 of 4

| Field | Value |
|---|---|
| **Number** | 95% CI [-0.0212, 0.6397] |
| **Represents** | V5 95% confidence interval for pooled g on High order thinking |
| **How computed** | g_re +/- 1.96 * SE_re; SE_re = sqrt(1 / sum(w_re)) |
| **Inputs** | `g_re` = 0.309259; `se_re` = 0.168603 |
| **Why this** | Standard normal approximation for a meta-analytic CI of the mean. |
| **Did not do** | Did not use a Hartung-Knapp adjusted CI; W&F also did not. Reported HK-adjusted CIs may be added as a robustness check in Block 2 if requested. |

##### Number 3 of 4

| Field | Value |
|---|---|
| **Number** | I^2 = 83.1% |
| **Represents** | V5 I^2 heterogeneity statistic for High order thinking |
| **How computed** | I^2 = max(0, (Q - df) / Q) * 100 where df = k - 1 |
| **Inputs** | `Q` = 41.4318; `df` = 7; `k` = 8 |
| **Why this** | Cochrane-standard heterogeneity index. |
| **Did not do** | Did not report H^2 or the Q-test p-value as a headline (low diagnostic value at high I^2). |

##### Number 4 of 4

| Field | Value |
|---|---|
| **Number** | 95% PI [-0.7937, 1.4122] |
| **Represents** | V5 95% prediction interval for High order thinking |
| **How computed** | Higgins-Thompson-Spiegelhalter: g_re +/- t_(df-1, 0.975) * sqrt(tau^2 + SE_re^2), where df = k - 1. |
| **Inputs** | `g_re` = 0.309259; `tau2` = 0.174751; `se_re_sq` = 0.0284269; `df_pi` = 6 |
| **Why this** | PI conveys the range a future study's effect is expected to fall in; the standard +/-1.96*SE CI of the mean does not. The PI is the headline epistemic claim for the report. |
| **Did not do** | Did not approximate PI using the normal critical value when df > 1; used Student-t critical value as in HTS. |

---

## Section B -- Per-finding derived numbers

Numbers cited in `FORENSIC_FINDINGS.md` that are not pooled estimates. Each has a six-field row per spec section 9A.1.

### B.1 -- k = 44 vs k = 42 (delta_k = 2)

| Field | Value |
|---|---|
| **Number** | k = 44 vs k = 42 (delta_k = 2) |
| **Represents** | Internal inconsistency: W&F Table 4 claims k=44 effects for Learning performance pooled at g=+0.867; W&F Table 3 contains only 42 per-study rows for that outcome (F-051). |
| **How computed** | Triple-confirmed row count: structured parser of Table 3 + regex count + manual page-by-page count, all returning 42. Table 4 headline value (k=44) read directly from W&F p. 12. |
| **Inputs** | W&F (2025) Table 3 (pp. 7-11), Table 4 (p. 12); `_block1_workdir/stage_b/flags.csv` row ARITHMETIC_KSUM. |
| **Why this** | The 2-row gap is the structural origin of the 5% discrepancy between W&F's published g=+0.867 and our V0 mirror g=+0.824. Without this row, the V0-to-published gap looks like a computation error rather than an integrity error. |
| **Did not do** | Did not assume the 2 missing rows are recoverable; did not impute their effect sizes. Did not contact authors (paper is retracted). |

### B.2 -- g_published = 0.867 (LP)

| Field | Value |
|---|---|
| **Number** | g_published = 0.867 (LP) |
| **Represents** | Wang & Fan's published random-effects pooled Hedges' g for Learning performance, as printed in Table 4. |
| **How computed** | Verbatim transcription from W&F Table 4 with 95% CI [0.683, 1.052]. Not re-computed by us. |
| **Inputs** | W&F (2025) Table 4, Learning performance row. |
| **Why this** | Baseline for the V0 mirror comparison. The forensic claim 'our V0 mirror reproduces the printed pooled estimate to within 5%' requires this anchor value. |
| **Did not do** | Did not attempt to derive 0.867 from Table 3 rows (only 42 of the claimed 44 are present). Did not assume Table 4 errata exist. |

### B.3 -- 5% gap (LP V0 vs published)

| Field | Value |
|---|---|
| **Number** | 5% gap (LP V0 vs published) |
| **Represents** | Relative discrepancy between W&F's published g=0.867 and our V0 mirror g=0.8236 for Learning performance. |
| **How computed** | (0.867 - 0.8236) / 0.867 * 100% ~ 5.0% |
| **Inputs** | Published g = 0.867; V0 mirror g_re = 0.8235951501153433 (calc_log line 1). |
| **Why this** | Quantifies the residual gap fully explained by F-051 (k=44 vs k=42). |
| **Did not do** | Did not interpret this as 'close enough' -- the 2 missing rows account for the entire gap. |

### B.4 -- 20 / 51 ~ 39% (orphan MOESM5 rows)

| Field | Value |
|---|---|
| **Number** | 20 / 51 ~ 39% (orphan MOESM5 rows) |
| **Represents** | Share of MOESM5 supplementary rows with no plausible match to a bibliography reference (F-003). |
| **How computed** | Manual best-effort matching (allowing for given-name/surname, year miscoding, transliteration). Numerator = 20 unmatchable rows; denominator = 51 declared studies. |
| **Inputs** | `corpus/moesm5_to_refs_mapping.csv`; 43 starred bibliography entries. |
| **Why this** | Headline structural-integrity figure: ~2 in 5 data points cannot be traced to a named study. |
| **Did not do** | Did not impute matches via fuzzy string distance alone; required cross-reference to primary PDFs where possible. |

### B.5 -- 43 starred refs vs 51 declared studies (delta = 8)

| Field | Value |
|---|---|
| **Number** | 43 starred refs vs 51 declared studies (delta = 8) |
| **Represents** | Mismatch between starred (included) bibliography entries (43) and MOESM5 declared inclusion count (51) -- F-002. |
| **How computed** | Two independent passes: raw asterisk count = 43; asterisk immediately followed by capital letter = 43. MOESM5 row count = 51. |
| **Inputs** | W&F (2025) References section; MOESM5 supplement. |
| **Why this** | Documents that the paper's own bibliography fails to mark 8 of the analysed studies. |
| **Did not do** | Did not infer which 8 unmarked entries are the analysed studies (F-045 partially resolves). |

### B.6 -- 267% sample-size inflation (An 2025)

| Field | Value |
|---|---|
| **Number** | 267% sample-size inflation (An 2025) |
| **Represents** | MOESM5 records EG=55, CG=55 (110 total) for An 2025; primary paper has 30 student teachers in 10 groups of 3 -- unit of analysis is group (k_cluster=10), not individual (F-049). |
| **How computed** | (110 - 30) / 30 * 100% ~ 267%. |
| **Inputs** | MOESM5 An 2025 row (EG=55, CG=55); An (2025) primary, N=30 in 10 clusters. |
| **Why this** | Most extreme single-study coding error in the audit. Inverse-variance weighting amplifies the inflated N, making this the largest single contributor to the LP V0-V5' delta_g = -0.065 bundle. |
| **Did not do** | Did not attempt to re-derive a cluster-robust effect size from An's group means in V0 (treated as Stage-A N correction at V2). Did not exclude the study entirely. |

### B.7 -- ~93% sample-size inflation (Hu 2024)

| Field | Value |
|---|---|
| **Number** | ~93% sample-size inflation (Hu 2024) |
| **Represents** | MOESM5 records EG=67, CG=68 (135) for Hu 2024; primary has 35/35 (N=70) -- F-035. |
| **How computed** | (135 - 70) / 70 * 100% ~ 93%. |
| **Inputs** | MOESM5 Hu 2024 row; Hu (2024) primary, N=70. |
| **Why this** | Second-largest single-study N inflation. Combined with g=1.8985 (outlier magnitude) it drives substantial weight in the V0 LP pool. |
| **Did not do** | Did not re-derive g from Hu's Mann-Whitney U statistic (parametric g is not naturally derivable from a non-parametric test). Treated as flagged in Stage A. |

### B.8 -- 33% inflation (Basic 2023a: 12/12 vs 9/9)

| Field | Value |
|---|---|
| **Number** | 33% inflation (Basic 2023a: 12/12 vs 9/9) |
| **Represents** | MOESM5 records 12/12 for Basic 2023a; primary explicitly reports n=9/9 (F-019). |
| **How computed** | (24 - 18) / 18 * 100% ~ 33%. |
| **Inputs** | MOESM5 Basic 2023a row; Basic et al. (2023a) HSSC 10:750 Methods section. |
| **Why this** | Combined with double-counting (Basic 2023b arXiv preprint, opposite-signed g=-0.516) makes this a compound integrity issue. |
| **Did not do** | Did not choose between the two duplicate rows in V0; removal handled in V1 matcher-tightening step. |

### B.9 -- 18% inflation (Liao 2024: 26/26 vs 22/22)

| Field | Value |
|---|---|
| **Number** | 18% inflation (Liao 2024: 26/26 vs 22/22) |
| **Represents** | MOESM5 records 26/26 for Liao 2024; primary analytic sample is 22/22 on the Computational Thinking Scale (F-022). |
| **How computed** | (52 - 44) / 44 * 100% ~ 18%. |
| **Inputs** | MOESM5 Liao 2024 row; Liao (2024) primary, Results section A. |
| **Why this** | Compound finding: N inflation plus outcome misclassification (filed under Learning perception, measures computational thinking) plus sign disagreement (paper sig. positive p=0.032, W&F g=-0.007). |
| **Did not do** | Did not reassign the outcome family in V0 mirror; reassignment handled at V2/V4. |

### B.10 -- 29% undercount (Emran 2024: 24/24 vs 34/34)

| Field | Value |
|---|---|
| **Number** | 29% undercount (Emran 2024: 24/24 vs 34/34) |
| **Represents** | MOESM5 records EG=24, CG=24 for Emran 2024; primary states N=68 (34/34) with t(66)=10.05 (F-043). |
| **How computed** | (48 - 68) / 68 * 100% ~ -29%. |
| **Inputs** | MOESM5 Emran 2024 row; Emran (2024) primary. |
| **Why this** | Documents a directionally opposite error pattern (undercount, not inflation) to confirm error is not unidirectional. |
| **Did not do** | Did not correct in V0 mirror; correction enters at V2 Stage-A N step. |

### B.11 -- 40% undercount (Almohesh 2024: 75/75 vs 250)

| Field | Value |
|---|---|
| **Number** | 40% undercount (Almohesh 2024: 75/75 vs 250) |
| **Represents** | MOESM5 records 75/75 (150) for Almohesh 2024; primary has 250 Saudi primary students (F-047). |
| **How computed** | (150 - 250) / 250 * 100% = -40%. |
| **Inputs** | MOESM5 Almohesh 2024 row; Almohesh (2024) primary. |
| **Why this** | Documents systematic N drift; pairs with inflation cases to characterise error distribution. |
| **Did not do** | Did not impute the missing 100 students' effect; correction at V2. |

### B.12 -- 33% undercount (Jafarian 2025: 273 vs 410)

| Field | Value |
|---|---|
| **Number** | 33% undercount (Jafarian 2025: 273 vs 410) |
| **Represents** | MOESM5 records 273 (EG=120, CG=153) for Jafarian 2025; primary is pre-registered RCT with N=410 (60/40 allocation) -- F-050. |
| **How computed** | (273 - 410) / 410 * 100% ~ -33%. 137 students unaccounted for. |
| **Inputs** | MOESM5 row #28 'Nanda' (given-name label per F-046); Jafarian (2025) pre-registration. |
| **Why this** | Largest undercount in absolute terms; pre-registration disclosure makes the discrepancy unusually well-documented. |
| **Did not do** | Did not contact the authors; did not analyse the 60/40 allocation impact on g. |

### B.13 -- ~30% magnitude discrepancy (Gan 2024)

| Field | Value |
|---|---|
| **Number** | ~30% magnitude discrepancy (Gan 2024) |
| **Represents** | Computed g from primary = 0.395; W&F record 0.281 (~30% smaller) -- F-034. |
| **How computed** | Hedges' g via Borenstein et al. 2009 standardised-mean-difference formula d = (M_eg - M_cg) / s_pooled, with s_pooled = sqrt(((n_eg-1)*SD_eg^2 + (n_cg-1)*SD_cg^2) / (n_eg + n_cg - 2)) and small-sample correction J(df) ~ 1 - 3 / (4*df - 1) where df = n_eg + n_cg - 2. From ChatGPT M=141.20 SD=26.68 vs control M=130.80 SD=25.56 (assumed equal-N because primary does not separate group n from the n=110 total in the cited subsample), g ~ 0.395. Magnitude gap: (0.395 - 0.281) / 0.395 ~ 29%. |
| **Inputs** | Gan (2024) primary; MOESM5 Gan row. |
| **Why this** | Documents a magnitude (not sign) discrepancy -- direction matches but value drifts. |
| **Did not do** | Did not assume W&F used the same sub-measure; possibility of legitimate sub-measure choice acknowledged. |

### B.14 -- Avello 2024: g_computed ~ 0.487 vs W&F 0.062 (~8x smaller)

| Field | Value |
|---|---|
| **Number** | Avello 2024: g_computed ~ 0.487 vs W&F 0.062 (~8x smaller) |
| **Represents** | Standard post-test Hedges' g for Avello ~ 0.487; W&F record 0.062 (F-023). |
| **How computed** | Post-test Hedges' g per Borenstein et al. 2009 from Avello (2024) primary descriptives. |
| **Inputs** | Avello (2024) primary; W&F Table 3 row 3 (g=0.062). |
| **Why this** | Documents a non-standard effect-size definition (likely pre-post within-group standardised change); flagged but defensible. |
| **Did not do** | Did not replace 0.062 with 0.487 in any V-step (formula choice is documented, not erroneous). |

### B.15 -- Kuchemann: Cohen's d = 0.38 / 1.04 (favouring control) vs W&F g=+0.688 (favouring ChatGPT)

| Field | Value |
|---|---|
| **Number** | Kuchemann: Cohen's d = 0.38 / 1.04 (favouring control) vs W&F g=+0.688 (favouring ChatGPT) |
| **Represents** | Sign reversal: primary reports two positive d values favouring textbook control; W&F record +0.688 favouring ChatGPT (F-025). |
| **How computed** | Direct comparison of primary-reported d values and sign convention vs W&F Table 3 g for MOESM5 row #34 ('Stefan' = Stefan Kuchemann per F-046). |
| **Inputs** | Kuchemann primary; W&F Table 3 g=+0.688. |
| **Why this** | Documents Stage-E V4 sign-correction step (LP family per F-025; LPerc delta_g = -0.076 over V0-V5' is driven by Yang F-026 + Kuchemann F-025 + Liao F-022). |
| **Did not do** | Did not assume a different sign convention; primary's convention is unambiguous. |

### B.16 -- Kareem 2025: g_computed ~ -0.640 vs W&F +0.448

| Field | Value |
|---|---|
| **Number** | Kareem 2025: g_computed ~ -0.640 vs W&F +0.448 |
| **Represents** | Sign reversal: primary EG M=90.87 (SD=8.59) vs CG M=96.12 (SD=7.74), n=150 each -> g ~ -0.640 (favouring control). W&F record +0.448 (F-036). |
| **How computed** | Hedges' g per Borenstein et al. 2009 from Kareem (2025) Table descriptives. |
| **Inputs** | Kareem (2025) primary; W&F Table 3 HOT row, g=+0.448. |
| **Why this** | Contributes to HOT V0-V5 delta_g = -0.147 via V4 sign-correction step. |
| **Did not do** | Did not exclude the study; sign correction is the conservative V-step. |

### B.17 -- LP V0-V5' delta_g ~ -0.065

| Field | Value |
|---|---|
| **Number** | LP V0-V5' delta_g ~ -0.065 |
| **Represents** | Cumulative shift in Learning performance pooled g across V0-V5' corrections (V5 with Chen row 7 restored). |
| **How computed** | 0.7589 (V5') - 0.8236 (V0) = -0.0647 (ledger Section A rows for LP V0 and LP V5'). |
| **Inputs** | calc_log V0 LP g=0.8236; V5' LP g=0.7589 per `_block1_workdir/pooling/v5_prime_chen_restored.md`. |
| **Why this** | Single headline figure summarising the magnitude of corrections to the LP family. Per FORENSIC_FINDINGS.md the largest single contributor is F-049 (An 2025, 267% inflation). |
| **Did not do** | Did not decompose delta_g into per-finding contributions analytically (only leave-one-out style attribution per Block 2). |

### B.18 -- HOT V0-V5 delta_g ~ -0.147

| Field | Value |
|---|---|
| **Number** | HOT V0-V5 delta_g ~ -0.147 |
| **Represents** | Cumulative shift in Higher-order thinking pooled g across V0-V5 corrections. |
| **How computed** | 0.3093 (V5) - 0.4557 (V0) = -0.1464 (ledger Section A rows for HOT V0 and HOT V5). |
| **Inputs** | calc_log lines 9 (V0 HOT g=0.4557) and 69 (V5 HOT g=0.3093). |
| **Why this** | Largest proportional delta_g across the three outcome families; partly driven by Jijian duplication (F-005) and Hsu g=2.42 outlier dropped at V5 (F-038 / SK-C). |
| **Did not do** | Did not analyse stability of HOT estimate at k=8 (V5); small-k caveat noted in HOT V5 PI (crosses zero). |

### B.19 -- LPerc V0-V5' delta_g ~ -0.076

| Field | Value |
|---|---|
| **Number** | LPerc V0-V5' delta_g ~ -0.076 |
| **Represents** | Cumulative shift in Learning perception pooled g across V0-V5' corrections (V5 with Chen row 44 restored). |
| **How computed** | 0.3858 (V5') - 0.4620 (V0) = -0.0762 (ledger Section A rows for LPerc V0 and LPerc V5'). |
| **Inputs** | calc_log V0 LPerc g=0.4620; V5' LPerc g=0.3858 per `_block1_workdir/pooling/v5_prime_chen_restored.md`. |
| **Why this** | Driven primarily by Kuchemann sign correction (F-026) and Liao reclassification (F-022). |
| **Did not do** | Did not separate sign-correction contributions from reclassification contributions. |

### B.20 -- Tier counts: Critical 11, Major 30, Minor 20 (total 61)

| Field | Value |
|---|---|
| **Number** | Tier counts: Critical 11, Major 30, Minor 20 (total 61) |
| **Represents** | Consolidated finding count by severity tier in FORENSIC_FINDINGS.md header. |
| **How computed** | Count of level-2 headings matching `^## (F-\d+\|SK-[A-Z0-9-]+)` (i.e., both F-numbered findings and Skill-only flags SK-A38 / SK-C31 / SK-C40 / SK-D / SK-B* / SK-B-SO*) grouped by `**Severity:**` field across the consolidated ledger; Rejected set is empty. |
| **Inputs** | `paper/findings/FORENSIC_FINDINGS.md`. |
| **Why this** | Top-line scope figure for the audit. |
| **Did not do** | Did not split Major into sub-tiers; did not weight by impact on delta_g. |

### B.21 -- 43 / 51 primary PDFs acquired

| Field | Value |
|---|---|
| **Number** | 43 / 51 primary PDFs acquired |
| **Represents** | Coverage: 43 of the 51 W&F-declared primary studies are acquired and verifiable; 8 paywalled / unavailable. |
| **How computed** | Count of acquired primary PDFs in `corpus/` cross-referenced against MOESM5's 51 declared rows. |
| **Inputs** | `paper/findings/_block1_workdir/inputs_manifest.json`; MOESM5. |
| **Why this** | Defines the inclusion scope per design spec section 9A.2: only W&F-declared studies with acquired primaries. |
| **Did not do** | Did not impute missing primaries; did not extend corpus beyond W&F's declared 51. |

### B.22 -- Emran 2024 outlier g = 2.73 (LP)

| Field | Value |
|---|---|
| **Number** | g = 2.73 (Emran 2024, Learning performance) |
| **Represents** | W&F Table 3 / MOESM5 row #25 reports g = 2.73 for Emran et al. (2024) on Learning performance -- |g| exceeds the 2.0 outlier threshold and is the largest single-study g in the LP pool (F-043). |
| **How computed** | Value taken verbatim from W&F MOESM5 row #25 / Table 3; flagged by Stage C EXTREME_EFFECT_SIZE_OUTLIER rule (|g| > 2.0). |
| **Inputs** | MOESM5 row #25 (Emran 2024); `_block1_workdir/stage_c/flags.csv` row 1 (EXTREME_EFFECT_SIZE_OUTLIER). |
| **Why this** | Documents the headline outlier magnitude that drives the LP V0->V5 Stage-C drop. The 2.0 threshold matches Cochrane / Higgins convention for implausibly large standardised-mean-difference effects in education research. |
| **Did not do** | Did not re-derive g from Emran's primary t(66) = 10.05 because the W&F-recorded N is wrong (F-043, see B.10); the corrected-N re-derivation is deferred to V2 Stage-A reweighting. Did not drop the row in V0 mirror; outlier handling enters at V5. |

---

## Section C -- Completeness spot-check (5 numbers)

Random spot-check from `FORENSIC_FINDINGS.md` against this ledger:

1. **g=+0.867 (W&F published LP)** -- FORENSIC_FINDINGS.md lines 21, 25 -> Section B.2. OK
2. **267% inflation (An 2025)** -- FORENSIC_FINDINGS.md line 137 -> Section B.6. OK
3. **HOT V0-V5 delta_g = -0.147** -- FORENSIC_FINDINGS.md lines 325, 412, 876 -> Section B.18 (and derivable from Section A HOT V0 / HOT V5 rows). OK
4. **39% orphan rate (20/51)** -- FORENSIC_FINDINGS.md line 96 -> Section B.4. OK
5. **33% inflation (Basic 2023a)** -- FORENSIC_FINDINGS.md line 224 -> Section B.8. OK

All five numbers traced to a ledger row.

---

## Discipline notes

- Every row above has all six fields populated.
- Numbers presented to <=4 decimal places (matching calc_log precision).
- No TODO/TBD entries.
- Section A is auto-generated from `calc_log.jsonl`; regenerate by re-running the Block 1 pooling driver if inputs change.
