# Finding F05 — Wrong comparator (ChatGPT vs another AI, not vs no-AI)

**Severity:** Critical (Major in the audit-ledger severity rubric; promoted to Critical for the public summary because the contrast itself is wrong for the pool's stated research question)
**Category:** Comparator + Bibliography
**Manuscript location:** Wang & Fan (2025), MOESM5 row #9; Table 3 (Learning performance)
**Status:** Confirmed by independent re-extraction (internal forensic pipeline, Stage B rows 46, 62; `BIB_ORPHAN`).

## What the audit found

Wang & Fan's stated research question concerns ChatGPT versus conventional (no-AI) instruction. The Ng (2024) study coded into the pool does not provide that contrast: it compares a **ChatGPT-enhanced chatbot (SRLbot)** against a **rule-based AI chatbot (Nemobot)** — AI vs AI, not AI vs no-AI control.

There is also a year mismatch: MOESM5 records the study as 2023; the published paper is 2024.

## What the source says (verbatim)

The bibliographic side:
> "Effect-size row 46 cites 'Ng et al. ( 2024)' but no entry with surname 'ng' and year '2024' appears in the manuscript's bibliography."
> — Internal-pipeline Stage B `BIB_ORPHAN` flag, row 46

The methodological side, from the primary:
> Ng 2024 compares a ChatGPT-enhanced chatbot (SRLbot) against a rule-based AI chatbot (Nemobot).
> — Ng D T K et al. (2024) *British Journal of Educational Technology* 55:1328–1353; primary PDF Methods (as quoted in manual ledger F-048)

## Provenance trail

- Source URL: primary PDF for Ng DTK et al. (2024) *BJET* 55:1328–1353
- Page reference: Methods (study-design section)
- W&F manuscript reference: MOESM5 row #9; Table 3 Learning performance
- Cross-check method: manual ledger F-048 + internal-pipeline Stage B (`BIB_ORPHAN` rows 46, 62)
- Confidence: high

## Impact on the pooled estimate

The effect is structural rather than purely numeric: the Ng row should not be in the pool at all under W&F's own inclusion criterion (ChatGPT vs no-AI). Removing it changes which research question the pool actually answers. The Learning Performance V0 → V5' Δg = −0.065 bundle is computed *with* the Ng row removed (V5' k = 40). See `audit/CALCULATION_LEDGER.md` row "V5_prime_LP".

## Commentary

"ChatGPT is better than a rule-based chatbot" is a different finding from "ChatGPT is better than no AI assistance." Pooling them as if they answered the same question is the kind of conflation Tuomi's published critique of this paper described as combining "incompatible and ill-defined outcomes." This is the class of error the eventual three-level random-effects extension of this re-analysis will quantify rather than only flag.
