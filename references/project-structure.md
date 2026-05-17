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
│   ├── transcript.md
│   ├── ocr-notes.md
│   └── timeline.md
├── 03_evidence/
│   ├── evidence-table.md
│   └── verification-log.md
├── 04_analysis/
│   ├── structure-notes.md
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

## README.md fields

Keep this short and current:

- Goal
- User requested angle
- Video/source status
- Current phase
- Key files
- Known blockers/gaps
- Next actions
- Final deliverables

## Source index fields

For each source:

- id
- type: replay / clip / article / official page / user image / screenshot
- title
- URL or path
- publisher/account
- date/time
- duration if video
- trust level: primary / official secondary / third-party / user-provided / uncertain
- notes

## Naming guidance

Use descriptive, stable filenames:

- `full-replay.mp4`
- `timeline-30s-contact-sheet-01.jpg`
- `feature-seat-zero-gravity.png`
- `price-four-models.jpg`
- `evidence-table.md`
- `report-v1-management.md`

Do not rely on chat history as storage. If it matters, write it into the project.
