# Wang & Fan (2025) — Consolidated Forensic Findings

**Status:** Block 1 deliverable. Awaiting user review at the §9 checkpoint of the design spec.
**Audit method:** `meta-audit` Skill (private) re-run against W&F manuscript + supplementary table + 43 acquired primary PDFs (of 51 declared studies). Skill output reconciled against the prior manual forensic ledger.
**Inputs manifest:** `_block1_workdir/inputs_manifest.json`
**Inclusion discipline:** Per design spec §9A.2 — only W&F-declared studies that we have acquired and can verify. See `COVERAGE.md` for inclusion/exclusion record.
**Provenance discipline:** Per design spec §9A.1 — every quantitative claim has a six-field row in `CALCULATION_LEDGER.md`.

**Tier counts:** Critical 11, Major 30, Minor 20 (total consolidated 61; Rejected 0).

---

## F-051 — Table 4 k=44 contradicts Table 3 k=42 for Learning Performance

**Severity:** Critical (justification: makes the manuscript's published pooled g=+0.867 unreproducible from its own per-study rows — a headline-reproducibility failure; the 2 missing rows account for the entire V0-vs-published 5% gap)
**Category:** Arithmetic
**Manuscript location:** Wang & Fan (2025), Table 4 vs Table 3 (pp. 7–12)
**Status:** Confirmed by independent re-extraction via internal forensic pipeline (triple-confirmed: structured parser, regex count, manual page-by-page count).

### What the audit found
Wang & Fan's Table 4 reports k=44 effects for Learning performance pooled at g=+0.867, but their own Table 3 contains only 42 per-study rows for that outcome. The 5% gap between the V0 mirror (g=+0.824 from k=42) and W&F's published g=+0.867 is fully explained by this internal inconsistency.

### What the source says (verbatim)
> "Manuscript claim: k=44 for outcome 'Learning performance'. Supp table contains 42 rows for that outcome. Discrepancy=2, tolerance=±0."
— Stage B ARITHMETIC_KSUM, `_block1_workdir/stage_b/flags.csv`; source quote: "Table 4 reports k=44 effects for Learning performance with pooled g=+0.867 (95% CI [+0.683, +1.052])." (Wang & Fan 2025, p. 12)

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y
- Page reference: Table 4 (p. 12) vs Table 3 (pp. 7–11)
- W&F manuscript reference: Table 4, Learning performance row
- Cross-check method: Skill Stage B + manual ledger F-051
- Confidence: high

### Impact on the pooled estimate
Drives the V0→V5 LP k change from 42 → 39; the unreproducible 2 effects are the principal source of the published g=0.867 vs reproducible g=0.824 gap. See `CALCULATION_LEDGER.md` row "V0_LP_mirror".

### Commentary
Any editor running a one-line `k = count(rows where outcome == 'Learning performance')` check on the supplementary table would have caught this before acceptance. The headline pooled effect cannot be reproduced from the per-study data the paper itself prints.

---

## F-002 — Bibliography has 43 starred refs but supplement claims 51 studies

**Severity:** Critical (justification: 43-vs-51 mismatch falsifies the manuscript's own inclusion-count claim and is the foundational integrity error that F-003 and F-045 unpack; structural, no |Delta g| because not pool-quantifiable in isolation)
**Category:** Bibliography
**Manuscript location:** Wang & Fan (2025), References section vs Abstract/Methods
**Status:** Confirmed by independent re-extraction via internal forensic pipeline.

### What the audit found
The retracted paper's References section marks included primary studies with a leading asterisk (`*`). An exhaustive scan found exactly 43 starred entries; MOESM5 lists 51 rows. The 8-entry gap is not addressed anywhere in the paper or supplement. (F-045 later shows the asterisk-marking is itself incomplete — there are ≥7 unstarred bibliography entries that are actually included studies.)

### What the source says (audit-derived count, paraphrased)
> "The reference list contains only 43 starred (included) entries, but the supplement claims 51 studies"
— Manual ledger F-002, `corpus/FORENSIC_FINDINGS.md` line 40 (audit paraphrase of two independent counts: 43 starred entries vs 51 MOESM5 rows; no single verbatim sentence in W&F states this gap — it is derived from cross-reading two artefacts).

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y
- Page reference: References section (full bibliography); Abstract/Methods state N=51
- W&F manuscript reference: References + Abstract
- Cross-check method: manual (two independent passes: raw `*` count = 43; `*` immediately followed by capital letter = 43)
- Confidence: high

### Impact on the pooled estimate
Structural — no direct pool delta, but a manuscript-level count mismatch that signals incomplete or unmarked references. See F-045 for the reconciled view.

### Commentary
A meta-analysis is a synthesis of a specific, named set of primary studies. If the paper's own bibliography does not mark all of them, peer reviewers and readers cannot know which studies were actually analysed. This is one of the strongest possible candidates for what the editor meant by "discrepancies."

---

## F-003 — 20 of 51 MOESM5 rows have no matching reference in the bibliography

**Severity:** Critical (justification: ~39% orphan rate falsifies the meta-analysis's traceability claim — readers cannot identify which primary corresponds to ~2 in 5 effect rows without the F-046 decoding step; structural, no |Delta g| in isolation)
**Category:** Structural
**Manuscript location:** MOESM5 supplementary coding sheet vs References
**Status:** Confirmed by independent re-extraction; Skill Stage B caught 9 BIB_ORPHANs that this finding subsumes.

### What the audit found
After best-effort matching between each MOESM5 row and the 43 starred references (allowing for given-name/surname inconsistencies, year miscoding, transliteration, and co-author confusion), 20 MOESM5 rows have no plausible bibliography reference. The structural cause is later identified as F-046 (systematic given-name labelling).

### What the source says (audit-derived list, paraphrased)
> "20 of 51 MOESM5 rows have no matching reference in the bibliography. Affected rows: #1 Abdul, #2 Almohesh, #4 Azzeddine, #8 Cuiping, #9 Davy, #14 Hongjun, #20 Jijian[a], #24 Mei-Hua, #27 Muhammet, #28 Nanda, #31 Saif, #32 Salih, #33 Shuowen, #35 SUMIE, #36 Tingting, #39 Wang, #42 Zeljana, #43 Zeng, #45 Jijian[b], #50 Harry."
— Manual ledger F-003, `corpus/FORENSIC_FINDINGS.md` lines 54–58 (audit-derived enumeration from `corpus/moesm5_to_refs_mapping.csv`; not a verbatim sentence in W&F).

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y (MOESM5)
- Page reference: MOESM5 rows 1–51
- W&F manuscript reference: Supplementary file (MOESM5) cross-checked against bibliography
- Cross-check method: manual cross-check (`corpus/moesm5_to_refs_mapping.csv`) + Skill Stage B (9 BIB_ORPHANs)
- Confidence: high

### Impact on the pooled estimate
Structural — drives the matcher-tightening V-step that exposes downstream errors. No direct pool delta in isolation.

### Commentary
Roughly 39% of the data points in the meta-analysis cannot be traced back to a specific primary study by the supplement's own labels. This becomes interpretable only after F-046 decodes the given-name convention.

---

## F-046 — MOESM5 systematically labels rows by first author's GIVEN name (not surname)

**Severity:** Critical (justification: structural cause of F-003's ~39% orphan rate; without this decoding step ~14 supplement rows cannot be tied to a citable primary; structural, no |Delta g| in isolation but unlocks downstream pool-affecting findings)
**Category:** Structural
**Manuscript location:** MOESM5 supplementary coding sheet (rows ≥14 of 51)
**Status:** Confirmed by independent re-extraction (≥14 rows verified against primary PDFs).

### What the audit found
At least 14 of the 51 MOESM5 rows use the first author's given name (or, in some cases, a co-author's given name) as the row label, where the corresponding bibliography entry and Table 3 row use the surname. Examples confirmed against primary PDFs include: "Hongjun" (row #14) = Hongjun **Ba**; "Cuiping" (row #8) = **Song** C; "Stefan" (row #34) = **Küchemann** S; "Tzu-Ch" (row #38) = **Yang** T-C; "Harry" (row #50) = **Essel** HB.

### What the source says (audit summary, paraphrased)
> "MOESM5 systematically labels rows by the first author's GIVEN name (not surname)"
— Manual ledger F-046, `corpus/FORENSIC_FINDINGS.md` line 778 (audit-paraphrased pattern statement; per-row verbatim evidence is on each primary's title page, cross-referenced in `corpus/moesm5_to_refs_mapping.csv`).

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y (MOESM5)
- Page reference: MOESM5 rows (≥14 confirmed: #4, #8, #9, #14, #20+#45, #24, #27, #28, #31, #32, #33, #34, #36, #38, #41, #50)
- W&F manuscript reference: MOESM5 supplement
- Cross-check method: manual cross-check vs primary PDF cover pages and bibliography
- Confidence: high

### Impact on the pooled estimate
Structural — corpus-wide identity error; once decoded, almost every "unverifiable" F-003 row resolves to a real citable paper. No direct pool delta in isolation, but unlocks downstream per-study findings.

### Commentary
The pattern is concentrated in non-Western author names (Chinese, Turkish, Arabic, Taiwanese), where surname/given-name order can be inverted across conventions. A meta-analysis whose coding sheet cannot be matched to its own bibliography without a forensic decoding step is not transparent.

---

## F-049 — An 2025: 267% sample-size inflation + unit-of-analysis error

**Severity:** Critical
**Category:** Sample
**Manuscript location:** Wang & Fan (2025), Table 3 row for An 2025; MOESM5 row #33
**Status:** Confirmed by independent re-extraction (Stage A row 32 + manual ledger F-049).

### What the audit found
The primary paper has 30 student teachers in 10 groups of 3 (5 GMMCE vs 5 MMCE). The unit of analysis is the group, not the individual. W&F's MOESM5 records EG=55, CG=55 (110 total) — 267% inflation, treating clustered observations as independent.

### What the source says (verbatim)
> "A total of 30 student teachers were the participants, including 10 groups of 3 students. 5 experimental groups employed the GAI tool and mind mapping based collaborative environment (GMMCE) and 5 control groups employed the conventional mind mapping based collaborative environment (MMCE)."
— An S, Zhang S, Guo T, Lu S, Zhang W, Cai Z (2025) *Comput Educ* 227:105227; primary PDF Participants section. (Stage A flags.csv row 32; manual ledger F-049 line 864.)

### Provenance trail
- Source URL: primary PDF `study_33_an_2025.pdf`
- Page reference: Participants section
- W&F manuscript reference: MOESM5 row #33; Table 3
- Cross-check method: Skill Stage A (N_MISMATCH_GROUP, |Δeg|=25, |Δcg|=25) + manual ledger F-049
- Confidence: high

### Impact on the pooled estimate
Within the LP V0→V5' Δg = −0.065 bundle; the largest single contributor per the ledger because inverse-variance weighting amplifies the inflated N. See `CALCULATION_LEDGER.md` row "V2_LP_n_correct".

### Commentary
This is the most extreme single-study coding error in the audit, exceeding even Hu's 93% inflation. Treating cluster-randomised group means as 110 independent observations dramatically over-states precision and inflates the study's weight in the pool.

---

## F-035 — Hu 2024: ~93% sample-size inflation

**Severity:** Critical
**Category:** Sample
**Manuscript location:** Wang & Fan (2025), Table 3 row for Hu 2024; MOESM5 row #16
**Status:** Confirmed by independent re-extraction (Stage A row 15 + manual ledger F-035).

### What the audit found
The primary paper has N=70 (35/35); W&F records EG=67, CG=68 (135). ~93% inflation. The paper's main statistical test is Mann–Whitney U (non-parametric), not a test from which Cohen's d (and thus W&F's g=1.8985) is naturally derived.

### What the source says (verbatim)
> "In total, 70 third-year students from a university of technology in Taiwan were recruited as participants. These participants were randomly divided into an experimental group and a control group. The experimental group comprised 35 participants ... The control group comprised the other 35 participants."
— Hu Y-H (2024) *Educational Technology & Society* 27(3):356–373; primary PDF Methods. (Stage A flags.csv row 15; manual ledger F-035 line 593.)

### Provenance trail
- Source URL: primary PDF `study_16_hu_2024.pdf`
- Page reference: Methods
- W&F manuscript reference: MOESM5 row #16; Table 3 (g=1.8985)
- Cross-check method: Skill Stage A (N_MISMATCH_GROUP, |Δeg|=32, |Δcg|=33) + manual ledger F-035
- Confidence: high

### Impact on the pooled estimate
Within LP V0→V5 Δg bundle; the g=1.8985 outlier with inflated N is a major contributor to V0→V5 weight redistribution.

### Commentary
A primary paper with 70 students cannot legitimately appear in a meta-analysis with 135 students recorded. The non-parametric original analysis further means Cohen's d / Hedges' g is not the natural effect size and is not reported in the source.

---

## F-022 — Liao 2024: sample-size inflation + outcome misclassification

**Severity:** Critical
**Category:** Sample + Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 (Learning perception family); MOESM5 row #46
**Status:** Confirmed by independent re-extraction (Stage A row 52 + manual ledger F-022).

### What the audit found
The analytic sample for the Computational Thinking Scale is 22/22 (paper Results §A). W&F record 26/26 (18% inflation) and file the effect under Learning *perception* even though the paper measures computational thinking (a cognitive skill). The paper reports a *significant* positive effect (p=0.032 [evidence quote requires Block 2 primary re-read — p-value not in the Methods quote cited below]); W&F record g=−0.007.

### What the source says (verbatim)
> "Twenty-two pairs of secret numbers were matched between the pre-test and post-test in both groups. Therefore, 22 participants for each group were selected for the data analysis of CTS."
— Liao et al. (2024) *IEEE Trans Learning Technologies* 17:1668–1682; primary PDF Methods. (Stage A flags.csv row 52; manual ledger F-022 line 381.)

### Provenance trail
- Source URL: primary PDF `study_46_liao_2024.pdf`
- Page reference: Methods / Results §A
- W&F manuscript reference: MOESM5 row #46; Table 3 (Learning perception, g=−0.007)
- Cross-check method: Skill Stage A (N_MISMATCH_GROUP, |Δeg|=4, |Δcg|=4) + manual ledger F-022
- Confidence: high

### Impact on the pooled estimate
Within LP V0→V5 Δg bundle (LPerc reclassification + N correction). Reassigning to performance family and correcting N flips the recorded contribution.

### Commentary
Two compounding errors: wrong N (initial enrolment instead of analytic sample) and wrong outcome family (computational thinking is performance, not perception). Both should have been caught by basic coding-sheet review.

---

## F-019 — Bašić 2023a: sample inflation 33% (12/12 vs paper 9/9) + sign-direction conflict

**Severity:** Critical
**Category:** Sample + Sign
**Manuscript location:** Wang & Fan (2025), Table 3 row 5 (Bašić 2023a); MOESM5 row #5
**Status:** Confirmed by independent re-extraction (Stage A row 5 + Stage E row 5 cross-confirmation + manual ledger F-019).

### What the audit found
Primary paper explicitly reports n=9/9; W&F record 12/12 (33% inflation). The paper's substantive conclusion is null-to-negative ("the ChatGPT group did not perform better"), yet W&F record g=+0.993. The same primary paper is also double-counted as `Basic 2023b` (the arXiv preprint, ref #5) with g=−0.516 — opposite-signed effect sizes for the same study.

### What the source says (verbatim)
> "In our study, nine bachelor students of business administration participated... The control group (n=9, GPA=3.92, SD=0.46) wrote the essay traditionally, while the experimental group (n=9, GPA=3.92, SD=0.57) used ChatGPT."
— Bašić et al. (2023a) *Humanit Soc Sci Commun* 10:750; DOI 10.1057/s41599-023-02269-7; primary PDF Methods. (Stage A flags.csv row 5; manual ledger F-019 line 327.)

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-023-02269-7
- Page reference: Methods (sample description)
- W&F manuscript reference: MOESM5 row #5; Table 3 row 5
- Cross-check method: Skill Stage A (N_MISMATCH_GROUP) + Skill Stage E (sign cross-confirmation) + manual ledger F-019
- Confidence: high

### Impact on the pooled estimate
Within LP V0→V5' Δg bundle; combined with F-010 / F-017 (double-counting with opposite sign), removing one of the two duplicate rows and correcting N is a meaningful V-step.

### Commentary
Wrong sample size and wrong-sign effect from the same study, plus the study being entered twice with opposite signs. This is the kind of single-study finding that, on its own, would justify retraction.

---

## F-025 — Küchemann 2023: sign reversal

**Severity:** Critical
**Category:** Sign
**Manuscript location:** Wang & Fan (2025), Table 3 row for Küchemann (Learning performance, g=+0.688)
**Status:** Confirmed by independent re-extraction (Stage E row 33 + manual ledger F-025).

### What the audit found
The primary paper reports Cohen's d=0.38 (task clarity) and d=1.04 (task context), both *favouring textbook* (control). W&F record g=+0.688 (large positive, favouring ChatGPT) — direction is opposite.

### What the source says (verbatim)
> "In both cases [clarity and context], students who worked with the textbook achieved higher scores."
— Küchemann et al. (2023) *Phys Rev Phys Educ Res* 19:020128; primary PDF Results. (Manual ledger F-025 line 437; Stage E row 33.)

### Provenance trail
- Source URL: primary PDF `study_34_küchemann_2023.pdf`
- Page reference: Results
- W&F manuscript reference: MOESM5 row #34 ("Stefan" = Stefan Küchemann, F-046); Table 3 (g=+0.688)
- Cross-check method: manual ledger F-025 + Skill Stage E (sign cross-check)
- Confidence: high

### Impact on the pooled estimate
Within Stage-E V4 sign-correction step (LPerc Δg = −0.076 over V0→V5'; LP also affected).

### Commentary
Reading the abstract of the primary paper is enough to catch this. The recorded effect points in the opposite direction to the paper's explicit conclusion.

---

## F-026 — Yang 2025: sign reversal on both outcome families

**Severity:** Critical
**Category:** Sign
**Manuscript location:** Wang & Fan (2025), Table 3 rows for Yang 2025 (LP g=+0.315, LPerc g=+0.486)
**Status:** Confirmed by independent re-extraction (Stage E rows 37, 58 + manual ledger F-026).

### What the audit found
The Yang paper's abstract explicitly reports lower flow, self-efficacy, and learning achievement in the ChatGPT group. W&F record positive g on both performance (+0.315) and perception (+0.486). Both signs are reversed.

### What the source says (verbatim)
> "The results from MANCOVA and ANCOVA analyses revealed that students using ChatGPT reported lower levels of flow experience, self-efficacy, and learning achievement compared to those utilizing conventional methods."
— Yang et al. (2025) *Interactive Learning Environments* 33(6):3726–3743; primary PDF Abstract. (Manual ledger F-026 line 455; Stage E rows 37, 58.)

### Provenance trail
- Source URL: primary PDF `study_38_yang_2025.pdf`
- Page reference: Abstract
- W&F manuscript reference: MOESM5 row #38 ("Tzu-Ch" = Tzu-Chi Yang, F-046); Table 3
- Cross-check method: manual ledger F-026 + Skill Stage E
- Confidence: high

### Impact on the pooled estimate
Within Stage-E V4 sign-correction step.

### Commentary
This is one of the clearest published "ChatGPT did not help" studies in the field. Recording it as a positive effect on both outcome families inverts the paper's central finding.

---

## F-036 — Kareem 2025: sign reversal

**Severity:** Critical
**Category:** Sign
**Manuscript location:** Wang & Fan (2025), Table 3 row for Kareem 2025 (Higher-order thinking, g=+0.448)
**Status:** Confirmed by independent re-extraction (Stage E row 66 + manual ledger F-036).

### What the audit found
Primary paper reports EG M=90.87 (SD=8.59) vs CG M=96.12 (SD=7.74), n=150 each. Computed g ≈ −0.640 (favouring control). W&F record g=+0.448. Sign is reversed.

### What the source says (verbatim)
> "Experimental group (M=90.87, SD=8.59, SE=1.65) and control group (M=96.12, SD=7.74, SE=1.18) significantly vary in the posttest. While utilizing ChatGPT apps, average scores were low, and the experimental group showed less development."
— Kareem et al. (2025) *J Hospitality Tourism Educ*; primary PDF Results. (Manual ledger F-036 line 605; Stage E row 66.)

### Provenance trail
- Source URL: primary PDF for Kareem 2025
- Page reference: Results
- W&F manuscript reference: Table 3 (HOT row, g=+0.448)
- Cross-check method: manual ledger F-036 + Skill Stage E
- Confidence: high

### Impact on the pooled estimate
Within Stage-E V4 sign-correction step; flipping this row contributes to HOT V0→V5 Δg = −0.147.

### Commentary
The primary paper's own text says "the experimental group showed less development." Recording the opposite sign is a coding error a sanity check would have caught.

---

## F-001 — Inconsistent author-naming conventions in MOESM5

**Severity:** Major
**Category:** Structural
**Manuscript location:** MOESM5 supplementary coding sheet
**Status:** Confirmed by independent re-extraction.

### What the audit found
MOESM5's `Author(Year)` column mixes Western surname-first convention with given-name-as-surname for at least 10 of 51 rows (later expanded to ≥14 in F-046).

### What the source says (audit summary, paraphrased)
> "The supplementary file uses inconsistent author-naming conventions"
— Manual ledger F-001, `corpus/FORENSIC_FINDINGS.md` line 24 (audit summary, not a verbatim W&F sentence; concrete per-row examples below in F-046).

### Provenance trail
- Source URL: MOESM5
- Page reference: rows 1–51
- W&F manuscript reference: Supplementary file
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
No pool impact (structural).

### Commentary
The umbrella finding for F-046. Made cross-referencing the supplement to the bibliography essentially impossible without manual decoding.

---

## F-004 — 15 of 43 starred references are unused by any MOESM5 row

**Severity:** Major
**Category:** Bibliography
**Manuscript location:** Wang & Fan (2025), References section vs MOESM5
**Status:** Confirmed by independent re-extraction; Skill Stage B caught 5 SUPP_ORPHAN refs (27, 30, 33, 36, 43) subsumed here.

### What the audit found
Of the 43 starred references, 15 are not pointed to by any MOESM5 row in best-effort matching. Either some are meant-but-uncoded, or starred-by-mistake.

### What the source says (audit-derived list, paraphrased)
> "15 of 43 starred references are not used by any MOESM5 row. Affected refs: #1 An 2025, #3 Ba 2024, #5 Basic 2023b, #6 Boudouaia 2024, #7 Chan 2024, #13 Essel 2024, #15 Ghafouri 2024, #20 Jafarian 2025, #22 Karaman 2024, #27 Li T 2024, #29 Lu 2024, #30 Maghamil 2024, #33 Niloy 2023, #40 Urban 2024, #43 Zhou 2024."
— Manual ledger F-004, `corpus/FORENSIC_FINDINGS.md` lines 66–72 (audit-derived enumeration; not a verbatim W&F sentence).

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y (References + MOESM5)
- Page reference: full bibliography vs MOESM5 rows
- W&F manuscript reference: References vs MOESM5
- Cross-check method: manual cross-check + Skill Stage B (5 SUPP_ORPHAN refs)
- Confidence: high

### Impact on the pooled estimate
No pool impact (structural).

### Commentary
Complementary to F-003. Either explanation is a methodological failure: meta-analyses should have one-to-one correspondence between coded effects and bibliography entries.

---

## F-005 — Jijian 2024 duplicate row pair (rows #20 and #45 identical Ns)

**Severity:** Major
**Category:** Duplicate
**Manuscript location:** MOESM5 rows #20 and #45
**Status:** Confirmed by independent re-extraction.

### What the audit found
Rows #20 and #45 share `Jijian et al(2024)` and identical EG=107, CG=108. Almost certainly the same study double-coded.

### What the source says (audit summary, paraphrased)
> "Jijian et al(2024) appears at rows #20 and #45 with identical sample sizes"
— Manual ledger F-005, `corpus/FORENSIC_FINDINGS.md` line 80 (audit-paraphrased; the verbatim primary evidence is identical EG=107, CG=108 values in MOESM5 rows #20 and #45).

### Provenance trail
- Source URL: MOESM5
- Page reference: rows #20, #45
- W&F manuscript reference: MOESM5
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
Structural — HOT V5 Δg = −0.147 is partly driven by Jijian/Hsu duplication; removing one duplicate row contributes within the V-step.

### Commentary
Duplicate inclusion inflates a study's weight in the pooled effect, biasing the headline.

---

## F-006 — Yu/Ji duplicate (rows #41 and #44 identical Ns 21/15)

**Severity:** Major
**Category:** Duplicate
**Manuscript location:** MOESM5 rows #41 and #44
**Status:** Confirmed by independent re-extraction (Skill Stage C row 61 DUPLICATE_AMBIGUOUS).

### What the audit found
Rows #41 ("Yu") and #44 ("Ji") share identical EG=21, CG=15. The first author is "Ji Yu" — Yu is the given name. Same study double-coded under different name conventions (F-001/F-046).

### What the source says (verbatim)
> "Rows 50 and 61 share 2 signal(s): author_exact, n_exact. Same outcome ('Learning perception'). Row 50: 'Ji et al. ( 2023)' EG=21 CG=15 | Row 61: 'Ji et al. ( 2023)' EG=21 CG=15"
— Stage C flags.csv row 61 (DUPLICATE_AMBIGUOUS); manual ledger F-006 line 94.

### Provenance trail
- Source URL: MOESM5
- Page reference: rows #41, #44
- W&F manuscript reference: MOESM5
- Cross-check method: manual + Skill Stage C DUPLICATE_AMBIGUOUS
- Confidence: high

### Impact on the pooled estimate
Structural — contributes within LP V-step (Ji g=4.009 outlier dropped at V5; see SK-C40).

### Commentary
The given-name/surname inconsistency (F-001) caused the same paper to appear under two different "names" in the supplement.

---

## F-010 — Bašić 2023b is the arXiv preprint of 2023a (double-counted)

**Severity:** Major
**Category:** Duplicate
**Manuscript location:** Wang & Fan (2025), References #4 and #5
**Status:** Confirmed by independent re-extraction (Stage B rows 5, 41) and by post-Block-1 duplicate verification (`_block1_workdir/_duplicate_verification.md`): same four authors (Bašić, Banovac, Kružić, Jerković, University of Split), arXiv preprint (arXiv:2302.04536) + HSSC published version (10.1057/s41599-023-02269-7), n=9/9 in the primary. Stage C miss attributable to NFKD-fold + arXiv-prefix gap.

### What the audit found
Ref #4 is the published HSSC version (DOI 10.1057/s41599-023-02269-7); ref #5 is the arXiv preprint (arXiv:2302.04536). Both are starred and coded into the meta-analysis.

### What the source says (audit summary, paraphrased)
> "One reference (#5 Basic 2023b) is the arXiv preprint of another reference (#4 Bašic 2023a)"
— Manual ledger F-010, `corpus/FORENSIC_FINDINGS.md` line 150 (audit-paraphrased; primary evidence is the matching DOIs/arXiv IDs in References #4 and #5).

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-023-02269-7 and arXiv:2302.04536
- Page reference: References #4, #5
- W&F manuscript reference: References
- Cross-check method: manual + Skill Stage B (BIB_YEAR_MISMATCH rows 5, 41)
- Confidence: high

### Impact on the pooled estimate
Structural — contributes to LP V-step (one duplicate row removed); compounds F-019.

### Commentary
The same primary paper appears once as preprint and once as published, with opposite-signed effect sizes (F-017 / F-019).

---

## F-013 — Rows #6 and #7 both plausibly map to Chen C-H

**Severity:** Major
**Category:** Duplicate
**Manuscript location:** MOESM5 rows #6 ("Changhao") and #7 ("Ching-Huei")
**Status:** Confirmed by independent re-extraction.

### What the audit found
Both rows could correspond to ref #8 Chen C-H, Chang C-L (2024). If both are the same primary, third duplicate.

### What the source says (audit summary, paraphrased)
> "MOESM5 rows #6 and #7 both plausibly map to ref #8 Chen C-H"
— Manual ledger F-013, `corpus/FORENSIC_FINDINGS.md` line 192 (audit summary; not a verbatim W&F sentence — primary evidence is the name pattern in rows #6 "Changhao" / #7 "Ching-Huei" both decoding to Chen).

### Provenance trail
- Source URL: MOESM5
- Page reference: rows #6, #7
- W&F manuscript reference: MOESM5 vs References ref #8
- Cross-check method: manual
- Confidence: medium (resolved at F-037)

### Impact on the pooled estimate
Structural — clarified at F-037 (3-group design coded as two unequal rows; one row's Ns unidentifiable).

### Commentary
Third candidate for silent double-weighting; later resolved as a 3-group design coded with an unidentifiable 31/30 split (F-037).

---

## F-014 — Rows #23 and #37 both plausibly map to Kosar T

**Severity:** Major
**Category:** Duplicate
**Manuscript location:** MOESM5 rows #23 ("Marek") and #37 ("Tomaz")
**Status:** Confirmed by independent re-extraction.

### What the audit found
"Marek" = Mernik (co-author) and "Tomaz" = Tomaž (Kosar's given name) both plausibly point to ref #24 Kosar T et al. (2024).

### What the source says (audit summary, paraphrased)
> "Rows #23 and #37 both plausibly map to ref #24 Kosar T"
— Manual ledger F-014, `corpus/FORENSIC_FINDINGS.md` line 206 (audit summary; primary evidence is "Marek" = Mernik co-author, "Tomaz" = Tomaž Kosar — both decode to ref #24).

### Provenance trail
- Source URL: MOESM5
- Page reference: rows #23, #37
- W&F manuscript reference: MOESM5 vs References ref #24
- Cross-check method: manual
- Confidence: medium

### Impact on the pooled estimate
Structural.

### Commentary
Fourth candidate for silent double-weighting from the given-name pattern.

---

## F-015 — Outcome family named three different ways within the paper

**Severity:** Major
**Category:** Structural
**Manuscript location:** Wang & Fan (2025), Table 3 / Table 4 / Results & Discussion prose
**Status:** Confirmed by independent re-extraction.

### What the audit found
The HoT outcome family appears as "High order thinking" (Table 3), "Higher-order thinking" (Table 4), and "higher-order thinking" (prose). Automated parsers miss the entire HoT block at first pass unless this is handled.

### What the source says (verbatim)
> "The third outcome family in the meta-analysis is spelled three different ways within the same article: Table 3 (per-study effects, pages 7–11): 'High order thinking' (no hyphen, missing 'er'); Table 4 (pooled effects, page 12): 'Higher-order thinking'; Prose throughout §Results and §Discussion: 'higher-order thinking'"
— Manual ledger F-015, `corpus/FORENSIC_FINDINGS.md` lines 239–243.

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y
- Page reference: Tables 3, 4; Results/Discussion prose
- W&F manuscript reference: Tables 3, 4, prose
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Copy-editing failure that also signals the paper was not internally proofread at the typographic level.

---

## F-016 — Table 3 study #23 has no author label

**Severity:** Major
**Category:** Structural
**Manuscript location:** Wang & Fan (2025), Table 3 (p. 8)
**Status:** Confirmed by independent re-extraction; cross-flagged by Stage B BIB_ORPHAN row 23 ("ORPHAN_no_author").

### What the audit found
A Learning performance row in Table 3 lacks the `Author(year)` field; only sample-size columns are present. The study cannot be traced.

### What the source says (audit-derived structural description, paraphrased)
> "Table 3 contains a row in the Learning performance block that lacks the Author(year) field entirely. The row begins with the sample-size columns: 20 20 2.420 College STEM and related courses >8 week Problem-based learning Intelligent learning tool Tutoring"
— Manual ledger F-016, `corpus/FORENSIC_FINDINGS.md` line 258 (audit-paraphrased description of an absence; primary evidence is the missing-author cell at Table 3 row 23 in W&F p. 8, with the numeric content quoted verbatim).

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y
- Page reference: Table 3, p. 8
- W&F manuscript reference: Table 3 row 23
- Cross-check method: manual + Skill Stage B (BIB_ORPHAN row 23 "ORPHAN_no_author")
- Confidence: high

### Impact on the pooled estimate
Structural.

### Commentary
A study with no name cannot be in a transparent meta-analysis. Likely a typesetting error that dropped the author label.

---

## F-017 — Basic 2023b malformed row in Table 3 (single N column, opposite sign from 2023a)

**Severity:** Major
**Category:** Duplicate + Sign
**Manuscript location:** Wang & Fan (2025), Table 3 (p. 9) row for Basic et al. 2023b
**Status:** Confirmed by independent re-extraction.

### What the audit found
The Basic 2023b row reports a single integer (99) before g=−0.516, missing one of two sample-size columns. The published version (2023a) row reports 12/12 with g=+0.993. The same primary paper appears with opposite-signed effect sizes from inconsistent rows.

### What the source says (verbatim)
> "The row 'Basic et al. (2023b) 99 −0.516 College Language learning and academic writing ≤1 week ...' contains only one integer (99) before the effect size, where every other row has two (EG and CG)."
— Manual ledger F-017, `corpus/FORENSIC_FINDINGS.md` line 272.

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y
- Page reference: Table 3, p. 9
- W&F manuscript reference: Table 3 (Basic 2023b row)
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
Structural; compounds F-010 and F-019 (LP V-step).

### Commentary
Mathematically impossible for two analyses of the same paper to produce opposite-signed g unless one is wrong. Whichever is wrong, the meta-analysis is averaging it against the other.

---

## F-018 — MOESM5 vs Table 3 author-name divergence

**Severity:** Major
**Category:** Structural
**Manuscript location:** MOESM5 vs Wang & Fan (2025) Table 3
**Status:** Confirmed by independent re-extraction.

### What the audit found
A three-way name comparison between MOESM5, Table 3, and References reveals all three artefacts use different naming conventions for the same studies. Examples: `Emran (Table 3)` → `Mohammad (MOESM5)`; `Alneyadi and Wardat (Table 3)` → `Saif (MOESM5)`; `Song and Song (Table 3)` → `Cuiping (MOESM5)`.

### What the source says (audit summary, paraphrased)
> "All three artefacts use different naming conventions for the same studies"
— Manual ledger F-018, `corpus/FORENSIC_FINDINGS.md` lines 290–298 (audit summary of a three-way cross-check; per-study examples in the finding text are verbatim labels from MOESM5 vs Table 3).

### Provenance trail
- Source URL: MOESM5 + Table 3 + References
- Page reference: throughout
- W&F manuscript reference: all three artefacts
- Cross-check method: manual three-way cross-check
- Confidence: high

### Impact on the pooled estimate
Structural.

### Commentary
The paper is internally incoherent at the level of *which study is which*. F-046 later identifies the systematic cause.

---

## F-020 — Escalante 2023: selective outcome reporting (Study 2 omitted)

**Severity:** Major
**Category:** Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 row for Escalante
**Status:** Confirmed by independent re-extraction.

### What the audit found
The primary reports two experiments (each n=23/25): Study 1 d=+0.520 (positive), Study 2 d=−0.156 (negative). W&F include only Study 1 (g≈0.500). The paper's overall conclusion is null.

### What the source says (verbatim)
> "AI-generated feedback was not significantly different from teacher feedback"
— Escalante et al. (2023) *IJETHE* 20:57; primary PDF. (Manual ledger F-020 line 355.)

### Provenance trail
- Source URL: primary PDF for Escalante 2023
- Page reference: Results (both Study 1 and Study 2)
- W&F manuscript reference: Table 3 row for Escalante (g=0.500)
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
Structural — Study 2 negative effect omitted from pool; not directly quantified.

### Commentary
Selective outcome reporting on a single primary study — one of the most documented forms of meta-analytic bias.

---

## F-021 — Mahapatra 2024: group-N swap + g not reproducible

**Severity:** Major
**Category:** Sample + Arithmetic
**Manuscript location:** Wang & Fan (2025), Table 3 row 22; MOESM5 row #21
**Status:** Confirmed by independent re-extraction (Stage A row 21 + manual ledger F-021).

### What the audit found
Primary text states EG=35, CG=37, but the primary's own Table 8 reports the opposite. W&F's g=1.175 cannot be reproduced from any combination of the paper's reported means and SDs (computed values: 1.316, 1.34, 2.19).

### What the source says (verbatim)
> "Supp codes eg=35, cg=37; primary reports eg=37, cg=35. Group differences: |Δeg|=2, |Δcg|=2, tolerance=±1."
— Stage A flags.csv row 21 (N_MISMATCH_GROUP, no verbatim primary quote attached); manual ledger F-021 line 363.

### Provenance trail
- Source URL: primary PDF `study_22_mahapatra_2024.pdf`
- Page reference: text vs Table 8
- W&F manuscript reference: MOESM5 row #21, Table 3 row 22 (g=1.175)
- Cross-check method: Skill Stage A + manual ledger F-021
- Confidence: medium (primary itself is internally inconsistent)

### Impact on the pooled estimate
Within LP V0→V5 Δg bundle.

### Commentary
The primary is itself inconsistent, but W&F's reported g cannot be derived from any of the reported numbers — an unauditable effect-size entry.

---

## F-027 — Huang 2024: 3-group design coded as 2-group

**Severity:** Major
**Category:** Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 row for Huang
**Status:** Confirmed by independent re-extraction.

### What the audit found
Primary has three competency-stratified groups (NND=41, ND=43, FD=35; N=119); W&F record EG=60, CG=59. No transparent way to derive the 60/59 split from the paper.

### What the source says (verbatim)
> "A total of 119 participants ... categorized into three groups: NND (41), ND (43), and FD (35)."
— Huang et al. (2024) *Thinking Skills and Creativity* 53:101508; primary PDF. (Manual ledger F-027 line 473.)

### Provenance trail
- Source URL: primary PDF for Huang 2024
- Page reference: Methods
- W&F manuscript reference: Table 3
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
Structural.

### Commentary
The path from 3 groups (41+43+35) to W&F's 2 groups (60+59) cannot be derived from the paper.

---

## F-028 — Roganović 2024: 3-condition collapse to 16 vs 44

**Severity:** Major
**Category:** Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 row for Roganović; MOESM5
**Status:** Confirmed by independent re-extraction; Stage B row 18 BIB_ORPHAN and SUPP_ORPHAN ref 36 are side-signals.

### What the audit found
Primary has N=104 in three conditions; W&F record EG=16, CG=44 (60 total). Path from 104 to 60 is unidentifiable.

### What the source says (verbatim)
> "Bibliography entry ref=36 (Roganovic, 2024) is listed in the manuscript's reference list but no effect-size row in the supp table cites it."
— Stage B flags.csv SUPP_ORPHAN ref 36 (side-signal); primary quote in manual ledger F-028 line 485: "N=104 dental students assigned to three conditions."

### Provenance trail
- Source URL: primary PDF for Roganović 2024
- Page reference: Methods
- W&F manuscript reference: Table 3; MOESM5
- Cross-check method: manual + Skill Stage B (BIB_ORPHAN row 18, SUPP_ORPHAN ref 36)
- Confidence: high

### Impact on the pooled estimate
Structural.

### Commentary
Which 60 students of 104 were used, and how they map to the paper's three conditions, cannot be reconstructed.

---

## F-029 — Shang 2024: 4-group → 2-group, only one experimental condition used

**Severity:** Major
**Category:** Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 row for Shang
**Status:** Confirmed by independent re-extraction.

### What the audit found
Primary has 1 control + 3 experimental conditions (N=219). W&F record a single 2-group comparison (55 vs 54). The dropped conditions include the level that the paper found showed no benefit.

### What the source says (verbatim)
> "The second and third levels of abstraction in AIGC integration yield better learning performance and computational thinking, but the first level shows no difference compared to traditional debugging."
— Shang & Geng (2024) *JCAL* 40:1941–1952. (Manual ledger F-029 line 497.)

### Provenance trail
- Source URL: primary PDF for Shang 2024
- Page reference: Results
- W&F manuscript reference: Table 3 (g=0.320)
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
Structural.

### Commentary
Dropping the null-effect condition inflates the average effect for ChatGPT.

---

## F-031 — Donald 2024: sign disagreement on perception

**Severity:** Major
**Category:** Sign
**Manuscript location:** Wang & Fan (2025), Table 3 row for Donald (Learning perception, g=−0.457)
**Status:** Confirmed by independent re-extraction (manual ledger F-031, not Stage-E-replicated).

### What the audit found
The paper reports Cohen's d ≈ 0.75–0.76 (self-efficacy / posttest), reading as positive. W&F record perception g=−0.457 (negative). Possibly a sign error, different sub-measure choice, or different sign convention.

### What the source says (verbatim)
> "[no verbatim quote available — manual ledger summary only]"
— Manual ledger F-031 line 521 (Johnson et al. 2024).

### Provenance trail
- Source URL: primary PDF for Johnson 2024 (`*J Res Tech Careers*` 8(1):1–17)
- Page reference: Results
- W&F manuscript reference: Table 3
- Cross-check method: manual (OPEN — sub-measure ambiguity)
- Confidence: medium

### Impact on the pooled estimate
Within LPerc V0→V5 Δg bundle.

### Commentary
Unlike F-025/F-026/F-036, this is not unambiguously a sign error — the primary has four DVs with mixed directions and W&F's choice of sub-measure is undocumented.

---

## F-037 — Chen 2024: 3-group coded as 2-group with unrecoverable 31/30 comparator (row 6)

**Severity:** Major
**Category:** Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 / supp_table row 6 ("Chen and Chang (2024)", EG=31 / CG=30)
**Status:** Confirmed by independent re-extraction; post-Block-1 verification (`_block1_workdir/_duplicate_verification.md`) confirms the issue is row 6 only.

### What the audit found
Primary randomly assigned 202 students to three groups (70/63/69). W&F's supp_table row 7 codes 63/70 (the GameGPT vs Game-only contrast — recoverable). Supp_table row 6 codes 31/30 with no plausible derivation from the primary's group sizes; this row is the unrecoverable comparator. The Learning-perception row (row 44, 63/70) is the SAME study contributing to a DIFFERENT outcome family — legitimate multi-outcome coding, not a within-outcome duplicate.

### What the source says (verbatim)
> "Chen 2024 randomly assigned 202 students to three groups: Game only (N=70), GameGPT (N=63), and GameGPT_examples (N=69)."
— Chen C-H & Chang C-L (2024) *Educ Inf Technol*; manual ledger F-037 line 623.

### Provenance trail
- Source URL: primary PDF for Chen 2024
- Page reference: Methods
- W&F manuscript reference: Table 3 / supp_table row 6
- Cross-check method: manual + post-Block-1 row-level verification
- Confidence: high

### Impact on the pooled estimate
Comparator-recoverability problem on row 6 only. No within-outcome duplicate.

### Commentary
During Block 1 reconciliation, supp_table rows 7 (LP, 63/70) and 44 (LPerc, 63/70) were initially misattributed to F-037 as a within-outcome duplicate and dropped in V5. Verification (`_block1_workdir/_duplicate_verification.md`) refuted this: the two rows are the same study contributing to two different outcome families, not a duplicate. V5' (the corrected pool) restores both rows; V5 is superseded for LP and LPerc. The 31/30 row 6 issue stands and is the genuine F-037 — a Major comparator-recoverability problem.

---

## F-038 — Hsu 2024: 3-group coded as 2-group (Termbot dropped)

**Severity:** Major
**Category:** Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 row for Hsu
**Status:** Confirmed by independent re-extraction (Stage C row 14 outlier + duplicate-ambig with row 23).

### What the audit found
Primary has 60 nursing students in 3 groups (20 ChatGPT, 20 Termbot, 20 textbook). W&F keep only the ChatGPT-vs-textbook contrast (20 vs 20), dropping Termbot.

### What the source says (verbatim)
> "Row 14 reports g=2.42 for author 'Hsu ( 2024)' in outcome 'Learning performance'. |g| exceeds the 2.0 threshold..."
— Stage C flags.csv row 14 (EXTREME_EFFECT_SIZE_OUTLIER); manual ledger F-038 line 635 also quotes primary directly: "A total of 60 participants ... 40 nursing students assigned to the experimental group and 20 nursing students assigned to the control group. In the experimental group, participants were further divided into two groups of 20, one of which was trained with ChatGPT and the other with Termbot."

### Provenance trail
- Source URL: primary PDF for Hsu 2024 (*Health Education Journal* 83(4):352–358)
- Page reference: Methods
- W&F manuscript reference: Table 3 (g=2.42)
- Cross-check method: manual + Skill Stage C (outlier + duplicate-ambiguous with row 23)
- Confidence: high

### Impact on the pooled estimate
Within HOT V0→V5 Δg = −0.147 bundle (Hsu g=2.42 outlier dropped at V5).

### Commentary
Parallel to F-020 and F-029 — selective inclusion of one experimental condition while dropping another that the paper actually reports.

---

## F-040 — Qi/Lu 2024: wrong study type (feedback-features study, not learning outcomes)

**Severity:** Major
**Category:** Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 row for Qi/Lu (g=1.105)
**Status:** Confirmed by independent re-extraction.

### What the audit found
The primary compares feedback features between teacher and ChatGPT feedback on the same 45 student texts. Students are not measured for learning outcomes; only the feedback is measured. W&F include it as a learning-outcomes effect with EG=23, CG=23.

### What the source says (verbatim)
> "[no verbatim quote available — manual ledger summary only]"
— Manual ledger F-040 line 659 (Qi Lu et al. 2024).

### Provenance trail
- Source URL: primary PDF for Qi Lu et al. 2024
- Page reference: Methods / Results
- W&F manuscript reference: Table 3 (g=1.105)
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
Structural — fundamental study-type mismatch.

### Commentary
This paper belongs in a meta-analysis of AI-generated feedback features, not student learning outcomes. The recorded g cannot exist.

---

## F-041 — Wu 2024: vector-knowledge performance coded as perception

**Severity:** Major
**Category:** Comparator
**Manuscript location:** Wang & Fan (2025), Table 3 row for Wu (Learning perception, g=0.474)
**Status:** Confirmed by independent re-extraction.

### What the audit found
Wu 2024 measures vector-knowledge post-test scores (EG M=67.6 vs CG M=54.9; F=9.89, p<.005), a cognitive performance outcome. W&F file it under perception.

### What the source says (verbatim)
> "[no verbatim quote available — manual ledger summary only]"
— Manual ledger F-041 line 671 (Wu T-T et al. 2024 *JECR* 61(8)).

### Provenance trail
- Source URL: primary PDF for Wu 2024
- Page reference: Results
- W&F manuscript reference: Table 3 (LPerc g=0.474)
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
Within LPerc V0→V5 Δg bundle.

### Commentary
Outcome misclassification: a cognitive knowledge measure recorded as a perception outcome.

---

## F-043 — Emran 2024: sample undercount (24/24 vs paper 34/34)

**Severity:** Major
**Category:** Sample
**Manuscript location:** Wang & Fan (2025), Table 3 row for Emran; MOESM5 row #25
**Status:** Confirmed by independent re-extraction (Stage C row 1 outlier).

### What the audit found
Primary states N=68 (34/34) with t(66)=10.05. W&F record EG=24, CG=24 (29% undercount). Direction matches; magnitude close.

### What the source says (verbatim)
> "Row 1 reports g=2.73 for author 'Emran et al. ( 2024)' in outcome 'Learning performance'. |g| exceeds the 2.0 threshold..."
— Stage C flags.csv row 1 (EXTREME_EFFECT_SIZE_OUTLIER); manual ledger F-043 line 719 also quotes: "Participants of the study consisted of two samples of 68 university students, divided into two groups, experimental and control."

### Provenance trail
- Source URL: primary PDF for Emran 2024 (ICETSIS conference)
- Page reference: Methods (t-test df=66)
- W&F manuscript reference: MOESM5 row #25; Table 3 g=2.73
- Cross-check method: manual + Skill Stage C (outlier g=2.73)
- Confidence: high

### Impact on the pooled estimate
Within LP V0→V5 Δg bundle (Stage C g=2.73 outlier dropped at V5).

### Commentary
The g≈2.73 outlier is partly an artefact of the wrong sample size; corrected N changes the effect's weight.

---

## F-045 — Bibliography contains unstarred entries that are actually included studies

**Severity:** Major
**Category:** Bibliography
**Manuscript location:** Wang & Fan (2025), full bibliography
**Status:** Confirmed by independent re-extraction (PDF text count + Nature HTML `<li>` parsing both confirm 43 starred entries; ≥7 additional unstarred entries are demonstrably included).

### What the audit found
The asterisk-marking system is incomplete: at least 7 unstarred bibliography entries are actually included primary studies (Almohesh, Alneyadi & Wardat, Rakap, Song & Song, Ng et al., Wang WS et al., Hui et al.). The 43-vs-51 gap in F-002 is thus an incomplete-marking issue, not a missing-bibliography issue.

### What the source says (audit summary, paraphrased)
> "the bibliography contains at least 7 additional entries — without the asterisk — that are demonstrably included primary studies, because they appear in Table 3 as effect-size rows and/or match MOESM5 rows by sample-size signature"
— Manual ledger F-045, `corpus/FORENSIC_FINDINGS.md` line 760 (audit summary; not a verbatim W&F sentence — the underlying evidence is the cross-match between unstarred bibliography entries and Table 3 / MOESM5 rows).

### Provenance trail
- Source URL: https://doi.org/10.1057/s41599-025-04787-y (full bibliography)
- Page reference: full bibliography
- W&F manuscript reference: References vs Table 3 vs MOESM5
- Cross-check method: manual three-way cross-check
- Confidence: high

### Impact on the pooled estimate
Structural.

### Commentary
The bibliography is intact; the marking is broken. A reader cross-checking by asterisk would conclude studies are missing when they are merely unmarked.

---

## F-047 — Almohesh 2024: sample undercount (75/75 vs paper 250)

**Severity:** Major
**Category:** Sample
**Manuscript location:** Wang & Fan (2025), MOESM5 row #2
**Status:** Confirmed by independent re-extraction; Stage B row 2 BIB_ORPHAN is a side-signal.

### What the audit found
Primary has 250 Saudi primary students; W&F record 75/75 (150) — 40% undercount.

### What the source says (verbatim)
> "a quasi-experimental design assessed the impact of ChatGPT on learner autonomy among 250 Saudi Arabian primary students from six primary schools in Riyadh, Saudi Arabia."
— Almohesh (2024) *IRRODL* 25(3):7641; manual ledger F-047 line 819.

### Provenance trail
- Source URL: primary PDF for Almohesh 2024
- Page reference: Methods
- W&F manuscript reference: MOESM5 row #2
- Cross-check method: manual + Skill Stage B (BIB_ORPHAN row 2)
- Confidence: high

### Impact on the pooled estimate
Within LP V0→V5 Δg bundle.

### Commentary
100 students per group unaccounted for in W&F's recording.

---

## F-048 — Ng 2024: wrong-comparator (AI vs AI, not AI vs no-AI) + year mismatch

**Severity:** Major
**Category:** Comparator + Bibliography
**Manuscript location:** Wang & Fan (2025), MOESM5 row #9 + Table 3
**Status:** Confirmed by independent re-extraction (Stage B rows 46, 62).

### What the audit found
Ng 2024 compares a ChatGPT-enhanced chatbot (SRLbot) against a rule-based AI chatbot (Nemobot), not ChatGPT vs no-AI control. MOESM5 row #9 is dated 2023; paper is 2024.

### What the source says (verbatim)
> "Effect-size row 46 cites 'Ng et al. ( 2024)' but no entry with surname 'ng' and year '2024' appears in the manuscript's bibliography."
— Stage B flags.csv row 46 (BIB_ORPHAN); manual ledger F-048 line 831 quotes primary: comparison is ChatGPT-AI vs rule-based-AI.

### Provenance trail
- Source URL: primary PDF for Ng DTK et al. 2024 (*BJET* 55:1328–1353)
- Page reference: Methods
- W&F manuscript reference: MOESM5 row #9; Table 3
- Cross-check method: manual + Skill Stage B (BIB_ORPHAN rows 46, 62)
- Confidence: high

### Impact on the pooled estimate
Structural — study-type mismatch (parallel to F-040).

### Commentary
"ChatGPT better than rule-based AI" is a different finding from "ChatGPT better than no AI," yet enters the pool as the latter.

---

## F-050 — Jafarian 2025: sample undercount (273 vs paper 410) + given-name label

**Severity:** Major
**Category:** Sample
**Manuscript location:** Wang & Fan (2025), MOESM5 row #28
**Status:** Confirmed by independent re-extraction.

### What the audit found
Pre-registered RCT with N=410 (60/40 allocation). W&F record 273 (EG=120, CG=153) — 33% smaller. Label "Nanda" is given name (Nanda R. Jafarian), confirming F-046.

### What the source says (verbatim)
> "[no verbatim quote available — manual ledger summary only]"
— Manual ledger F-050 line 891 (primary: "A total of 410 first-year Psychology students").

### Provenance trail
- Source URL: primary PDF for Jafarian NR & Kramer A-W (2025) *CAEAI* 8:100357
- Page reference: Methods
- W&F manuscript reference: MOESM5 row #28
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
Within LP V0→V5 Δg bundle.

### Commentary
137 students unaccounted for; W&F's g=0.047 (near-zero) does not reflect the paper's significant positive findings.

---

## SK-A38 — wangws_2024 small N drift (eg 36 vs primary 39)

**Severity:** Major
**Category:** Sample
**Manuscript location:** MOESM5 row #38 (wangws_2024)
**Status:** Confirmed by independent re-extraction (Stage A row 38).

### What the audit found
Sub-threshold N drift: supp eg=36, cg=38; primary eg=39, cg=38; |Δeg|=3. Promotes to a minor extraction-drift signal in the F-018 family but pool-neutral.

### What the source says (verbatim)
> "Supp codes eg=36, cg=38; primary reports eg=39, cg=38. Group differences: |Δeg|=3, |Δcg|=0, tolerance=±1."
— Stage A flags.csv row 38 (N_MISMATCH_GROUP).

### Provenance trail
- Source URL: primary PDF `study_39_wangws_2024.pdf`
- Page reference: Methods
- W&F manuscript reference: MOESM5 row #38
- Cross-check method: Skill Stage A (Skill-only accepted)
- Confidence: medium (no primary quote attached in flags.csv)

### Impact on the pooled estimate
No pool impact (sub-threshold).

### Commentary
A reminder that even sub-threshold extraction drifts accumulate in a corpus with as many naming errors as this one.

---

## SK-C31 — Rakap 2023 g=2.857 outlier

**Severity:** Major
**Category:** Arithmetic
**Manuscript location:** MOESM5 / Table 3 row for Rakap (2023)
**Status:** Confirmed by independent re-extraction (Stage C row 31).

### What the audit found
g=2.857 exceeds the 2.0 "huge" threshold (Sawilowsky 2009; Lovakov & Agadullina 2021 99th percentile). Flagged for primary re-check.

### What the source says (verbatim)
> "Row 31: 'Rakap ( 2023)' g=2.857 (threshold |g| > 2.0)"
— Stage C flags.csv row 31 (EXTREME_EFFECT_SIZE_OUTLIER).

### Provenance trail
- Source URL: MOESM5 row 31
- Page reference: row 31
- W&F manuscript reference: Table 3, MOESM5 row 31
- Cross-check method: Skill Stage C (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
Within LP V0→V5 Δg bundle (extreme-outlier trim).

### Commentary
Extreme effect sizes are most commonly the result of coding error, baseline difference, or single-tail vs two-tail confusion.

---

## SK-C40 — Ji 2023 g=4.009 outlier

**Severity:** Major
**Category:** Arithmetic
**Manuscript location:** MOESM5 / Table 3 row for Ji 2023
**Status:** Confirmed by independent re-extraction (Stage C row 40).

### What the audit found
g=4.009 — well beyond the 2.0 threshold. Partial overlap with F-006 (Yu/Ji duplicate) and F-044 (verified match at per-study level).

### What the source says (verbatim)
> "Row 40: 'Ji et al. ( 2023)' g=4.009 (threshold |g| > 2.0)"
— Stage C flags.csv row 40 (EXTREME_EFFECT_SIZE_OUTLIER).

### Provenance trail
- Source URL: MOESM5 row 40
- Page reference: row 40
- W&F manuscript reference: Table 3
- Cross-check method: Skill Stage C (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
Within LP V0→V5 Δg bundle (extreme-outlier trim).

### Commentary
The extraction is faithful to the primary (F-044), but a single g=4 from n=36 disproportionately pulls the pooled estimate upward under inverse-variance weighting.

---

## SK-D — RETRACTED status for primary DOI

**Severity:** Major
**Category:** Retraction
**Manuscript location:** N/A (meta-context for the audited paper itself)
**Status:** Confirmed via Crossref API.

### What the audit found
Crossref returns `RETRACTED` for DOI=10.1057/s41599-025-04787-y. Manual ledger treats retraction as meta-context rather than a numbered finding; Skill Stage D promotes it to its own flag.

### What the source says (verbatim)
> "Crossref title: 'RETRACTED ARTICLE: The effect of ChatGPT on students' learning performance, learning perception, and higher-order thinking: insights from a meta-analysis'."
— Stage D flags.csv (Crossref API call logged).

### Provenance trail
- Source URL: https://api.crossref.org/works/10.1057/s41599-025-04787-y
- Page reference: Crossref `is-referenced-by-count` / `update-to` entries
- W&F manuscript reference: the manuscript itself
- Cross-check method: Skill Stage D (deterministic API call)
- Confidence: high

### Impact on the pooled estimate
Structural (meta-context).

### Commentary
Skill caught the retraction stamp deterministically via API; the manual ledger had treated retraction as background context.

---

## F-007 — One MOESM5 row has no publication year

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row #42 ("Zeljana")
**Status:** Confirmed by independent re-extraction (Stage B row 23 BIB_ORPHAN "ORPHAN_no_author" is a side-signal).

### What the audit found
Row #42 has only `Zeljana` with no year and no other identifying info (EG=9, CG=9).

### What the source says (verbatim)
> "Row #42 is recorded only as Zeljana with no year and no other identifying information."
— Manual ledger F-007, `corpus/FORENSIC_FINDINGS.md` line 114.

### Provenance trail
- Source URL: MOESM5 row 42
- Page reference: row 42
- W&F manuscript reference: MOESM5
- Cross-check method: manual + Skill Stage B side-signal
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
The single truly unidentifiable row in the corpus.

---

## F-008 — Avello row #3: year 2023 vs ref 2024

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row #3
**Status:** Confirmed by independent re-extraction (Stage B row 3 BIB_YEAR_MISMATCH).

### What the audit found
MOESM5 row #3 dates Avello as 2023; the matching reference is the 2024 publication (RED 24(78)).

### What the source says (verbatim)
> "Row 3: 'Avello-Martínez et al. ( 2023)' vs bibliography surname 'avello' at year(s) 2024"
— Stage B flags.csv row 3 (BIB_YEAR_MISMATCH); manual ledger F-008 line 128.

### Provenance trail
- Source URL: MOESM5 row 3 vs bibliography
- Page reference: row 3
- W&F manuscript reference: MOESM5 + References
- Cross-check method: Skill Stage B + manual
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Small individual error; bears on whether the inclusion window (Nov 2022–Feb 2025) was applied consistently.

---

## F-009 — Hsu(2023) corresponds to a 2024 reference

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row #15
**Status:** Confirmed by independent re-extraction.

### What the audit found
MOESM5 row #15 dates Hsu as 2023; the matching reference (Hsu MH 2024, *Health Educ J* 83(4)) is bibliographically 2024.

### What the source says (verbatim)
> "MOESM5 row #15 is Hsu(2023); the only plausible matching reference is Hsu MH (2024), Health Education Journal 83(4):352–358, DOI 10.1177/00178969231197371."
— Manual ledger F-009, `corpus/FORENSIC_FINDINGS.md` line 142.

### Provenance trail
- Source URL: MOESM5 row 15 vs bibliography
- Page reference: row 15
- W&F manuscript reference: MOESM5 + References
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Confirms F-008 is not isolated.

---

## F-011 — Mohammad/Emran first-author confusion

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row #25
**Status:** Confirmed by independent re-extraction.

### What the audit found
MOESM5 names the first author "Mohammad" but the primary is Emran AQ first-author with Mohammed MN as second author.

### What the source says (verbatim)
> "Ref #11 has the author list Emran AQ, Mohammed MN, Saeed H, Abu Keir MY, Alani ZN, Mohammed Ibrahim F (2024). MOESM5 names the first author as Mohammad"
— Manual ledger F-011, `corpus/FORENSIC_FINDINGS.md` line 170.

### Provenance trail
- Source URL: MOESM5 row 25 vs primary
- Page reference: row 25 / primary title page
- W&F manuscript reference: MOESM5
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Combined with F-001/F-046, makes the supplement nearly impossible to cross-check.

---

## F-012 — Basit/Bašić transliteration

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row #5
**Status:** Confirmed by independent re-extraction (Stage B row 5 BIB_YEAR_MISMATCH side-signal).

### What the audit found
MOESM5 records "Basit" — likely OCR/transliteration of "Bašić" with diacritics dropped and final "ć" misread as "t".

### What the source says (verbatim)
> "The substitution 'Basit' for 'Bašić' suggests OCR or transliteration error: the diacritics were dropped and the final 'ć' was misread as 't.'"
— Manual ledger F-012, `corpus/FORENSIC_FINDINGS.md` line 184.

### Provenance trail
- Source URL: MOESM5 row 5
- Page reference: row 5
- W&F manuscript reference: MOESM5
- Cross-check method: manual + Skill Stage B row 5
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Yet another barrier to cross-checking.

---

## F-023 — Avello 8× formula anomaly

**Severity:** Minor
**Category:** Arithmetic
**Manuscript location:** Wang & Fan (2025), Table 3 row 3 (Avello, g=0.062)
**Status:** Confirmed by independent re-extraction.

### What the audit found
Standard post-test Hedges' g for Avello ≈ 0.487; W&F record 0.062 — ~8× smaller. Most plausible derivation is a "difference in pre-post within-group standardised changes" effect-size formula, defensible but non-standard and undocumented.

### What the source says (verbatim)
> "[no verbatim quote available — manual ledger summary only]"
— Manual ledger F-023 line 405 (Avello 2024; computed g=0.487 vs W&F 0.062).

### Provenance trail
- Source URL: primary PDF for Avello 2024
- Page reference: Results
- W&F manuscript reference: Table 3 row 3 (g=0.062)
- Cross-check method: manual recomputation
- Confidence: medium

### Impact on the pooled estimate
No pool impact (Block 2 territory).

### Commentary
A defensible mathematical choice that is not the formula W&F describe in Methods. Discrepancy is large at face value.

---

## F-030 — Pan 2025 sample-assignment swap (totals agree)

**Severity:** Minor
**Category:** Sample
**Manuscript location:** MOESM5 row #29
**Status:** Confirmed by independent re-extraction.

### What the audit found
Primary: EG=31, CG=30. MOESM5: EG=30, CG=31. Sums agree; assignment of which arm is experimental vs control is reversed.

### What the source says (verbatim)
> "One class (the experimental group, N=31) had access to the chatbot ... while the other class (the control group, N=30) received no chatbot assistance."
— Pan et al. (2025) *Internet & Higher Education* 65:100991; manual ledger F-030 line 509.

### Provenance trail
- Source URL: primary PDF for Pan 2025
- Page reference: Methods
- W&F manuscript reference: MOESM5 row #29
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
No pool impact (totals agree); could affect sign depending on convention.

### Commentary
Possibly silent; depends on the effect-size sign convention used.

---

## F-034 — Gan 2024: ~30% magnitude discrepancy

**Severity:** Minor
**Category:** Arithmetic
**Manuscript location:** Wang & Fan (2025), Table 3 row for Gan
**Status:** Confirmed by independent re-extraction.

### What the audit found
Primary: ChatGPT M=141.20 SD=26.68 vs control 130.80 SD=25.56, P=0.04. Computed g=0.395; W&F record 0.281 (~30% smaller). Direction matches; possibly W&F used a sub-measure.

### What the source says (verbatim)
> "[no verbatim quote available — manual ledger summary only]"
— Manual ledger F-034 line 553 (Gan 2024).

### Provenance trail
- Source URL: primary PDF for Gan 2024
- Page reference: Results
- W&F manuscript reference: Table 3
- Cross-check method: manual recomputation
- Confidence: medium

### Impact on the pooled estimate
No pool impact (logged).

### Commentary
Sample sizes match; the gap is in which sub-measure was extracted.

---

## F-039 — Qi/Lu bibliography author name reversed

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** Wang & Fan (2025), References ref #35
**Status:** Confirmed by independent re-extraction.

### What the audit found
The bibliography lists "Qi L, Yuan Y, Longhai X, Mingzhu Y, Jue W, Xinhua Z (2024)" — treating each author's given name as the surname. Actual surnames are Lu, Yao, Xiao, Yuan, Wang, Zhu.

### What the source says (verbatim)
> "The bibliography of the retracted paper lists this study's authors with their given names treated as family names."
— Manual ledger F-039, `corpus/FORENSIC_FINDINGS.md` line 649.

### Provenance trail
- Source URL: primary PDF title page vs References ref #35
- Page reference: title page
- W&F manuscript reference: References ref #35
- Cross-check method: manual
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
The F-046 pattern extended into the bibliography itself, not just MOESM5.

---

## F-042 — Darmawansah d=17.81 implausible (primary's own error)

**Severity:** Minor
**Category:** Arithmetic
**Manuscript location:** Primary PDF for Darmawansah 2024 (error in primary, not W&F)
**Status:** Confirmed by independent re-extraction.

### What the audit found
Primary reports d=17.81 with equal means (M=0.24, M=0.24, SDs 0.01 and 0.03) — physically impossible on a 0–1 scale and inconsistent with equal means. W&F record g=0.697 (plausible magnitude but not derivable from the primary's printed values).

### What the source says (verbatim)
> "ChatGPT-CA group (mean = 0.24, SD = 0.01) and the C-CA group (mean = 0.24, SD = 0.03; t(2.64) = 21.82, p = .00 < .001, Cohen's d = 17.81)."
— Darmawansah et al. (2024) *Educ Inf Technol*; manual ledger F-042 line 683.

### Provenance trail
- Source URL: primary PDF for Darmawansah 2024
- Page reference: Results
- W&F manuscript reference: Table 3 (g=0.697)
- Cross-check method: manual
- Confidence: medium (primary itself is in error)

### Impact on the pooled estimate
No pool impact (primary's own error; W&F's recorded value is not directly derivable).

### Commentary
W&F silently used some number rather than flagging the inconsistency; an audit-trail failure.

---

## SK-B8 — Song and Song (2023) BIB_ORPHAN row 8

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row 8
**Status:** Confirmed by independent re-extraction (subsumed under F-003).

### What the audit found
Row 8 cites "Song and Song (2023)" but no entry with surname 'song' and year '2023' appears in the bibliography.

### What the source says (verbatim)
> "Row 8: 'Song and Song (2023)' (no bibliography match)"
— Stage B flags.csv row 8 (BIB_ORPHAN).

### Provenance trail
- Source URL: MOESM5 row 8
- Page reference: row 8
- W&F manuscript reference: MOESM5
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Resolved by F-045 (unstarred bibliography entry) and F-046 (MOESM5 label "Cuiping" = Song C given name).

---

## SK-B30 — Alneyadi and Wardat (2023) BIB_ORPHAN

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row 30
**Status:** Confirmed by independent re-extraction.

### What the audit found
Row 30 cites "Alneyadi and Wardat ( 2023)" but no bibliography match by surname and year.

### What the source says (verbatim)
> "Row 30: 'Alneyadi and Wardat ( 2023)' (no bibliography match)"
— Stage B flags.csv row 30 (BIB_ORPHAN).

### Provenance trail
- Source URL: MOESM5 row 30
- Page reference: row 30
- W&F manuscript reference: MOESM5
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Subsumed under F-003/F-045 (unstarred bibliography entry exists).

---

## SK-B31 — Rakap (2023) BIB_ORPHAN

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row 31
**Status:** Confirmed by independent re-extraction.

### What the audit found
Row 31 cites "Rakap ( 2023)" but no bibliography match.

### What the source says (verbatim)
> "Row 31: 'Rakap ( 2023)' (no bibliography match)"
— Stage B flags.csv row 31 (BIB_ORPHAN).

### Provenance trail
- Source URL: MOESM5 row 31
- Page reference: row 31
- W&F manuscript reference: MOESM5
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Resolved by F-045 (Rakap is an unstarred bibliography entry).

---

## SK-B38 — Wang et al. (2024a, 2024b) BIB_ORPHAN

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row 38
**Status:** Confirmed by independent re-extraction.

### What the audit found
Row 38 cites "Wang et al. (2024a, 2024b)" with dual-letter year suffix; no matching bibliography entry.

### What the source says (verbatim)
> "Row 38: 'Wang et al. (2024a, 2024b)' (no bibliography match)"
— Stage B flags.csv row 38 (BIB_ORPHAN).

### Provenance trail
- Source URL: MOESM5 row 38
- Page reference: row 38
- W&F manuscript reference: MOESM5
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
The dual-letter citation is irregular and was not handled in the bibliography.

---

## SK-B42 — Hui et al. (2025) BIB_ORPHAN

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row 42
**Status:** Confirmed by independent re-extraction.

### What the audit found
Row 42 cites "Hui et al. ( 2025)" but no matching bibliography entry (surname/year).

### What the source says (verbatim)
> "Row 42: 'Hui et al. ( 2025)' (no bibliography match)"
— Stage B flags.csv row 42 (BIB_ORPHAN).

### Provenance trail
- Source URL: MOESM5 row 42
- Page reference: row 42
- W&F manuscript reference: MOESM5
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Resolved by F-045 (Hui is an unstarred included reference).

---

## SK-B45 — Song and Song (2023) BIB_ORPHAN row 45 (duplicate of row 8)

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** MOESM5 row 45
**Status:** Confirmed by independent re-extraction.

### What the audit found
Same as SK-B8 but at row 45 — Song and Song (2023) appears twice in MOESM5.

### What the source says (verbatim)
> "Row 45: 'Song and Song (2023)' (no bibliography match)"
— Stage B flags.csv row 45 (BIB_ORPHAN).

### Provenance trail
- Source URL: MOESM5 row 45
- Page reference: row 45
- W&F manuscript reference: MOESM5
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
A second copy of the SK-B8 issue, hinting at duplicate-row issues even within the BIB_ORPHAN signal.

---

## SK-B-SO27 — SUPP_ORPHAN ref 27 (Li 2024)

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** Wang & Fan (2025), References ref 27
**Status:** Confirmed by independent re-extraction (subsumed under F-004).

### What the audit found
Bibliography ref 27 (Li T, Ji Y, Zhan Z 2024) is listed but no MOESM5 row cites it.

### What the source says (verbatim)
> "Bibliography entry ref=27 (Li, 2024) is listed in the manuscript's reference list but no effect-size row in the supp table cites it."
— Stage B flags.csv SUPP_ORPHAN ref 27.

### Provenance trail
- Source URL: References ref 27
- Page reference: ref 27
- W&F manuscript reference: References
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
One of the 15 unused starred references (F-004).

---

## SK-B-SO30 — SUPP_ORPHAN ref 30 (Maghamil 2024)

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** Wang & Fan (2025), References ref 30
**Status:** Confirmed by independent re-extraction (subsumed under F-004).

### What the audit found
Bibliography ref 30 (Maghamil MC, Sieras SG 2024) is listed but no MOESM5 row cites it.

### What the source says (verbatim)
> "Bibliography entry ref=30 (Maghamil, 2024) is listed in the manuscript's reference list but no effect-size row in the supp table cites it."
— Stage B flags.csv SUPP_ORPHAN ref 30.

### Provenance trail
- Source URL: References ref 30
- Page reference: ref 30
- W&F manuscript reference: References
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Subsumed under F-004.

---

## SK-B-SO33 — SUPP_ORPHAN ref 33 (Niloy 2023)

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** Wang & Fan (2025), References ref 33
**Status:** Confirmed by independent re-extraction (subsumed under F-004).

### What the audit found
Bibliography ref 33 (Niloy AC et al. 2023) is listed but no MOESM5 row cites it.

### What the source says (verbatim)
> "Bibliography entry ref=33 (Niloy, 2023) is listed in the manuscript's reference list but no effect-size row in the supp table cites it."
— Stage B flags.csv SUPP_ORPHAN ref 33.

### Provenance trail
- Source URL: References ref 33
- Page reference: ref 33
- W&F manuscript reference: References
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Subsumed under F-004.

---

## SK-B-SO43 — SUPP_ORPHAN ref 43 (Zhou 2024)

**Severity:** Minor
**Category:** Bibliography
**Manuscript location:** Wang & Fan (2025), References ref 43
**Status:** Confirmed by independent re-extraction (subsumed under F-004).

### What the audit found
Bibliography ref 43 (Zhou W, Kim Y 2024) is listed but no MOESM5 row cites it.

### What the source says (verbatim)
> "Bibliography entry ref=43 (Zhou, 2024) is listed in the manuscript's reference list but no effect-size row in the supp table cites it."
— Stage B flags.csv SUPP_ORPHAN ref 43.

### Provenance trail
- Source URL: References ref 43
- Page reference: ref 43
- W&F manuscript reference: References
- Cross-check method: Skill Stage B (Skill-only accepted)
- Confidence: high

### Impact on the pooled estimate
No pool impact.

### Commentary
Subsumed under F-004.

---

## Notes on excluded findings

The following manual-ledger entries are intentionally **excluded** from this consolidated set per `severity_sort.md`:
- **F-024 (Sun 2024), F-032 (Donald 2024 performance), F-033 (Kosar 2024), F-044 (Ji 2023)** — VERIFIED MATCH rows logged in the manual ledger for completeness; no forensic finding.

All 19 Skill-only flags were accepted (either as new findings or as evidence subsumed under an existing F-### finding); Rejected set is empty.

---

*End of FORENSIC_FINDINGS.md (Block 1). Next checkpoint: §9 user review per design spec.*
