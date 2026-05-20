# Project Structure

Use this structure for reusable video-analysis projects.

```text
projects/<topic>/
├── README.md
├── 00_sources/
│   ├── source-index.md
│   ├── raw/                 # downloaded video/audio if available
│   ├── official/            # official posts, metadata, clips, screenshots
│   └── external/            # media reports, competitor refs, third-party docs
├── 01_frames/
│   ├── contact-sheets/      # visual overview sheets
│   ├── keyframes/           # selected frame screenshots
│   └── raw/                 # unfiltered extracted frames if needed
├── 02_transcript/
│   ├── subtitle_check.md
│   ├── chunks_audio/        # audio chunks for segmented ASR
│   ├── raw_chunks/          # raw per-chunk transcript; do not edit in place
│   ├── transcript_merged_raw.md
│   ├── transcript_clean.md
│   ├── transcript_coverage.md
│   ├── transcription_qc.md
│   ├── ocr-notes.md
│   └── timeline.md
├── 03_evidence/
│   ├── evidence-table.md
│   └── verification-log.md
├── 04_analysis/
│   ├── structure-notes.md
│   ├── material-map.md
│   ├── report-structure-diagnosis.md
│   ├── product-points.md
│   └── strategic-insights.md
├── 05_report/
│   └── report.md
└── deliverables/
    ├── report.md
    ├── report.html
    ├── report.docx
    └── report.pdf
```

Not every file is required for every task. Use the full structure when the task is long, speech-heavy, multi-source, or produces DOCX/PDF/HTML deliverables.

## README.md fields

Keep this short and current:

- Goal
- User requested angle / audience / intended use
- Video/source status
- Current phase
- Key files
- Known blockers/gaps
- Next actions
- Final deliverables

## Source index fields

For each source:

- id
- type: replay / clip / article / official page / user image / screenshot / subtitle / transcript / frame
- title
- URL or path
- publisher/account
- date/time
- duration if video
- trust level: primary / official secondary / third-party / user-provided / uncertain
- notes

## Transcript files

Use when speech content matters.

- `subtitle_check.md`: whether subtitles exist and whether ASR is needed.
- `raw_chunks/`: raw chunk transcripts; preserve unchanged.
- `transcript_merged_raw.md`: raw chunks joined with overlaps preserved.
- `transcript_clean.md`: de-duplicated transcript for report use.
- `transcript_coverage.md`: coverage, failed intervals, low-confidence intervals.
- `transcription_qc.md`: model/settings/sample quality/terminology issues.

## Analysis coordination files

- `material-map.md`: user-friendly evidence source map.
- `report-structure-diagnosis.md`: recommended report structure and alternatives.
- `verification-log.md`: official/external verification of hard facts.

## Naming guidance

Use descriptive, stable filenames:

- `full-replay.mp4`
- `timeline-30s-contact-sheet-01.jpg`
- `feature-seat-zero-gravity.png`
- `price-four-models.jpg`
- `evidence-table.md`
- `report-formal.md`

For internal iterations, use filenames like `report-v2-verified.md`, but keep the formal report title clean and free of internal version labels.

Do not rely on chat history as storage. If it matters, write it into the project.
