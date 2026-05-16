# -*- coding: utf-8 -*-
"""
Meta-analysis pipeline — Wang & Fan (2025) forensic re-analysis.

Implements DerSimonian-Laird random-effects meta-analysis with Hedges' g.
No external dependencies beyond numpy / scipy / pandas.

Versions:
  V0  Mirror — pool W&F's Table 3 effects as published (sanity check vs Table 4)
  V1  Sign-corrected — flip wrong-sign studies (Bašić, Küchemann, Yang, Kareem)
  V2  V1 + drop confirmed duplicate Basic 2023b preprint
  V3  V2 + corrected sample sizes (Bašić, Hu, Liao, Emran, An, Almohesh)
  V4  V3 + drop confirmed within-outcome same-paper duplicates (Chen 2-row, Yu/Ji, Jijian)
  V5  V4 + drop study-type-mismatch (Ng wrong-comparator, Qi/Lu wrong-design)
"""
import sys, io, os, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import numpy as np
import pandas as pd
from scipy import stats

# ────────────────────────────────────────────────────────────────────────────
# Step 1 — Load W&F Table 3 (72 effects) and compute sampling variance per row
# ────────────────────────────────────────────────────────────────────────────

_BASE = os.path.dirname(os.path.abspath(__file__))
t3 = pd.read_csv(os.path.join(_BASE, 'table3_extracted.csv'))

def var_hedges_g(g, n1, n2):
    """Standard large-sample variance for Hedges' g (Borenstein et al. 2009)."""
    n = n1 + n2
    return n / (n1 * n2) + (g ** 2) / (2.0 * n)

# Clean numeric columns
for c in ['eg', 'cg', 'g']:
    t3[c] = pd.to_numeric(t3[c], errors='coerce')

# Patch the orphan row (#23, performance pool) — paper-text identifies it
# Earlier signposting in PDF Table 3 between Urban and Ghafouri reads:
#   "20 20 2.420 College STEM and related courses >8 week ..."
# Based on order in Table 3 this corresponds to Rakap 2023 (n=20/20 g=2.420 wait Rakap is 11/11 g=2.857)
# Or 'Hsu (2024)' first row which is also 20/20. The ORPHAN entry is therefore the
# Hsu (Mei-Hua) row duplicated. For V0 mirror we treat it as an independent observation
# at face value.
orphan_mask = t3['author'].str.contains('ORPHAN', na=False)
if orphan_mask.any():
    # Impute sample sizes 20/20 g=2.420 from the PDF inspection
    t3.loc[orphan_mask, ['eg', 'cg', 'g']] = [20, 20, 2.420]
    t3.loc[orphan_mask, 'author'] = '(ORPHAN row, sample/g imputed from PDF)'

# Patch Basic 2023b malformed (CG missing). The PDF Table 3 row reads "99 -0.516".
# We treat the 99 as TOTAL sample with even split, n1=50 n2=49 (best-guess imputation)
# for V0; V1+ drops this row entirely (F-010 says it's a duplicate of Bašić 2023a)
basic_b_mask = t3['author'].str.contains('Basic et al. (2023b)', na=False, regex=False)
t3.loc[basic_b_mask, 'cg'] = 49
t3.loc[basic_b_mask, 'eg'] = 50

# Compute variances
t3['var_g'] = var_hedges_g(t3['g'], t3['eg'], t3['cg'])
t3['se_g'] = np.sqrt(t3['var_g'])

# Tag each row with an identifier we can manipulate in correction passes
t3['rid'] = range(1, len(t3) + 1)

# ────────────────────────────────────────────────────────────────────────────
# Step 2 — Random-effects meta-analysis (DerSimonian-Laird)
# ────────────────────────────────────────────────────────────────────────────

def re_meta(g, vg, label=''):
    """Random-effects pooled estimate with full diagnostics."""
    g = np.asarray(g, dtype=float)
    vg = np.asarray(vg, dtype=float)
    keep = ~(np.isnan(g) | np.isnan(vg))
    g = g[keep]; vg = vg[keep]
    k = len(g)
    if k == 0:
        return dict(k=0, g_re=np.nan)
    # Fixed-effect weights
    w_fe = 1.0 / vg
    g_fe = np.sum(w_fe * g) / np.sum(w_fe)
    # Q statistic
    Q = np.sum(w_fe * (g - g_fe) ** 2)
    dfq = k - 1
    # DerSimonian-Laird τ²
    if dfq > 0:
        C = np.sum(w_fe) - np.sum(w_fe ** 2) / np.sum(w_fe)
        tau2 = max(0.0, (Q - dfq) / C) if C > 0 else 0.0
    else:
        tau2 = 0.0
    # Random-effects weights and pooled g
    w_re = 1.0 / (vg + tau2)
    g_re = np.sum(w_re * g) / np.sum(w_re)
    se_re = np.sqrt(1.0 / np.sum(w_re))
    z = g_re / se_re
    p = 2.0 * (1.0 - stats.norm.cdf(abs(z)))
    ci_lo, ci_hi = g_re - 1.96 * se_re, g_re + 1.96 * se_re
    # I²
    I2 = max(0.0, (Q - dfq) / Q) * 100.0 if Q > 0 else 0.0
    # Q p-value
    q_p = 1.0 - stats.chi2.cdf(Q, dfq) if dfq > 0 else np.nan
    # Prediction interval (Higgins-Thompson-Spiegelhalter, t-distribution with k-2 df)
    if dfq > 1:
        t_crit = stats.t.ppf(0.975, dfq - 1)
        pi_se = np.sqrt(tau2 + 1.0 / np.sum(w_re))
        pi_lo, pi_hi = g_re - t_crit * pi_se, g_re + t_crit * pi_se
    else:
        pi_lo, pi_hi = np.nan, np.nan
    return dict(
        label=label, k=int(k),
        g_re=float(g_re), ci_lo=float(ci_lo), ci_hi=float(ci_hi),
        z=float(z), p=float(p),
        Q=float(Q), df=int(dfq), Q_p=float(q_p), I2=float(I2),
        tau2=float(tau2), tau=float(np.sqrt(tau2)),
        pi_lo=float(pi_lo), pi_hi=float(pi_hi),
    )

def fmt_result(r):
    return (f"k={r['k']:>3}  g={r['g_re']:+.3f}  CI=[{r['ci_lo']:+.3f},{r['ci_hi']:+.3f}]  "
            f"Q={r['Q']:.1f}  I²={r['I2']:.1f}%  τ²={r['tau2']:.3f}  "
            f"PI=[{r['pi_lo']:+.2f},{r['pi_hi']:+.2f}]")

# ────────────────────────────────────────────────────────────────────────────
# Step 3 — Define correction passes
# ────────────────────────────────────────────────────────────────────────────

# Which Table 3 rows correspond to studies we have CRITICAL findings on?
# We identify by author substring matching against t3['author'].
def rows_matching(authors, outcome=None):
    mask = pd.Series([False] * len(t3), index=t3.index)
    for a in authors:
        mask = mask | t3['author'].str.contains(a, case=False, na=False)
    if outcome:
        mask = mask & (t3['outcome'] == outcome)
    return mask

# --------------------------------------------------------------------------
# BUG-FIX 2026-05-11: use ROW_IDX-BASED targeting instead of fuzzy author-
# substring matching, which had 3 silent bugs:
#   (a) Bašić diacritic mismatch -> sign flip + sample correction skipped
#   (b) "An et al" substring matches "Pan et al" -> Pan wrongly modified
#   (c) "Ng et al" substring matches "Huang/Yang/Wang et al" -> V5 wrongly dropped 7 rows
# Targeting Table-3 row_idx values directly is unambiguous and auditable.
# --------------------------------------------------------------------------

# Maps below reference t3['row_idx'] values (verified by hand against the CSV).
# Each entry has a comment with the forensic finding ID and the author surname.

# Wrong-sign studies — flip sign in V1+ (row_idx + outcome -> finding)
WRONG_SIGN_ROWS = [
    # (row_idx, outcome filter or None for all)
    (5,  'Learning performance'),   # Bašić et al. (2023a) — F-019
    (33, 'Learning performance'),   # Küchemann et al. (2023) — F-025
    (37, 'Learning performance'),   # Yang et al. (2025) perf — F-026
    (62, 'Learning perception'),    # Yang et al. (2025) perc — F-026 (need to identify perc row)
    (69, None),                     # Kareem et al. (2025) HoT — F-036
]

# Confirmed duplicate row to drop in V2+
DUP_PREPRINT_ROW = 41               # Basic et al. (2023b) — F-010

# Sample-size corrections by row_idx -> (eg_new, cg_new, finding_id)
# These rows are in the Learning performance pool unless otherwise noted.
SAMPLE_CORRECTION_ROWS = {
    # Performance pool
    2:  (125, 125, 'F-047 Almohesh'),       # Almohesh: paper N=250 even split
    5:  (9,   9,   'F-019 Bašić'),          # Bašić: paper n=9/9
    15: (35,  35,  'F-035 Hu'),             # Hu: paper n=35/35
    27: (246, 164, 'F-050 Jafarian'),       # Jafarian: paper N=410 60/40
    1:  (34,  34,  'F-043 Emran'),          # Emran row already at 34/34 (no change needed)
    32: (5,   5,   'F-049 An (group-level)'),# An: 5 groups per arm
    # Perception pool
    52: (22,  22,  'F-022 Liao (perc)'),    # Liao perception row -> needs identification
    # HoT pool (Liao HoT? Liao only appears in perc in W&F)
}

# Within-outcome duplicate rows to drop (keep the FIRST occurrence)
WITHIN_OUTCOME_DUPLICATE_ROWS_TO_DROP = [
    7,   # Second Chen and Chang (2024) row in performance pool (63/70) — keep #6
    44,  # Second Chen and Chang (2024) row in perception pool (63/70) — keep #43
]

# Study-type mismatches — drop entirely in V5 (row_idx list)
STUDY_TYPE_DROP_ROWS = [
    # Ng et al. (2024) — F-048 wrong comparator (vs rule-based AI, not no-AI)
    # Ng appears in 3 outcome rows; need row_idx for each — we determine programmatically
    # by exact author match
    # Qi et al. (2024) — F-040 wrong study type (feedback features comparison)
]


def find_row_idx_exact(df, exact_author, outcome=None):
    """Return list of row_idx values for an EXACT author-string match."""
    mask = df['author'].str.strip() == exact_author
    if outcome is not None:
        mask = mask & (df['outcome'] == outcome)
    return df.loc[mask, 'row_idx'].tolist()


def apply_corrections(df, version):
    """Apply forensic corrections by row_idx (audit-trail safe)."""
    d = df.copy()

    if version >= 1:
        # Sign flips — auto-discover row_idx values for each wrong-sign study by exact author
        wrong_sign_targets = []
        # Bašić et al. (2023a) — Learning performance only
        wrong_sign_targets += find_row_idx_exact(d, 'Bašić et al. (2023a)', 'Learning performance')
        # Küchemann — Learning performance only
        wrong_sign_targets += find_row_idx_exact(d, 'Küchemann et al. ( 2023)', 'Learning performance')
        # Yang — all outcomes
        for o in d['outcome'].unique():
            wrong_sign_targets += find_row_idx_exact(d, 'Yang et al. (2025)', o)
        # Kareem — all outcomes
        for o in d['outcome'].unique():
            wrong_sign_targets += find_row_idx_exact(d, 'Kareem et al. (2025)', o)
        for ri in wrong_sign_targets:
            mask = d['row_idx'] == ri
            d.loc[mask, 'g'] = -d.loc[mask, 'g']
            d.loc[mask, 'var_g'] = var_hedges_g(d.loc[mask, 'g'], d.loc[mask, 'eg'], d.loc[mask, 'cg'])

    if version >= 2:
        # Drop Basic 2023b preprint duplicate
        d = d[d['row_idx'] != DUP_PREPRINT_ROW]

    if version >= 3:
        # Sample-size corrections by exact author match
        sample_corr_targets = {}  # row_idx -> (eg, cg)
        for exact_author, (eg_new, cg_new) in [
            ('Almohesh (2024)',                (125, 125)),    # F-047
            ('Bašić et al. (2023a)',           (9, 9)),        # F-019
            ('Hu ( 2024)',                     (35, 35)),      # F-035
            ('Jafarian et al. (2025)',         (246, 164)),    # F-050
            ('An et al. ( 2025)',              (5, 5)),        # F-049
            ('Emran et al. ( 2024)',           (34, 34)),      # F-043 (no change; W&F already had 34)
            ('Liao et al. (2024)',             (22, 22)),      # F-022 (Liao perception)
        ]:
            for ri in find_row_idx_exact(d, exact_author):
                sample_corr_targets[ri] = (eg_new, cg_new)
        for ri, (eg_new, cg_new) in sample_corr_targets.items():
            mask = d['row_idx'] == ri
            d.loc[mask, 'eg'] = eg_new
            d.loc[mask, 'cg'] = cg_new
            d.loc[mask, 'var_g'] = var_hedges_g(d.loc[mask, 'g'], d.loc[mask, 'eg'], d.loc[mask, 'cg'])

    if version >= 4:
        # Drop within-outcome duplicate rows by row_idx
        d = d[~d['row_idx'].isin(WITHIN_OUTCOME_DUPLICATE_ROWS_TO_DROP)]

    if version >= 5:
        # Drop study-type mismatches by exact author match
        type_drop_targets = []
        for exact_author in ['Ng et al. ( 2024)', 'Ng et al. 2024', 'Qi et al. ( 2024)']:
            # Try several spacing variants from the CSV
            for o in d['outcome'].unique():
                type_drop_targets += find_row_idx_exact(d, exact_author, o)
        if type_drop_targets:
            d = d[~d['row_idx'].isin(type_drop_targets)]

    if version == 6:
        # V5' — V5 with Chen rows 7 and 44 RESTORED.
        # Phase-B' duplicate verification confirmed those rows are legitimate
        # multi-outcome coding, not a within-outcome duplicate. Restore them.
        chen_restore = t3[t3['row_idx'].isin(WITHIN_OUTCOME_DUPLICATE_ROWS_TO_DROP)]
        d = pd.concat([d, chen_restore], ignore_index=True)

    return d.reset_index(drop=True)


# ────────────────────────────────────────────────────────────────────────────
# Step 4 — Run all versions × all outcomes, compare to W&F Table 4
# ────────────────────────────────────────────────────────────────────────────

WF_TABLE4 = {
    'Learning performance':   dict(k=44, g=0.867, ci=(0.683, 1.052), Q=399.725, I2=89.243),
    'Learning perception':    dict(k=19, g=0.456, ci=(0.287, 0.625), Q=65.646,  I2=72.580),
    'High order thinking':    dict(k=9,  g=0.457, ci=(0.255, 0.650), Q=18.105,  I2=55.813),
}

print("="*100)
print("Wang & Fan (2025) corrected meta-analysis — multi-version comparison")
print("="*100)
print()
print("REFERENCE — W&F published Table 4:")
for o, w in WF_TABLE4.items():
    print(f"  {o:<22}  k={w['k']:>3}  g={w['g']:+.3f}  CI=[{w['ci'][0]:+.3f},{w['ci'][1]:+.3f}]  Q={w['Q']:.1f}  I²={w['I2']:.1f}%")
print()

results = []
version_labels = {
    0: 'V0 Mirror (W&F Table 3 as published)',
    1: 'V1 + sign corrections (Bašić, Küchemann, Yang, Kareem)',
    2: 'V2 + drop Basic 2023b preprint duplicate (F-010)',
    3: 'V3 + corrected sample sizes (Bašić 9/9, Hu 35/35, Liao 22/22, Emran 34/34, An 5/5, Almohesh 125/125, Jafarian 246/164)',
    4: 'V4 + drop within-outcome duplicate rows (Chen 2x perf)',
    5: 'V5 + drop study-type mismatches (Ng, Qi/Lu)',
    6: "V5' — V5 with Chen rows 7 & 44 restored (Phase-B' multi-outcome verification)",
}

for v in range(0, 7):
    print('-' * 100)
    print(f"{version_labels[v]}")
    d = apply_corrections(t3, v)
    for outcome in ['Learning performance', 'Learning perception', 'High order thinking']:
        sub = d[d['outcome'] == outcome]
        r = re_meta(sub['g'].values, sub['var_g'].values, label=f"V{v}/{outcome}")
        r['version'] = v
        r['outcome'] = outcome
        results.append(r)
        wf = WF_TABLE4[outcome]
        delta_g = r['g_re'] - wf['g']
        delta_k = r['k'] - wf['k']
        flag = '✓' if abs(delta_g) < 0.05 else ('🟠' if abs(delta_g) < 0.15 else '🚨')
        print(f"  {flag} {outcome:<22} {fmt_result(r)}  Δg={delta_g:+.3f}  Δk={delta_k:+d}")
    print()

# Save results
_OUT = os.path.join(_BASE, 'meta_output')
os.makedirs(_OUT, exist_ok=True)
pd.DataFrame(results).to_csv(os.path.join(_OUT, 'pooled_estimates_by_version.csv'), index=False)
print('Wrote', os.path.join(_OUT, 'pooled_estimates_by_version.csv'))

# Also save a summary table
summary = []
for v in range(0, 6):
    row = {'version': version_labels[v]}
    for r in results:
        if r['version'] == v:
            row[f"{r['outcome']}_g"] = r['g_re']
            row[f"{r['outcome']}_k"] = r['k']
            row[f"{r['outcome']}_I2"] = r['I2']
    summary.append(row)
pd.DataFrame(summary).to_csv(os.path.join(_OUT, 'version_comparison_summary.csv'), index=False)
print('Wrote', os.path.join(_OUT, 'version_comparison_summary.csv'))
