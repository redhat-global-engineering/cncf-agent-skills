# Test Prompts

Prompts used to test the `toc-adopter-interview-report` skill against the data in this directory.

---

## Test 1: Generate Report

> Activate skill: `toc-adopter-interview-report`
>
> Process the adopter interview materials in `comparison-test/test_input/`:
> - Meeting notes: `1_Adopter_Interview_-_CompanyA-meeting-notes.md`
> - Transcript: `1_Adopter_Interview_-_CompanyA_RAW_Caption_ZH.txt`
>
> Project: ProjectD  
> Adopter: CompanyA  
> Interviewee: PersonA  
> Reviewer: ReviewerA  
>
> Use the built-in question template. The adopter prefers to remain anonymous.  
> Skip human refinement (Phase 5) — auto-accept the generated report as-is.  
> Output working directory: `comparison-test/output_generated/`

---

## Test 2: Score Generated Report

> Read `references/scoring-rubric.md`.
>
> Score the following report:
> `comparison-test/output_generated/projectd-companya-interview-report.md`
>
> Source materials for verification:
> - `comparison-test/test_input/1_Adopter_Interview_-_CompanyA-meeting-notes.md`
> - `comparison-test/test_input/1_Adopter_Interview_-_CompanyA_RAW_Caption_ZH.txt`
>
> Output the scoring result to `comparison-test/output_generated/score-generated.md`.

---

## Test 3: Score Baseline Report (Clean Context)

> ⚠️ This must run in a **separate, clean context** with no prior knowledge of Test 1 or Test 2 outputs.
>
> Read `references/scoring-rubric.md`.
>
> Score the following report:
> `comparison-test/output_baseline/1_Adopter_Interview_-_CompanyA_final.md`
>
> Source materials for verification:
> - `comparison-test/test_input/1_Adopter_Interview_-_CompanyA-meeting-notes.md`
> - `comparison-test/test_input/1_Adopter_Interview_-_CompanyA_RAW_Caption_ZH.txt`
>
> Output the scoring result to `comparison-test/output_generated/score-baseline.md`.

---

## Expected Results

| Metric | Generated | Baseline |
|--------|-----------|----------|
| Confidence Score | 98/100 | 100/100 |
| Content Quality Score | 87.2/100 | 85.0/100 |

The generated report slightly outperforms the manually-produced baseline on Content Quality (+2.2) due to more thorough Transcript extraction, while the baseline has perfect Confidence due to human curation.
