# -*- coding: utf-8 -*-
"""Visualisations for the corrected meta-analysis.

Outputs:
  fig1_version_comparison.png  — pooled g across versions × outcomes
  fig2_forest_v0_v5.png        — side-by-side forest plots V0 vs V5 (HoT)
  fig3_heterogeneity.png       — I² stability across corrections
"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.family'] = 'DejaVu Sans'

_BASE = os.path.dirname(os.path.abspath(__file__))
_OUT = os.path.join(_BASE, 'meta_output')
os.makedirs(_OUT, exist_ok=True)
df = pd.read_csv(os.path.join(_OUT, 'pooled_estimates_by_version.csv'))

WF = {
    'Learning performance': (0.867, 0.683, 1.052),
    'Learning perception':  (0.456, 0.287, 0.625),
    'High order thinking':  (0.457, 0.255, 0.650),
}
outcome_color = {
    'Learning performance': '#2C7BB6',
    'Learning perception':  '#7FBC41',
    'High order thinking':  '#D7191C',
}

# ── Figure 1 — pooled g across versions × outcomes ────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=False)
for ax, outcome in zip(axes, ['Learning performance', 'Learning perception', 'High order thinking']):
    sub = df[df['outcome'] == outcome].sort_values('version')
    versions = sub['version'].values
    gs = sub['g_re'].values
    cilo = sub['ci_lo'].values
    cihi = sub['ci_hi'].values
    color = outcome_color[outcome]

    # Plot each version as a horizontal CI
    y_pos = np.arange(len(versions))
    ax.errorbar(gs, y_pos, xerr=[gs - cilo, cihi - gs],
                fmt='o', color=color, ecolor=color, capsize=4, markersize=8, lw=2)
    # W&F reference line
    wf_g = WF[outcome][0]
    ax.axvline(wf_g, color='black', linestyle='--', lw=1, alpha=0.5, label=f"W&F g={wf_g:.3f}")
    ax.axvline(0, color='grey', linestyle=':', lw=0.7, alpha=0.5)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([f'V{int(v)}' for v in versions])
    ax.invert_yaxis()
    ax.set_xlabel("Pooled Hedges' g (95% CI)")
    ax.set_title(outcome, fontsize=12, fontweight='bold', color=color)
    ax.legend(loc='lower right', fontsize=8)
    ax.grid(True, axis='x', alpha=0.3)

plt.suptitle('Pooled effect across correction-version sequence\n'
             '(V0=mirror; V1=sign flips; V2=+drop preprint dup; V3=+sample corrections; V4=+drop dup rows; V5=+drop study-type mismatch)',
             y=1.02, fontsize=10)
plt.tight_layout()
plt.savefig(os.path.join(_OUT, 'fig1_version_comparison.png'), dpi=180, bbox_inches='tight')
plt.close()
print('wrote', os.path.join(_OUT, 'fig1_version_comparison.png'))


# ── Figure 2 — I² stability across corrections ────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
for outcome in ['Learning performance', 'Learning perception', 'High order thinking']:
    sub = df[df['outcome'] == outcome].sort_values('version')
    ax.plot(sub['version'], sub['I2'], 'o-', color=outcome_color[outcome],
            label=outcome, markersize=10, lw=2)
ax.axhline(75, color='black', linestyle='--', lw=1, alpha=0.5)
ax.text(5, 76, 'Cochrane "considerable heterogeneity" threshold (75%)', ha='right', fontsize=9)
ax.set_xlabel('Correction version')
ax.set_xticks(range(0, 6))
ax.set_xticklabels(['V0\nMirror', 'V1\nSign', 'V2\nDup', 'V3\nN-fix', 'V4\nWithin-out', 'V5\nType-mismatch'])
ax.set_ylabel('I² (%)')
ax.set_ylim(0, 100)
ax.set_title('Heterogeneity (I²) across correction versions — structural, not driven by individual studies', fontsize=11)
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(_OUT, 'fig2_heterogeneity.png'), dpi=180, bbox_inches='tight')
plt.close()
print('wrote', os.path.join(_OUT, 'fig2_heterogeneity.png'))


# ── Figure 3 — headline comparison W&F vs V5 corrected ────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
outcomes = list(WF.keys())
wf_g = [WF[o][0] for o in outcomes]
wf_lo = [WF[o][1] for o in outcomes]
wf_hi = [WF[o][2] for o in outcomes]
v5 = df[df['version'] == 5].sort_values('outcome')
# match order
v5_o = []
for o in outcomes:
    r = v5[v5['outcome']==o].iloc[0]
    v5_o.append((r['g_re'], r['ci_lo'], r['ci_hi']))

x = np.arange(len(outcomes))
w = 0.35
ax.errorbar(x - w/2, wf_g, yerr=[np.array(wf_g)-np.array(wf_lo), np.array(wf_hi)-np.array(wf_g)],
            fmt='s', color='#888', markersize=12, capsize=6, lw=2, label='Wang & Fan (2025) published')
ax.errorbar(x + w/2, [v[0] for v in v5_o],
            yerr=[[v[0]-v[1] for v in v5_o], [v[2]-v[0] for v in v5_o]],
            fmt='o', color='#D7191C', markersize=12, capsize=6, lw=2, label='V5 corrected')
ax.axhline(0, color='grey', linestyle=':')
ax.set_xticks(x)
ax.set_xticklabels(outcomes)
ax.set_ylabel("Pooled Hedges' g")
ax.set_title('Wang & Fan (2025) vs corrected pooled estimates — V5 corrections applied', fontsize=11)
ax.legend()
ax.grid(True, alpha=0.3, axis='y')
# Annotate the HoT finding
ax.annotate('HoT CI crosses zero\nafter corrections',
            xy=(2 + w/2, v5_o[2][1]), xytext=(2.3, -0.3),
            fontsize=10, color='#D7191C',
            arrowprops=dict(arrowstyle='->', color='#D7191C'))
plt.tight_layout()
plt.savefig(os.path.join(_OUT, 'fig3_headline_comparison.png'), dpi=180, bbox_inches='tight')
plt.close()
print('wrote', os.path.join(_OUT, 'fig3_headline_comparison.png'))

# ── Figure 4 — discrepancy heatmap by study × outcome ─────────────────────
# Color-code each Table 3 effect by how W&F's coding differs from the primary paper
t3 = pd.read_csv(os.path.join(_BASE, 'table3_extracted.csv'))
# For each row, classify: MATCH, MILD_DISC, SIGN, INFLATION, MISC, TYPE_MISMATCH
classification = {
    'Bašic Ž et al. (2023a)':    'SIGN+INFL',
    'Basic et al. (2023b)':       'DUP_PREPRINT',
    'Hu ( 2024)':                 'INFLATION',
    'Kareem et al. (2025)':       'SIGN',
    'Yang et al. (2025)':         'SIGN',
    'Küchemann et al. ( 2023)':   'SIGN',
    'Liao et al. (2024)':         'INFL+MISC',
    'Emran et al. ( 2024)':       'UNDERCOUNT',
    'An et al. ( 2025)':          'INFL_GROUPING',
    'Almohesh (2024)':            'UNDERCOUNT',
    'Jafarian et al. (2025)':     'UNDERCOUNT',
    'Ng et al':                   'TYPE_MISMATCH',
    'Qi et al':                   'TYPE_MISMATCH',
    'Chen and Chang (2024)':      'WITHIN_OUTCOME_DUP',
    'Escalante et al. (2023)':    'SELECTIVE',
    'Shang et al. (2024)':        'SELECTIVE',
    'Mahapatra (2024)':           'MILD_DISC',
    'Avello-Martínez':            'METHOD_DEV',
}
cat_color = {
    'MATCH':              '#2ECC71',
    'MILD_DISC':          '#F1C40F',
    'METHOD_DEV':         '#F39C12',
    'SELECTIVE':          '#FFA500',
    'WITHIN_OUTCOME_DUP': '#FF7F50',
    'DUP_PREPRINT':       '#E74C3C',
    'UNDERCOUNT':         '#C0392B',
    'INFLATION':          '#C0392B',
    'INFL+MISC':          '#922B21',
    'INFL_GROUPING':      '#922B21',
    'SIGN':               '#7D3C98',
    'SIGN+INFL':          '#512E5F',
    'TYPE_MISMATCH':      '#1A5276',
}
def classify(author):
    for k, v in classification.items():
        if k.lower() in str(author).lower():
            return v
    return 'MATCH'

t3['category'] = t3['author'].apply(classify)
fig, ax = plt.subplots(figsize=(11, 9))
outcomes = ['Learning performance', 'Learning perception', 'High order thinking']
for o_idx, outcome in enumerate(outcomes):
    sub = t3[t3['outcome']==outcome].reset_index(drop=True)
    for i, row in sub.iterrows():
        color = cat_color.get(row['category'], '#BDC3C7')
        ax.barh(i + (40 if o_idx==1 else (60 if o_idx==2 else 0)),
                row['g'] if pd.notna(row['g']) else 0,
                color=color, edgecolor='black', linewidth=0.3)
ax.axvline(0, color='black', lw=0.5)
ax.set_xlabel("Hedges' g (per W&F Table 3)")
ax.set_ylabel('Study index')
ax.set_title('Per-study effects color-coded by forensic verdict\n'
             '(green=match; yellow/orange=mild/selective; red=sample inflation/under-count; purple=sign reversal; navy=type-mismatch)', fontsize=10)

import matplotlib.patches as mpatches
legend_handles = [mpatches.Patch(color=c, label=k) for k, c in cat_color.items()]
ax.legend(handles=legend_handles, loc='upper right', fontsize=7, ncol=2)
plt.tight_layout()
plt.savefig(os.path.join(_OUT, 'fig4_discrepancy_heatmap.png'), dpi=180, bbox_inches='tight')
plt.close()
print('wrote', os.path.join(_OUT, 'fig4_discrepancy_heatmap.png'))
