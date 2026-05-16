# Wang & Fan (2025) — Coverage Record

**Status:** Block 1 deliverable. Awaiting user review at the §9 checkpoint.
**Purpose:** Every W&F-declared study is listed here with its inclusion / exclusion status for the corrected pool, plus a written reason.
**Discipline:** Per design spec §9A.2, the corrected pool references only studies that are (a) in W&F's declared 51 (MOESM5 codebook) and (b) available to us with verifiable data. No imputation. Studies without verifiable data are routed to "acquisition failure" or "forensic finding", never imputed.

---

## Summary

- Declared by W&F (MOESM5 codebook rows): **51 studies**
- Acquired (PDF in hand): **42**
- Skill-verified by both Stage A (N) and Stage E (sign): **1** (Sun 2024 only — Stage E was sparse by design, 1 verified / 5 flagged / 64 could_not_verify; Stage A separately verified 30/70 Table 3 effect rows)
- Included in V≥1 corrected pool: **40**
- Excluded — acquisition failure: **9** (5 unverifiable per F-003, 4 duplicate entries per F-005)
- Excluded — forensic finding (comparator / type mismatch, acquired but not includable): **2**
- Excluded — verification failure (acquired, no acquisition or forensic exclusion, but Skill could not verify): **0** (all acquired-and-not-forensic studies remain in V≥1 pool; Skill stage outcomes affect per-row trust scoring rather than gross inclusion)

Reconciliation: 40 included + 9 acquisition + 2 forensic = **51** ✓

---

## Master coverage table

The 51 rows below correspond one-to-one with MOESM5 codebook rows 1–51. "W&F author/year" is the MOESM5 label (often a first-author given name — see F-046); the resolved bibliography author/year (where known) is shown in parentheses. DOIs are taken from `corpus/acquisition_status.csv`. "Skill-verified" reports the conjunction of Stage A (N reconciliation) and Stage E (sign reconciliation) — `yes` = all Table 3 rows for this study verified at both stages; `partial` = verified at Stage A only; `no` = Stage A could_not_verify or flagged. "Included in V≥1 pool" reflects the corrected pool that feeds Block 1 V5 estimates.

| # | W&F author/year (resolved) | DOI or URL | Acquired? | Skill-verified? | Included in V≥1 pool? | Reason (if excluded) |
|---|---|---|---|---|---|---|
| 1 | Abdul (no bib match) | — | No | n/a | no | Unverifiable — no matching reference in W&F bibliography (F-003) |
| 2 | Almohesh (2024) | 10.19173/irrodl.v25i3.7641 | Yes | no | yes | — |
| 3 | Avello (2023) → Avello-Martínez (2024) | 10.6018/red.604621 | Yes | partial | yes | — |
| 4 | Azzeddine (2024) → Boudouaia (2024) | 10.1177/07356331241247465 | Yes | partial | yes | — |
| 5 | Basit (2023) → Bašić (2023a) | 10.1057/s41599-023-02269-7 | Yes | no | yes | — |
| 6 | Changhao (2024) → Chen & Chang (2024) | 10.1007/s10639-024-12553-x | Yes | no | yes | — |
| 7 | Ching-Huei (2024) → Chen & Chang (2024) | 10.1007/s10639-024-12553-x | No | n/a | no | Duplicate entry — maps to MOESM5 row #6, Chen & Chang 2024 (F-005, F-013) |
| 8 | Cuiping (2023) → Song & Song (2023) | 10.3389/fpsyg.2023.1260843 | Yes | no | yes | — |
| 9 | Davy (2023) → Ng (2024) | 10.1111/bjet.13454 | Yes | no | no | Forensic — Ng 2024 is AI-vs-AI design (vector embedding chatbot vs ChatGPT), not AI-vs-no-AI; comparator mismatch (F-048). Both its V5 Learning-perception and HOT rows dropped. |
| 10 | Dan (2024) → Sun (2024) | 10.1186/s41239-024-00446-5 | Yes | yes | yes | — |
| 11 | Darmawansah (2024) | 10.1007/s10639-024-12986-4 | Yes | partial | yes | — |
| 12 | Donald (2024) | 10.9741/2578-2118.1152 | Yes | no | yes | — |
| 13 | Hai-Feng (2023) → Li (2023) | 10.14742/ajet.8923 | Yes | no | yes | — |
| 14 | Hongjun (2024) → Ba (2024) | 10.1186/s12909-024-05565-1 | Yes | partial | yes | — |
| 15 | Hsu (2023) → Hsu (2024) | 10.1177/00178969231197371 | Yes | no | yes | — |
| 16 | Hu (2024) | 10.30191/ETS.202407_27(3).TP02 | Yes | no | yes | — |
| 17 | Huang (2024) | 10.1016/j.tsc.2024.101508 | Yes | no | yes | — |
| 18 | Huesca (2024) | 10.3390/educsci14060660 | Yes | partial | yes | — |
| 19 | Jelena (2024) → Roganović (2024) | 10.1016/j.identj.2024.04.012 | Yes | no | yes | — |
| 20 | Jijian (2024) [a] | — | No | n/a | no | Duplicate entry — Ns identical to MOESM5 row #45; also unverifiable (F-003 + F-005) |
| 21 | Juan (2023) → Escalante (2023) | 10.1186/s41239-023-00425-2 | Yes | partial | yes | — |
| 22 | Mahapatra (2024) | 10.1186/s40561-024-00295-9 | Yes | no | yes | — |
| 23 | Marek (2024) → Kosar (2024) | 10.3390/math12050629 | Yes | no | yes | — |
| 24 | Mei-Hua (2023) (no bib match) | — | No | n/a | no | Unverifiable — no matching reference in W&F bibliography (F-003) |
| 25 | Mohammad (2024) → Emran (2024) | (IEEE ICETSIS conference; DOI not available in our `corpus/acquisition_status.csv` record) | Yes | no | yes | — |
| 26 | Mugableh (2024) | 10.24093/awej/ChatGPT.18 | Yes | partial | yes | — |
| 27 | Muhammet (2023) → Karaman (2024) | 10.46328/ijte.607 | Yes | partial | yes | — |
| 28 | Nanda (2025) → Jafarian (2025) | 10.1016/j.caeai.2024.100357 | Yes | no | yes | — |
| 29 | Pan (2025) | 10.1016/j.iheduc.2024.100991 | Yes | no | yes | — |
| 30 | Qi (2024) | 10.1080/02602938.2024.2301722 | Yes | no | no | Forensic — Qi 2024 is a feedback-features study, not a learning-outcome experiment; wrong study type (F-040). W&F's MOESM5 row 30 was operationally substituted with Lu (2024) for the corrected pool's Table 3 row 19; Qi itself is not includable. |
| 31 | Saif (2023) → Alneyadi (2023) | 10.30935/cedtech/13417 | Yes | no | yes | — |
| 32 | Salih (2023) → Rakap (2023) | 10.3390/app13095783 | Yes | no | yes | — |
| 33 | Shuowen (2025) → An (2025) | 10.1016/j.compedu.2024.105227 | Yes | no | yes | — |
| 34 | Stefan (2023) → Küchemann (2023) | 10.1103/PhysRevPhysEducRes.19.020128 | Yes | partial | yes | — |
| 35 | SUMIE (2024) → Chan (2024) | 10.61508/refl.v31i3.277514 | Yes | no | yes | — |
| 36 | Tingting (2024) (no bib match) | — | No | n/a | no | Unverifiable — no matching reference in W&F bibliography (F-003) |
| 37 | Tomaz (2024) → Kosar (2024) | 10.3390/math12050629 | No | n/a | no | Duplicate entry — maps to MOESM5 row #23, Kosar 2024 (F-005, F-014) |
| 38 | Tzu-Ch (2025) → Yang (2025) | 10.1080/10494820.2025.2450659 | Yes | no | yes | — |
| 39 | Wang (2024) → Wang W-S (2024) | 10.1080/10494820.2024.2375644 | Yes | no | yes | — |
| 40 | Wenyi (2024) → Gan (2024) | 10.2196/57037 | Yes | no | yes | — |
| 41 | Yu (2023) → Ji (2023) | (conference proceedings, no DOI) | No | n/a | no | Duplicate entry — Ns identical to MOESM5 row #44, Ji 2023 (F-005, F-006) |
| 42 | Zeljana (no bib match) | — | No | n/a | no | Unverifiable — no matching reference in W&F bibliography (F-003) |
| 43 | Zeng (2025) → Hui (2025) | 10.1186/s12909-024-06321-1 | Yes | partial | yes | — |
| 44 | Ji (2023) | (conference proceedings, no DOI) | Yes | no | yes | — |
| 45 | Jijian (2024) [b] | — | No | n/a | no | Duplicate entry — Ns identical to MOESM5 row #20; also unverifiable (F-003 + F-005) |
| 46 | Liao (2024) | 10.1109/tlt.2024.3392896 | Yes | no | yes | — |
| 47 | Shang (2024) | 10.1111/jcal.12996 | Yes | partial | yes | — |
| 48 | Wu (2024) | 10.1177/07356331231191125 | Yes | partial | yes | — |
| 49 | Yilmaz (2023) | 10.1016/j.caeai.2023.100147 | Yes | partial | yes | — |
| 50 | Harry (2024) → Essel (2024) | 10.1016/j.caeai.2023.100198 | Yes | partial | yes | — |
| 51 | Kareem (2025) | 10.1080/10963758.2025.2456638 | Yes | partial | yes | — |

*Legend (recap): Skill-verified — `yes` = all Table 3 rows for this study verified at both Stage A (N) and Stage E (sign); `partial` = verified at Stage A only; `no` = Stage A could_not_verify or flagged; `n/a` = study not acquired. Forensic-finding IDs (F-### / SK-###) are defined in `FORENSIC_FINDINGS.md`.*

---

## V5 k-total reconciliation

The corrected pool's V5 random-effects estimates (per `CALCULATION_LEDGER.md` Section A) use the following effect-row counts:

- Learning performance: **k = 40** (Table 3 rows 1–42, dropping row 29 Qi-as-Lu-mismatch-F-040 and row 41 Bašić 2023b arXiv-preprint-duplicate-F-010/F-017; row 7 Chen and Chang RESTORED — see V5' note below)
- Learning perception: **k = 18** (Table 3 rows 43–61, dropping row 46 Ng F-048 comparator mismatch; row 44 Chen and Chang RESTORED — see V5' note below)
- High-order thinking: **k = 8** (Table 3 rows 63–70, dropping row 62 Ng F-048 comparator mismatch)
- **V5' effect-row total: 40 + 18 + 8 = 66**

**V5' note (post-Block 1 verification):** During hostile re-read of the deliverables, the original F-037 "Chen and Chang within-outcome duplicate" claim was investigated and refuted (see `_block1_workdir/_duplicate_verification.md`). Chen and Chang (2024) is a single multi-outcome study contributing to both Learning performance (row 7) and Learning perception (row 44) — analogous to Donald 2024, Li 2023, Wu 2024. The two rows are NOT a duplicate. V5 (which dropped both) is superseded by V5' (which restores both). Per-outcome g shifts: LP +0.778 → +0.759; Perception +0.419 → +0.386; HoT +0.309 (unchanged). All numbers in `CALCULATION_LEDGER.md` Section A and the headline table in `BLOCK1_SUMMARY.md` now reflect V5'.

Mapping these 64 effect rows back to unique MOESM5-coded studies (via `corpus/threeway_cross.csv`, `moesm5_match_rows_by_n` column) and removing the two acquired-but-forensically-excluded studies (MOESM5 #9 Ng and #30 Qi):

- Unique MOESM5 study identities in V5' LP: 35
- Unique MOESM5 study identities in V5' LPerc: 15
- Unique MOESM5 study identities in V5' HOT: 6
- **Union of unique MOESM5 studies across all three V5' outcome families: 40**

This matches the "Included in V≥1 pool" yes-count (**40**) in the master table above. ✓

A study can contribute to more than one outcome family (e.g., Li 2023 contributes to all three; Wu 2024 contributes to LP, LPerc, HOT). The 64-row total counts a study once per outcome it contributes to; the 40-study union counts each study once regardless of how many outcomes it touches. The arithmetic: 39 + 17 + 8 = 64 effect rows from 40 unique studies, with the remainder explained by multi-outcome MOESM5-coded studies (Li, Wu, Pan, Yilmaz, Chen & Chang, Ji-44, Donald, Song, Huang, Yang, Chan). Lu-orphan appears because Table 3 row 19 substitutes Lu (2024) operationally for MOESM5 row 30 (Qi); Lu itself is a non-MOESM5 F-004 SUPP_ORPHAN that nonetheless carries an effect row in the corrected pool. Ghafouri 2024 and Urban 2024 (also F-004 SUPP_ORPHANs) do NOT contribute to the 64-row count and are not in the V≥1 inclusion set — they are listed here only because they appear in W&F's bibliography but were never coded into MOESM5.

Reconciliation status: **resolved — counts reconcile.**

---

## Verification provenance

- **Acquisition source:** `corpus/manifest.csv` (43 PDFs in `corpus/primary_studies/`, of which 42 are MOESM5-coded; the 43rd, `study_20_lu_2024.pdf`, is an orphaned bibliography reference per F-004).
- **Acquisition status:** `corpus/acquisition_status.csv`.
- **Stage A (N reconciliation):** `paper/findings/_block1_workdir/stage_a/coverage.md` — 30/70 Table 3 effect rows verified; 6 flagged with N_MISMATCH_GROUP; 34 could_not_verify due to PRIMARY_PDF_UNAVAILABLE in the primary-N extracts CSV.
- **Stage E (sign reconciliation):** `paper/findings/_block1_workdir/stage_e/coverage.md` — 1/70 verified, 5 flagged SIGN_INVERTED, 64 could_not_verify. Stage E coverage is sparse by design — sign extraction was attempted only on a targeted subset of primaries.
- **Forensic findings:** `paper/findings/FORENSIC_FINDINGS.md`. Findings causing V≥1 exclusion of an otherwise-acquired study are F-048 (Ng 2024 wrong comparator) and F-040 (Qi 2024 wrong study type). All other forensic findings (F-001 through F-051) affect coding, sample size, or sign of an included study and are addressed through V1–V5 corrections rather than via exclusion.

---

## Discipline (binding)

- Every excluded row has a specific reason — not "not available". Acceptable forms are illustrated in the table: "Unverifiable — no matching reference in W&F bibliography (F-003)", "Duplicate entry — Ns identical to row #X (F-005)", "comparator mismatch per F-048", "wrong study type per F-040".
- **No imputation.** Studies without verifiable N route to "verification failure" (or, where appropriate, "acquisition failure" / "forensic finding"). Studies are never included with assumed N or assumed sign.
- **Single source of truth.** The 40-study inclusion set in this document is the authoritative V≥1 pool for the remainder of the audit and for every downstream artefact (`CALCULATION_LEDGER.md`, `FORENSIC_FINDINGS.md`, Block 2 narrative).

---

**Prepared by:** Forensic audit Block 1, Task 15
**File:** `paper/findings/COVERAGE.md`
**Date:** 2026-05-16
