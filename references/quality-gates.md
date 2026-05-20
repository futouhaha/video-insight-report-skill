# Quality Gates

Run these checks before final packaging.

## Source confirmation gate

- Correct video/source confirmed with title, platform ID, publisher, date, duration, and completeness.
- Event date and video publish date are not confused.
- Old source / repost / partial clip risks are explicitly handled.
- If source is uncertain, user confirmation was obtained before deep analysis.

## Content coverage gate

For speech-heavy or long videos:

- Subtitle availability checked and recorded in `subtitle_check.md`.
- If ASR was used, transcription followed segmented low-memory workflow or a justified exception.
- `transcript_coverage.md` exists.
- Raw chunks are preserved when chunked ASR was used.
- Failed/low-confidence intervals are mapped.
- Hard facts with weak ASR confidence are marked for verification.

## Material sufficiency gate

- Material map is available for non-trivial tasks.
- Complete video/replay located or gaps clearly stated.
- Key frames/screenshots exist for major visual claims.
- OCR or manual screen reading exists for important price/configuration/parameter screens.
- Official and third-party sources are distinguished.
- User-provided materials are stored and indexed when used.

## Evidence gate

- Evidence table exists for major claims.
- Key claims have timestamps or source references.
- Strong claims have transcript/subtitle/OCR/source anchors.
- Images are placed near relevant analysis.
- Captions explain the conclusion each image supports.
- Unknowns are marked in evidence/appendix, not hidden.

## Structure / goal-fit gate

- Report structure matches user purpose and intended audience.
- Structure reflects the video’s actual narrative type: timeline, product-point loop, interview, topic discussion, data/trend, etc.
- Report is not a transcript dump.
- Report is not unsupported opinion.
- It combines facts + structure extraction + analyst judgment.

Goal-specific checks:

| Goal | Check |
|---|---|
| Product launch | product points, versions, prices, configurations, scenarios, proof, market/communication judgment |
| Tech/interview | key viewpoints, concepts, evidence, trends, tensions, implications |
| Finance/industry | data, assumptions, logic chain, risks, conclusion boundaries |
| Content adaptation | hooks, conflicts, stories, reusable angles, quotes/material |
| Internal/external report | clear conclusion, evidence support, action implications, polished structure |

## Writing gate

- The main body is readable and purposeful.
- Strengths and weaknesses are specific, not generic.
- Official facts, inferred judgments, and uncertain claims are not blurred.
- For external-facing reports, internal process caveats are moved to appendix/source notes.
- Avoid awkward internal labels such as “management report perspective”, “credibility caveat”, “needs improvement”, or raw version labels in the title.

## Packaging gate

- Markdown source saved.
- HTML/DOCX/PDF paths are under deliverables.
- Open or inspect at least one rendered output.
- Check images are visible and not broken.
- DOCX media count roughly matches expected image count when possible.
- PDF does not show OpenClaw paths, generation timestamps, URLs, or internal filenames in page headers/footers.
- Formal report title does not include internal versions like `v1`, `v2`, or `verified`; keep those in filenames only.
- If a format cannot be generated, state the exact blocker.
