#!/usr/bin/env python3
"""Initialize a video-insight project spine.

Usage:
  python scripts/init_video_project.py <project-dir> --title "Title" --goal "Goal"
"""
from pathlib import Path
import argparse, datetime

parser = argparse.ArgumentParser()
parser.add_argument('project_dir')
parser.add_argument('--title', default='Video Insight Project')
parser.add_argument('--goal', default='Create an evidence-backed visual insight report.')
parser.add_argument('--mode', default='launch / long-video / competitor')
args = parser.parse_args()

root = Path(args.project_dir).expanduser().resolve()
for d in ['00_sources/raw','00_sources/official','00_sources/external','01_frames/contact-sheets','01_frames/keyframes','02_transcript','03_evidence','04_analysis','05_report','deliverables']:
    (root/d).mkdir(parents=True, exist_ok=True)

readme = root/'README.md'
if not readme.exists():
    readme.write_text(f"""# {args.title}

## Goal
{args.goal}

## Mode
{args.mode}

## Current phase
source collection / frame extraction / evidence table / analysis / report / packaging

## Source status
- 

## Key files
- Source index: `00_sources/source-index.md`
- Evidence table: `03_evidence/evidence-table.md`
- Working report: `05_report/report.md`
- Deliverables: `deliverables/`

## Blockers / gaps
- 

## Next actions
- 

## Updated
{datetime.datetime.now().isoformat(timespec='seconds')}
""", encoding='utf-8')

source_index = root/'00_sources/source-index.md'
if not source_index.exists():
    source_index.write_text("""# Source Index

| ID | Type | Title | URL / path | Publisher | Date | Duration | Trust level | Notes |
|---|---|---|---|---|---|---:|---|---|
| S01 | replay / clip / article / official page / user file |  |  |  |  |  | primary / official secondary / third-party / user-provided / uncertain |  |
""", encoding='utf-8')

evidence = root/'03_evidence/evidence-table.md'
if not evidence.exists():
    evidence.write_text("""# Evidence Table

| ID | Claim / product point | Time range | What video/source says | Screenshot / source path | Proof type | Confidence | Needs verification | Analyst judgment |
|---|---|---:|---|---|---|---|---|---|
| E01 |  |  |  |  | parameter / certification / test / demo / comparison / official claim | confirmed / medium / low |  |  |
""", encoding='utf-8')

print(root)
