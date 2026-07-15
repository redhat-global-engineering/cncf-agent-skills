# Scoring Rubric: Interview Report Quality Assessment

> This file defines the two scoring dimensions used in Phase 4 (Quality Assessment).
> Maintained separately for easy iteration and tuning.

---

## 1. Confidence Score (Objective — Computed from Metadata)

Measures how well-supported the report content is by source materials.

### Metrics

| Metric | Weight | How to Compute |
|--------|--------|----------------|
| Notes Coverage | 40% | % of questions that have Notes content (> 30 words) |
| Transcript Mapping Certainty | 30% | % of questions with confirmed (non-uncertain) transcript mapping |
| Flagged Items Penalty | 20% | Deduct points per `[NEEDS CLARIFICATION]` or `[MAPPING UNCERTAIN]` tag (−5 per tag, floor 0) |
| Source Agreement | 10% | % of questions where Notes and Transcript are consistent (no contradiction) |

### Formula

```
confidence_score = (notes_coverage × 0.4 + mapping_certainty × 0.3 + (100 - flag_penalty) × 0.2 + source_agreement × 0.1)
```

### Interpretation

| Score Range | Meaning | Suggested Action |
|-------------|---------|------------------|
| 90-100 | High confidence — sources are comprehensive | Proceed to Summary |
| 70-89 | Moderate — some gaps but usable | Review flagged items, optionally supplement |
| 50-69 | Low — significant gaps | Recommend user review and supplement before Summary |
| < 50 | Very low — report may be unreliable | Strongly recommend re-checking source materials |

---

## 2. Content Quality Score (LLM-Assessed per Question)

Measures the informational value and completeness of each answer section.

### Dimensions (per question)

| Dimension | Weight | Criteria |
|-----------|--------|----------|
| Information Density | 35% | Contains specific data points, metrics, numbers, named technologies, concrete examples |
| Specificity | 30% | Answers are specific to this adopter's experience (not generic statements) |
| Completeness | 25% | All parts of the question are addressed (multi-part questions fully answered) |
| Clarity | 10% | Well-structured, readable, no ambiguous pronouns or unclear references |

### Per-Question Scoring

Each question is scored 0-100 on each dimension. The question score is the weighted average.

### Overall Score

```
content_quality_score = average(all_question_scores)
```

### Interpretation

| Score Range | Meaning | Suggested Action |
|-------------|---------|------------------|
| 80-100 | High quality — rich, specific, complete answers | Ready for Summary generation |
| 60-79 | Adequate — usable but could be richer | Suggest enrichment for low-scoring Qs |
| 40-59 | Thin — answers lack substance | Recommend targeted rework |
| < 40 | Insufficient — major gaps | Rework or request additional source materials |

---

## 3. Display Format

Scores are presented to the user in terminal after Phase 3 completion:

```
═══ Quality Assessment ═══
Confidence Score:      XX/100  (Notes coverage: X%, Transcript mapping: X%, Flags: N)
Content Quality Score: XX/100  (Density: X%, Specificity: X%, Completeness: X%)

⚠ Questions needing attention:
  QNN: [reason] — [suggested action]
  QNN: [reason] — [suggested action]
═══════════════════════════
```

After Phase 5 (refinement), re-display with delta:
```
═══ Quality Assessment (Post-Refinement) ═══
Confidence Score:      XX/100  (△ +N)
Content Quality Score: XX/100  (△ +N)
═════════════════════════════════════════════
```

---

## 4. Thresholds for Workflow Progression

| Transition | Minimum Score | Override |
|------------|---------------|---------|
| Phase 4 → Phase 5 (Refinement) | No minimum (always enters refinement) | — |
| Phase 5 → Phase 6 (Summary) | Confidence ≥ 60 AND Quality ≥ 50 | User can override with explicit confirmation |

If scores are below threshold, display warning and ask user to confirm proceeding.
