---
name: video-insight-report
description: Create evidence-backed visual insight reports from online videos, launch events, product demos, interviews, podcasts, industry talks, or competitor/event videos. Use when the user wants to watch/analyze a video or livestream/replay, extract screenshots/frames, verify claims against sources, build a project folder with sources/evidence, and deliver a structured Markdown/HTML/Word/PDF report with images embedded in the relevant sections.
---

# Video Insight Report

Turn a video or livestream replay into a reusable, evidence-backed图文洞察报告. Optimize for traceability: every important judgment should connect back to video time, screenshot/frame, source text, or external verification.

## Core rule

Do not treat the final report as a one-shot summary. Treat the work as a project:

1. Build a project spine.
2. Preserve sources and frames.
3. Create an evidence table.
4. Rebuild the argument from evidence.
5. Package Markdown/HTML/DOCX/PDF only after the core report is coherent.

## Start every task by classifying the video and source status

Pick the closest mode, then read `references/report-modes.md` if structure is needed:

- **launch**: product launch, car launch, press conference, livestream replay.
- **long-video**: interview, podcast, lecture, explainer, YouTube/Bilibili long video.
- **competitor**: competitor launch, industry event, CEO speech, strategy reveal.

If the user’s goal is unclear, ask one short question: “更偏事实复盘、管理层洞察、传播分析，还是内容二创？”

Then classify the **source mode** before deciding how to analyze it. Read `references/source-mode-rules.md` when the source is live, partial, mixed, or uncertain:

- **live-only**: livestream is ongoing or no replay is available yet.
- **replay-full**: complete replay/video file is available.
- **replay-partial**: only clips/highlights/partial replay are available.
- **mixed**: live captures + replay + official clips/articles + external sources.
- **transcript-only**: transcript/subtitles exist but video frames are unavailable.

## Project spine is mandatory for non-trivial work

For any video analysis expected to produce a report, create `projects/<topic>/` and follow `references/project-structure.md`.

Minimum directories:

```text
00_sources/      original video/audio, URLs, official pages, metadata
01_frames/       extracted screenshots/contact sheets/key frames
02_transcript/   transcript, OCR, live notes, timeline notes
03_evidence/     evidence table mapping claims to frames/sources
04_analysis/     outlines, rough analysis, reusable observations
05_report/       working Markdown report
deliverables/    final PDF/DOCX/HTML/MD
```

Keep `README.md` updated with status, source list, blockers, and next steps.

## Workflow

### 1) Ingest and verify source

- Record title, URL/BV/id, duration, channel/account, date, and access status.
- Prefer complete replay over partial clips.
- If complete replay is unavailable, label gaps clearly and use official clips or articles as secondary sources.
- Store source metadata in `00_sources/source-index.md`.
- For live-only work, treat observations as provisional until replay/subtitles/audio or official sources can verify them.

### 2) Understand the content multimodally

Read `references/understanding-pipeline.md` when planning extraction/analysis.

- Use official subtitles when available.
- If subtitles are unavailable and speech matters, extract audio and transcribe when feasible.
- Extract frames and OCR big-screen/product text.
- Align transcript/subtitles, OCR, visual frames, and timestamps before making strong claims.
- For launch videos, do not rely on frames alone: combine what is said with what is shown.

### 3) Extract visual evidence

Read `references/frame-capture-rules.md` before producing final report images.

- Extract frames/contact sheets at intervals appropriate to video length.
- Prefer direct video-file frame extraction for final images.
- If using browser capture, prefer fullscreen/player-element screenshots over full-page screenshots.
- Avoid final-report images that include comments, recommendation feeds, browser chrome, player UI, or unrelated page elements.
- Save key screenshots under `01_frames/` or `assets/` with descriptive names.
- For launch/product videos, capture product-point screens, price/configuration screens, proof screens, certifications, tests, comparison charts, and summary slides.

### 4) Build evidence table before final writing

Use `templates/evidence-table.md`. Each row should include:

- claim / product point / topic
- video time range
- what the video says or shows
- screenshot/frame path
- proof type: parameter, test, certification, demo, comparison, official claim, third-party source
- confidence and remaining checks
- analysis judgment

This table prevents the report from becoming unsupported opinion.

### 5) Choose report structure

Use `templates/launch-report.md` for launch events, `templates/long-video-report.md` for general long videos, or adapt from `references/report-modes.md`.

For management/strategy reports, put the high-level logic first and move timing charts later as evidence. Do not lead with the timeline unless the user asks for a timeline-first recap.

### 6) Place images inside the argument

Images are not an appendix by default. Insert screenshots next to the paragraph they support:

- product positioning image near positioning analysis
- product feature image near that feature’s section
- price/config image near price/version analysis
- test/certification image near proof discussion

Every image needs a caption explaining what conclusion it supports.

### 7) Package deliverables

Preferred deliverables:

- Markdown source in `05_report/` or `deliverables/`
- HTML reading version
- DOCX for editing
- PDF for phone/desktop reading

Use `scripts/build_report.py` when a Markdown report with local images needs HTML/DOCX/PDF packaging. If PDF export depends on Chrome/Chromium and it is unavailable, deliver DOCX/HTML and state the blocker.

## Quality gates

Before delivery, read `references/quality-gates.md` and verify:

- source traceability
- evidence support
- image placement
- structure fit
- packaging sanity

## What not to do

- Do not dump screenshots at the end as a “配图索引” unless requested.
- Do not let time percentages dominate the report unless the user’s question is specifically about rhythm.
- Do not mix official facts, inferred judgments, and uncertain claims without labels.
- Do not over-compress into slides when the user needs a complete report; slides are for presentation, not source-preserving analysis.
- Do not use full webpage screenshots as final report images when clean video frames can be extracted or cropped.
