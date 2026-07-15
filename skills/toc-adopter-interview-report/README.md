# toc-adopter-interview-report

This skill helps a TOC reviewer turn adopter interview materials into two working outputs:

- an interview report organized by question
- a short summary that can be reused in later due-diligence writeups

It is meant for the basic coordination and write-up work around an adopter interview: sorting notes, aligning transcript content to questions, merging overlapping sources, applying anonymization rules, and producing a structured draft.

## What this skill is for

Use this skill when you already have the interview materials and want help turning them into a consistent written record.

Typical input:

- interview notes (`.docx` or `.md`)
- transcript or captions (`.docx`, `.doc`, `.md`, or `.txt`)
- optionally, a custom question template

Typical output:

- `{project}-{adopter}-interview-report.md`
- `{project}-{adopter}-summary.md`

## What this skill is not for

This skill does not replace the TOC reviewer's professional evaluation and assessment.

In particular:

- it does not decide whether the project is mature enough
- it does not judge community health, adoption quality, or graduation readiness
- it does not replace the interview itself
- it does not turn weak source material into strong evidence

The skill only helps with the logistical part of the work. The professional assessment still belongs to the TOC member running the interview and writing up the result.

If the source material is incomplete or ambiguous, the output should be treated as a draft to review, not as a final assessment.

## How it works

The workflow in `SKILL.md` is organized into phases:

1. validate inputs and resolve the question template
2. convert materials into a consistent markdown form
3. align notes and transcript content to numbered questions
4. draft the interview report
5. show confidence / quality signals for review
6. generate the final summary

The skill also keeps a `progress.yaml` in the working directory so a half-finished session can be resumed later.

## Usage notes

- Notes are the primary source. If notes and transcript disagree, notes win.
- Transcript content is used to fill gaps, not to silently override notes.
- Final output is in English, even if the inputs are other language or mixed-language.
- Company names and person names are anonymized by default unless attribution is explicitly intended.
- Open-source project names should be kept as-is.
- When the mapping is uncertain, the skill should mark that uncertainty instead of guessing.

## Working directory

Default working directory:

`./adopter-interviews/{project}/{adopter-name}/`

Files generated during the process may include:

- `question-template-numbered.md`
- `notes-aligned.md`
- `transcript-cleaned.md`
- `transcript-structured.md`
- `{project}-{adopter}-interview-report.md`
- `{project}-{adopter}-summary.md`
- `progress.yaml`

## Limitations

- Text inputs only; it does not process audio or video directly.
- One adopter per run.
- It does not fetch documents from Google Docs, Zoom, or other external systems.
- Transcript-to-question mapping is still heuristic and may need manual correction.
- The report produced here is a standalone artifact; it is not automatically merged into `cncf-project-dd`.

## Files in this directory

```text
toc-adopter-interview-report/
├── README.md
├── SKILL.md
├── spec.md
├── references/
├── templates/
└── comparison-test/
```

- `SKILL.md`: executable skill definition
- `spec.md`: design and requirements notes
- `references/`: question template, scoring rubric, and example outputs
- `templates/`: output templates
- `comparison-test/`: sample inputs and comparison outputs
