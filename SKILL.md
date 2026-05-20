---
name: video-insight-report
description: Create evidence-backed visual insight reports from online videos, launch events, product demos, interviews, podcasts, industry talks, or competitor/event videos. Use whenever the user wants to analyze/watch a video or livestream/replay, extract screenshots/frames, transcribe or use subtitles, verify product/technical/price claims, build a project folder with sources/evidence, and deliver a structured Markdown/HTML/Word/PDF report with images embedded in the relevant sections.
---

# Video Insight Report

Turn a video, livestream, replay, interview, podcast, or competitor/event recording into a reusable, evidence-backed 图文洞察报告.

The skill has two jobs:

1. **Get the content right**: confirm the source, preserve the video/audio/frames, obtain complete speech content via subtitles or transcription, OCR important visuals, and verify hard claims.
2. **Shape the report right**: choose a structure that fits the user’s purpose, audience, and the video’s actual narrative pattern instead of forcing every video into one template.

## Core rule

This skill is for detailed, evidence-backed video reports — not generic quick video summaries.

Do not downgrade to a quick-summary mode just because the video is short. A 10–20 minute video can still deserve a detailed report if the user asks to analyze it. Only skip the report workflow when the user explicitly asks for a quick/lightweight summary, says no report is needed, or asks for a simple gist.

Do not treat the final report as a one-shot summary. Treat the work as a project:

1. Confirm the source before deep work.
2. Confirm or ask the report audience and purpose.
3. Build a project spine.
4. Acquire complete usable content: video, subtitles/transcript, frames, OCR, official/secondary verification.
5. Show a user-friendly material map before final writing for non-trivial tasks.
6. Diagnose the report structure from user purpose + video structure + available evidence.
7. Build an evidence table before final writing.
8. Package Markdown/HTML/DOCX/PDF only after the core report is coherent.

## When to create a project

For any non-trivial video analysis, create `projects/<topic>/` by default and follow `references/project-structure.md`.

Default to a project when the task involves any of:

- long video / livestream / replay
- product launch, car launch, event, interview, podcast, competitor or strategy video
- multiple sources or official verification
- screenshots/keyframes/transcription/OCR
- evidence table
- DOCX/PDF/HTML delivery

Only skip the project spine when the user clearly asks for a quick lightweight look or explicitly says they do not need a report.

## Workflow

### 1) Source confirmation gate

Before deep analysis, confirm the analysis target. Read `references/interaction-gates.md`.

Create a short source confirmation card with:

- title
- platform and ID/BV/video URL
- publisher/account
- publish time
- event date if relevant
- duration
- completeness: full replay / partial clip / live-only / uncertain
- source risks: old source, wrong year, repost, clip, highlight, title mismatch

If the user gave an explicit source and metadata matches, proceed after a brief confirmation. If the date, event, or completeness is uncertain, pause and ask the user to confirm before extracting frames or writing analysis.

### 2) Confirm report audience and purpose

After source confirmation, do not infer that a short video should become a quick summary. Read `references/interaction-gates.md` and ask or inherit the report audience and purpose before choosing the report structure.

If the user has not already made the goal clear, ask at most two questions:

1. Who is this report mainly for?
2. What should this report help them do?

Use the answers to decide the material depth, evidence requirements, and final report structure. If the user explicitly asks for a quick summary/no-report output, handle it lightly and make clear that it is outside the default detailed-report workflow.

### 3) Classify source status and video mode

Classify source status before choosing analysis depth. Read `references/source-mode-rules.md` when the source is live, partial, mixed, or uncertain.

Source modes:

- **live-only**: livestream is ongoing or only live access exists.
- **replay-full**: complete replay/video file is available.
- **replay-partial**: only clips/highlights/partial replay are available.
- **mixed**: live captures + replay + official clips/articles + external sources.
- **transcript-only**: transcript/subtitles exist but video frames are unavailable.

Then classify the broad video mode:

- **launch**: product launch, car launch, press conference, livestream replay.
- **long-video**: interview, podcast, lecture, explainer, long discussion.
- **competitor / industry / strategy**: competitor launch, industry event, CEO speech, market/strategy reveal.

Do not let this broad mode force the final report template. Final structure is selected later after narrative diagnosis.

### 4) Build project spine

Follow `references/project-structure.md`.

Minimum directories:

```text
00_sources/      original video/audio, URLs, official pages, metadata
01_frames/       extracted screenshots/contact sheets/key frames
02_transcript/   subtitles, transcription chunks, OCR, timeline notes
03_evidence/     evidence table mapping claims to frames/sources
04_analysis/     outlines, rough analysis, reusable observations
05_report/       working Markdown report
deliverables/    final PDF/DOCX/HTML/MD
```

Keep `README.md` updated with status, source list, blockers, and next steps.

### 5) Acquire complete content before strong analysis

Read `references/understanding-pipeline.md` and `references/transcription-sop.md`.

For long or speech-heavy videos, complete speech content is a core evidence layer, not an optional decoration.

Default priority:

1. Use downloadable official/platform subtitles if available.
2. If no downloadable subtitles and speech matters, extract audio and transcribe in low-memory segmented mode.
3. Extract clean frames/contact sheets from the video stream.
4. OCR big-screen text, prices, parameters, certifications, charts, and important slides.
5. Verify hard claims against official pages, launch slides, configuration tables, or credible reports.
6. Align transcript/subtitle segments, OCR, frames, and timestamps before making strong claims.

Long-video transcription rules in brief:

- Check subtitles first and write `02_transcript/subtitle_check.md`.
- Do not transcribe a long audio file in one full Whisper/ASR process.
- Use 5–8 minute chunks with 10–15 second overlap.
- Run one chunk at a time; no parallel ASR by default.
- Keep raw chunks unchanged.
- Generate `transcript_merged_raw.md`, `transcript_clean.md`, `transcript_coverage.md`, and `transcription_qc.md`.
- Use coverage and QC results to decide whether the material is ready for evidence-table/report work.

### 6) Material map card

For non-trivial tasks, after source confirmation and before final writing, show a user-friendly material map. Read `references/interaction-gates.md`.

The material map tells the user what evidence sources are available and whether anything should be supplemented. It should not expose unnecessary implementation details like APIs or command names.

Include rows such as:

- complete video
- subtitles/transcript
- keyframes
- screen text/OCR
- official information
- external reports
- user-provided materials

If the user provides more materials later, add them to the project and update the source index/evidence table.

### 7) Report structure diagnosis gate

Before final report writing, diagnose the report structure. Read `references/report-modes.md` and `references/interaction-gates.md`.

After reviewing initial transcript/frames/materials, propose:

- what the video is broadly about
- what form it actually takes: timeline launch, product-point loop, interview, themed discussion, data/trend analysis, etc.
- recommended report structure
- 1–2 alternatives if useful

Wait for confirmation when the report is substantial or when the structure choice materially affects the output.

### 8) Extract visual evidence

Read `references/frame-capture-rules.md` before producing final report images.

- Prefer direct video-file frame extraction for final images.
- If using browser capture, prefer fullscreen/player-element screenshots over full-page screenshots.
- Avoid final-report images that include comments, recommendation feeds, browser chrome, player UI, or unrelated page elements.
- Save key screenshots under `01_frames/` or `assets/` with descriptive names.
- For launch/product videos, capture product-point screens, price/configuration screens, proof screens, certifications, tests, comparison charts, and summary slides.

### 9) Build evidence table before final writing

Use `templates/evidence-table.md`. Each row should include:

- claim / product point / topic
- video time range
- what the video says or shows
- transcript/subtitle/OCR/source anchor
- screenshot/frame path
- proof type: parameter, test, certification, demo, comparison, official claim, third-party source
- confidence / remaining checks
- analysis judgment

This table prevents the report from becoming unsupported opinion.

### 10) Write the report to fit the goal

Use `references/report-modes.md` for structure selection.

For product/event videos, do not assume one default launch template. Choose based on the actual narrative unit:

- timeline launch
- product-point loop
- topic/theme discussion
- interview/Q&A
- data/trend analysis
- configuration/price decision report
- brand/story video

Place images inside the argument, not as an end gallery. Every image needs a caption explaining what conclusion it supports.

### 11) Package deliverables professionally

Preferred deliverables:

- Markdown source in `05_report/` or `deliverables/`
- HTML reading version
- DOCX for editing
- PDF for phone/desktop reading

Use `scripts/build_report.py` when a Markdown report with local images needs HTML/DOCX/PDF packaging.

For external-facing reports:

- Do not put internal version strings like `v1/v2/verified` in the report title. Keep versions in filenames/project files.
- Do not show OpenClaw paths, generation timestamps, or internal filenames in page headers/footers.
- Put methods, transcription details, source limits, and verification notes in a final appendix titled like `附录：资料来源与核验说明` when needed.
- Avoid internal wording such as “management report perspective”, “credibility caveat”, or “needs improvement” in the main body.

## Quality gates

Before delivery, read `references/quality-gates.md` and verify:

- source traceability
- transcript/subtitle coverage when speech matters
- material sufficiency
- evidence support
- structure fit to user goal
- image placement
- external-facing packaging sanity

## What not to do

- Do not analyze an uncertain or mismatched source without confirming.
- Do not transcribe long audio in one full process when segmented transcription is safer.
- Do not dump screenshots at the end as a “配图索引” unless requested.
- Do not let time percentages dominate the report unless the user asks for rhythm analysis.
- Do not mix official facts, inferred judgments, and uncertain claims without labels.
- Do not over-compress into slides when the user needs a complete report.
- Do not use full webpage screenshots as final report images when clean video frames can be extracted or cropped.
- Do not expose internal project paths, build timestamps, or internal version labels in polished PDF/DOCX reports.
