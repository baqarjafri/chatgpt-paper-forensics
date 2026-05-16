# Audit runtime — what "60 minutes" refers to

The carousel and LinkedIn caption state that "the audit takes 60 minutes."
This file documents what is included in that figure and what is not.

## The numerical re-analysis

The deterministic meta-analytic pipeline that regenerates every V0 → V5'
pooled estimate, confidence interval, prediction interval, and `Q` /
`I²` / `τ²` statistic is `code/meta.py`. Wrapped in `time`:

```
$ time python meta.py
...
real  0m2.522s
user  0m0.000s
sys   0m0.031s
```

The numerical step runs in **under three seconds** on commodity hardware
(Windows 11, Python 3.11, NumPy 1.26, SciPy 1.11, pandas 2.1).

Any reader who downloads this repository, installs the three Python
dependencies listed in `code/REPRODUCIBILITY.md`, and runs `python
meta.py` will see the same numbers in the same wall-clock.

## The forensic audit

The "60 minutes" headline figure on the carousel refers to the **full
forensic audit pipeline**, not just the numerical re-run. The full
pipeline consists of:

1. **Per-row sample-size verification** against the primary PDFs (the
   internal Skill's Stage A; 43 primary papers).
2. **Bibliography and arithmetic cross-checks** against the manuscript
   (Stage B).
3. **Duplicate detection** across both bibliography entries and MOESM5
   rows (Stage C).
4. **Retraction-status verification** via DOI lookups (Stage D).
5. **Sign-direction verification** against primary results sections
   (Stage E).
6. **Transparency / consistency checks** on the manuscript itself
   (Stage G).
7. **Re-pooling** with the documented corrections applied (this is the
   sub-three-second `meta.py` step).

The Block 1 re-run that produced the findings in `findings/` and
`audit/FORENSIC_FINDINGS.md` completed in approximately one working
session. The "60 minutes" claim is a ceiling for a focused operator
running the pipeline end-to-end against a 43-PDF corpus of pre-acquired
primary studies.

## Scope discipline

The 60-minute audit does *not* include:

- Acquiring the primary PDFs in the first place. This took longer for
  the original audit because some primaries are paywalled, in non-English
  languages, or accessible only via interlibrary loan. The acquisition
  record is in `audit/COVERAGE.md`.
- Writing the carousel, the README, or the per-finding case files in
  `findings/`. That is documentation, not audit.
- The peer-review-grade methods paper that this case study seeds. That
  is downstream.

The fair reading of "60-minute audit" is: given the 43 primary PDFs and
the supplementary coding sheet, the time required to produce the
findings ledger and the corrected pooled estimates in `audit/` is on the
order of one hour. The numerical re-pool from `code/meta.py` is a small
fraction of that.

## Independent re-run

If you re-run this audit on the same corpus and find materially
different numbers, please open an Issue. The full chain of provenance —
from primary-PDF quote to ledger row to pooled estimate — is in the
public files of this repository.
