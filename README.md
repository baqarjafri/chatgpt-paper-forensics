# Forensic Audit of Wang & Fan (2025)

> A re-audit of *"The effect of ChatGPT on students' learning performance, learning perception, and higher-order thinking: insights from a meta-analysis"* — the Nature-family meta-analysis cited at the 2025 White House AI Education Summit, retracted April 2026.

## What this repo is

Three things, layered for different readers:

1. **A 60-second case file.** Five top findings, the corrected pooled estimates, and the headline result. Start at [`findings/`](./findings).
2. **A full forensic ledger.** Every finding the audit produced, every number with six-field provenance, every one of Wang & Fan's 51 declared studies with its inclusion status. In [`audit/`](./audit).
3. **A reproducible re-analysis.** Code + data that regenerates every pooled estimate, CI, and prediction interval from source. One Python call. See [`code/REPRODUCIBILITY.md`](./code/REPRODUCIBILITY.md).

## Headline result

After applying the documented forensic findings, the meta-analysis's pooled effect on **higher-order thinking** no longer crosses statistical significance.

| Outcome | Wang & Fan published | V5' corrected | Verdict |
|---|---|---|---|
| Learning performance | g = +0.867 | g = +0.759 [+0.556, +0.962] | Direction holds (~12% smaller) |
| Learning perception | g = +0.456 | g = +0.386 [+0.179, +0.592] | Direction holds (~15% smaller) |
| Higher-order thinking | g = +0.457 | **g = +0.309 [−0.021, +0.640]** | **CI now crosses zero** |

Same 51 studies they cited. We audited the 43 we could verify. Nothing added, nothing removed.

## The five finding classes (full detail in `findings/`)

1. [Internal arithmetic mismatch](./findings/F01_table_arithmetic.md) — Table 4 claims 44 effects; Table 3 contains 42.
2. [Sample-size inflation](./findings/F02_sample_inflation.md) — Multiple studies coded with inflated sample sizes (largest: An 2025 at 267%).
3. [Effect-direction reversals](./findings/F03_sign_reversals.md) — Three studies coded with positive effects whose primary papers state ChatGPT *reduced* the outcome.
4. [Preprint-published duplicate](./findings/F04_preprint_published_duplicate.md) — The same study appears twice (preprint version + published version).
5. [Comparator mismatch](./findings/F05_comparator_mismatch.md) — A study coded as a no-AI control comparison actually tested ChatGPT against another AI tool.

## What this is not

- **Not a "ChatGPT doesn't work" claim.** The substantive question is still open.
- **Not a claim that the authors acted in bad faith.** The audit reports documented errors; intent is for them to address.
- **Not a replacement for peer review.** It's evidence that the publishing system's verification cost has grown faster than reviewer time budgets can absorb.

## How to navigate

| You want to … | Read this |
|---|---|
| Get the 60-second take | This README, then the headline table above |
| See the evidence for one specific finding | A file in [`findings/`](./findings) |
| Read every finding the audit produced | [`audit/FORENSIC_FINDINGS.md`](./audit/FORENSIC_FINDINGS.md) |
| Verify a specific number | [`audit/CALCULATION_LEDGER.md`](./audit/CALCULATION_LEDGER.md) |
| Re-run the pooled estimates | [`code/REPRODUCIBILITY.md`](./code/REPRODUCIBILITY.md) |
| See which studies were included / excluded and why | [`audit/COVERAGE.md`](./audit/COVERAGE.md) |
| See the per-study extraction trace | [`audit/traces/`](./audit/traces) |

## Citing

If you cite this work, please reference the GitHub repository URL. A peer-reviewed methods paper is in preparation; once available, that citation will be preferred.

## Licence

- Code (in `code/` and `infographic/build.py`): **Apache-2.0**. See [`LICENSE-CODE`](./LICENSE-CODE).
- Everything else (writing, findings, audit ledger, README, carousel HTML): **CC BY 4.0**. See [`LICENSE-WRITING`](./LICENSE-WRITING).
- Excerpts from the retracted paper and from primary research papers are short quotations under fair-dealing / fair-use. See [`LICENSE`](./LICENSE).

## Maintainer

Baqar Jafri — University of Stirling. Open an Issue for substantive questions; substantive correspondence preferred over DM.
