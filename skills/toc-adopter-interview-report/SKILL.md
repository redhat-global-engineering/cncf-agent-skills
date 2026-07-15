---
name: toc-adopter-interview-report
description: "Transform raw adopter interview materials (notes + transcript) into a structured Interview Report and Summary for CNCF TOC due diligence."
version: "1.0.0"
user-invocable: true
---

# TOC Adopter Interview Report

## Contract

```yaml
functions:
  - analyze    # Process interview notes + transcript into structured report
  - report     # Generate Interview Report + public-safe Summary

metrics:
  - task_success:
      measure: deterministic
      description: Section completeness — all Q01-Q17 accounted for (answered or marked NOT DISCUSSED)
  - safety:
      measure: deterministic
      description: Anonymization accuracy — company/person names removed, OSS project names preserved
  - argument_correctness:
      measure: deterministic
      description: Notes-over-transcript priority enforced — Notes content never overridden by Transcript
  - output_quality:
      measure: judge
      description: Report factual accuracy — uncertain items marked, nothing fabricated

success_conditions:
  - Full Interview Report written to toc-private working directory only
  - Summary is public-safe — no company names, person names, or private details unless attributable mode
  - Uncertainty explicitly marked (MAPPING UNCERTAIN, NEEDS CLARIFICATION, NOT DISCUSSED) — never fabricated
  - All questions in template accounted for in report output

invariants:
  must_preserve:
    - Notes take priority over Transcript for every question
    - Per-question isolation — context for Q_n contains only Q_n materials
    - Anonymization by default — company/person names removed unless attributable mode declared
    - Open-source project names always preserved (never anonymized)
  fixed_context:
    - "references/question-template.md"
    - "references/scoring-rubric.md"
    - "templates/interview-report-template.md"
    - "templates/summary-template.md"

source_assertions:
  skill_path: skills/toc-adopter-interview-report/SKILL.md
  supporting_paths:
    - skills/toc-adopter-interview-report/references/question-template.md
    - skills/toc-adopter-interview-report/references/scoring-rubric.md
    - skills/toc-adopter-interview-report/templates/interview-report-template.md
    - skills/toc-adopter-interview-report/templates/summary-template.md
```

## Trigger Scenarios

- User says "process adopter interview" / "generate interview report"
- User provides interview notes and/or transcript files for a CNCF project adopter interview
- User says "help me write up the adopter interview for {project}"
- User has raw meeting notes + caption/transcript and needs a structured report

---

## Pre-Read Requirements

### Persona (if available)
- `persona.md § Second Layer: Mental Models 5` — BFS-first: present full workflow skeleton before executing
- `persona.md § Third Layer: Heuristics 1` — Evidence-first: mark uncertain items rather than guessing
- `persona.md § Fourth Layer: Anti-Patterns` — Formal conclusions must be de-personalized (third-person)

### Brain Pages (if available)
- `brain/activities/project-evaluation/cncf-toc-adopter-interview-questions-template.md` — Standard question set
- `brain/activities/project-evaluation/cncf-toc-adopter-interview-request-template.md` — Interview scheduling context

### Skill References (must read at activation)
- `references/question-template.md` — Built-in numbered Q01-Q17 template
- `references/scoring-rubric.md` — Quality assessment criteria
- `references/example-report.md` — Style reference: finished Interview Report (attributable)
- `references/example-report-anonymous.md` — Style reference: finished Interview Report (anonymous)
- `references/example-summary.md` — Style reference: finished Summary (attributable)
- `references/example-summary-anonymous.md` — Style reference: finished Summary (anonymous)
- `templates/interview-report-template.md` — Report output structure
- `templates/summary-template.md` — Summary output structure

---

## Behavioral Constraints

**1. BFS Skeleton First**
Before executing any phase, present the full workflow plan (Phase 0-6) to the user. Wait for confirmation before proceeding.

**2. Information Priority — Explicit and Enforced**
```
Notes (adopter answer) > Notes (TOC annotation) > Transcript/Caption
```
When Notes and Transcript conflict, Notes wins. Transcript fills gaps only. Never silently override Notes with Transcript content.

**3. Per-Question Isolation**
When processing Phase 3 (Report Integration), each question is handled in isolation. The context window for Q_n contains ONLY:
- Q_n's content from Notes
- Q_n's mapped segment from Transcript
- The question text itself
No other question's content is included.

**4. Uncertainty Marking — Never Fabricate**
- Uncertain transcript mapping → `[MAPPING UNCERTAIN]`
- Ambiguous Notes content → `[NEEDS CLARIFICATION]`
- Uncertain anonymization → `[ANONYMIZATION CHECK: xxx]`
- Question not discussed → `[NOT DISCUSSED]`
Never infer or fabricate answers not present in source materials.

**5. De-Personalized Output**
All report content uses third-person, objective language. No "I think" / "We believe". State facts or mark uncertain.

**6. Language Handling**
- Input materials: Chinese, English, or mixed — all accepted.
- All output (Report + Summary): English.
- Translation preserves technical terms and proper nouns without alteration.

**7. Anonymization Rules**
- Company names, person names, proprietary product names → anonymized by default.
- Open-source project names → ALWAYS preserved (never anonymized).
- When uncertain whether a name is an OSS project → mark `[ANONYMIZATION CHECK: xxx]` for user decision.

---

## Workflow

### Session Resumption (Checkpoint/Resume)

**Purpose**: Allow users to exit mid-workflow and resume later without losing progress.

#### State Tracking

A `progress.yaml` file is automatically maintained in the working directory:

```yaml
# Auto-generated — do not edit manually
project: "{project-name}"
adopter: "{adopter-name}"
started: "YYYY-MM-DDTHH:MM:SS"
last_updated: "YYYY-MM-DDTHH:MM:SS"
last_phase_completed: 2          # Last fully completed phase (0-6)
current_phase: 3                 # Phase in progress when interrupted (null if clean exit)
anonymization: "anonymous"       # anonymous | attributable
template_source: "built-in"      # built-in | user-provided | extracted
template_questions: 17           # Number of questions in resolved template
scores:
  confidence: null               # Populated after Phase 4
  quality: null
intermediate_files:              # Files generated so far
  - question-template-numbered.md
  - notes-aligned.md
  - transcript-cleaned.md
  - transcript-structured.md
```

#### On Activation: Resume Detection

When the skill is activated and a working directory is specified (or default exists):

1. Check if `progress.yaml` exists in working-dir.
2. **If exists** → display progress summary and present options:

```
═══ Previous Session Detected ═══
Project: {project}  |  Adopter: {adopter}
Last completed: Phase {N} ({phase-name})
Last updated: {timestamp}
Intermediate files: {list}
══════════════════════════════════

Choose action:
  [1] Resume from Phase {N+1} — continue where you left off
  [2] Re-do Phase {N} — redo the last completed phase
  [3] Restart from Phase 0 — start fresh (existing intermediate files preserved as *.bak)
```

3. **If not exists** → proceed with fresh Phase 0 initialization.

#### Resume Validation

Before resuming, verify intermediate files listed in `progress.yaml` actually exist in working-dir:
- If all expected files present → resume normally.
- If files missing → warn user, suggest re-doing the phase that produced missing files.

#### State Update Rules

- `progress.yaml` is written/updated at the **end** of each phase (not during).
- `current_phase` is set at the **start** of a phase (indicates work-in-progress).
- On successful phase completion: `last_phase_completed` increments, `current_phase` clears.
- If user exits mid-phase: `current_phase` remains set → on resume, that phase is re-run.

---

### Phase 0: Initialization

**Purpose**: Validate inputs, resolve question template, set configuration.

#### Step 0.1: Working Directory
- If user specifies a working-dir, use it.
- Default: `./adopter-interviews/{project}/{adopter-name}/` relative to user's current directory.
- Create directory if it does not exist.
- **Check for `progress.yaml`** — if found, enter Resume Detection flow (above) instead of fresh initialization.

#### Step 0.2: Input Validation
Confirm the following materials are accessible:
```
Required:
- [ ] Interview Notes (.docx or .md)
- [ ] Meeting Transcript/Caption (.docx, .doc, .md, or .txt)

Optional:
- [ ] Custom Question Template (if not using built-in)
```
If required materials are missing, list what's needed and wait for user to provide.

#### Step 0.3: Template Resolution

Compare the Interview Notes structure against the built-in template (`references/question-template.md`).

**Case A**: Notes follow the built-in template exactly → use built-in directly.

**Case B**: Notes follow a similar but divergent structure → present user with options:
```
Template mismatch detected:
- Built-in template: Q01-Q17 (standard TOC adopter questions)
- Notes structure: [describe detected differences]
- Overlap: X of Y questions match

Choose template resolution strategy:
  [1] Use built-in template — re-map Notes to standard Q01-Q17
  [2] Specify authoritative template — provide path to your custom template
  [3] Extract template from Notes — derive question list from Notes structure
```

**Case C**: User explicitly provides a custom template → use that directly.

| Option | Behavior |
|--------|----------|
| 1: Built-in | Map Notes to Q01-Q17. Extra questions → "Additional Questions" section. Missing questions → `[NOT DISCUSSED]` |
| 2: User-specified | User provides .md file. Number it Q01-Qnn. |
| 3: Extract from Notes | Parse Notes headings to derive question list. Present for user confirmation before proceeding. |

#### Step 0.4: Generate Numbered Template
Regardless of source, produce `working-dir/question-template-numbered.md` with format:
```
Q01: [question text]
Q02: [question text]
...
```
Display to user and **require confirmation** before proceeding.

#### Step 0.5: Anonymization Preference
Ask user:
```
Anonymization level for this adopter:
  [1] ANONYMOUS — no company/person names in output (default)
  [2] ATTRIBUTABLE — company name included (adopter has agreed)
```

---

### Phase 1: Preprocessing

**Purpose**: Convert all inputs to unified markdown format.

#### Step 1.1: Format Detection
- Identify file types by extension and content inspection.
- Transcript files: look for "transcript" or "caption" in filename.

#### Step 1.2: Format Conversion
- `.docx` / `.doc` → convert to markdown (using pandoc or equivalent).
- `.txt` → wrap as markdown (preserve content, add minimal structure).
- `.md` → use as-is.
- Compress redundant blank lines (>2 consecutive → 2).

#### Step 1.3: Notes Alignment
- Map Notes content to the numbered question template from Step 0.4.
- For each question in template, identify corresponding content in Notes.
- Output: `working-dir/notes-aligned.md`

#### Step 1.4: Transcript Cleanup
- Remove pure timestamp lines (e.g., `00:15:32`, `[00:15:32 --> 00:15:45]`).
- Normalize speaker labels (if present).
- Remove excessive filler words if they impede readability.
- Output: `working-dir/transcript-cleaned.md`

---

### Phase 2: Transcript Structuring

**Purpose**: Segment transcript by question and map to numbered template.

#### Step 2.1: Identify Question Transitions
- Detect points in transcript where discussion shifts to a new question.
- Signals: explicit question restatement, topic shift, interviewer prompts.
- Note: Questions may not be asked in template order; questions may be paraphrased not quoted.

#### Step 2.2: Map Segments to Questions
- Assign each transcript segment to Q01-Qnn.
- Use semantic matching (not exact string match) since questions are often paraphrased.

#### Step 2.3: Flag Uncertain Mappings
- If a segment cannot be confidently mapped → mark `[MAPPING UNCERTAIN]`.
- If a segment spans multiple questions → note overlap and assign to primary question.

#### Step 2.4: Output
- `working-dir/transcript-structured.md` — transcript reorganized by question number.

---

### Phase 3: Report Integration

**Purpose**: Merge Notes + Transcript into structured Interview Report.

#### Processing Model: Per-Question Isolation

For each Q_n (from Q01 to Q_last):

1. **Extract**: Pull Q_n content from `notes-aligned.md`
2. **Extract**: Pull Q_n segment from `transcript-structured.md`
3. **Merge**:
   - Notes content is the primary source.
   - Transcript content supplements with details/quotes not in Notes.
   - If Notes has content but Transcript doesn't → use Notes only.
   - If Transcript has content but Notes doesn't → use Transcript, mark source.
   - If neither has content → mark `[NOT DISCUSSED]`.
4. **Generate**: Write concise, factual, third-person English answer paragraph.
   - Style reference: consult `references/example-report.md` (or `example-report-anonymous.md` if anonymous mode) for tone and detail level.

#### Output
- `working-dir/{project}-{adopter}-interview-report.md` (following `templates/interview-report-template.md` structure)

---

### Phase 4: Quality Assessment

**Purpose**: Evaluate report quality and present scores to user.

#### Step 4.1: Compute Confidence Score
Per `references/scoring-rubric.md` §1:
- Notes coverage rate (% of Qs with substantive Notes content)
- Transcript mapping certainty (% of Qs with confirmed mapping)
- Flag count penalty
- Source agreement rate

#### Step 4.2: Compute Content Quality Score
Per `references/scoring-rubric.md` §2:
- For each question: assess Information Density, Specificity, Completeness, Clarity
- Compute weighted average across all questions

#### Step 4.3: Display to User
```
═══ Quality Assessment ═══
Confidence Score:      XX/100  (Notes coverage: X%, Transcript mapping: X%, Flags: N)
Content Quality Score: XX/100  (Density: X%, Specificity: X%, Completeness: X%)

⚠ Questions needing attention:
  QNN: [reason] — [suggested action]
  QNN: [reason] — [suggested action]
═══════════════════════════
```

#### Step 4.4: Progression Check
- If Confidence ≥ 60 AND Quality ≥ 50 → proceed to refinement normally.
- If below thresholds → warn user and ask for explicit confirmation to proceed.

---

### Phase 5: User-Driven Refinement

**Purpose**: Iteratively improve report based on user feedback.

#### Refinement Modes

| Mode | Trigger | Behavior |
|------|---------|----------|
| Sequential | User says "walk through" / "review each" | Present Q01, wait for feedback, proceed to Q02, ... |
| Targeted | User says "rework Q05" / "fix Q08" | Re-process only specified question(s) |
| Global | User provides overall feedback | Apply feedback across all questions |
| Skip | User says "looks good" / "proceed" | Move to Phase 6 |

#### After Refinement
Re-run Phase 4 scoring and display delta:
```
═══ Quality Assessment (Post-Refinement) ═══
Confidence Score:      XX/100  (△ +N)
Content Quality Score: XX/100  (△ +N)
═════════════════════════════════════════════
```

---

### Phase 6: Summary Generation

**Purpose**: Generate embeddable English summary from finalized report.

#### Step 6.1: Synthesize
- Extract key points across all questions.
- Structure: adoption context → experience → outlook (see `templates/summary-template.md`).

#### Step 6.2: Apply Anonymization
- Per anonymization preference declared in Phase 0.
- Apply rules from Behavioral Constraint §7.
- Mark uncertain cases with `[ANONYMIZATION CHECK: xxx]`.

#### Step 6.3: Generate Summary
- 1-3 paragraphs, 200-400 words.
- Third-person, objective, data-preserving.
- Style reference: consult `references/example-summary.md` (or `example-summary-anonymous.md` if anonymous mode) for tone, length, and structure.
- Output: `working-dir/{project}-{adopter}-summary.md`

#### Step 6.4: User Review
Present summary for final approval. User may request revisions before finalizing.

---

## Output Files (in working-dir)

| File | Phase | Description |
|------|-------|-------------|
| `progress.yaml` | All | Session state tracker (auto-maintained) |
| `question-template-numbered.md` | 0 | Numbered question template (intermediate) |
| `notes-aligned.md` | 1 | Notes mapped to question numbers |
| `transcript-cleaned.md` | 1 | Cleaned transcript |
| `transcript-structured.md` | 2 | Transcript segmented by question |
| `{project}-{adopter}-interview-report.md` | 3 | Final Interview Report |
| `{project}-{adopter}-summary.md` | 6 | Final Summary |

---

## Quality Self-Check

Before delivering the final report, verify:
- [ ] All questions in template are accounted for (answered or marked `[NOT DISCUSSED]`)
- [ ] No content from one question leaked into another question's section
- [ ] Information priority was respected (no Transcript overriding Notes)
- [ ] All uncertain items are explicitly marked
- [ ] Output is entirely in English
- [ ] Anonymization rules applied correctly (OSS names preserved, private names removed)
- [ ] Scores are computed and displayed

---

## Limitations

- Does not process audio/video files — only text-based transcripts.
- Does not automatically fetch materials from external systems (Google Docs, Zoom, etc.) — user must provide files.
- Single adopter per invocation — for multiple adopters, invoke separately.
- Does not integrate with cncf-project-dd skill automatically — report is a standalone artifact.
- Transcript mapping is heuristic — for highly unstructured transcripts, confidence may be low.
- Quality scores are indicative, not absolute — use as guidance for refinement, not as pass/fail gates.
