# video-insight-report-skill

An OpenClaw AgentSkill for creating detailed, evidence-backed visual insight reports from online videos: launch events, product demos, interviews, podcasts, industry talks, competitor videos, and strategy/event recordings.

## What it does

- Confirms the exact video source before analysis, reducing wrong-year/wrong-version mistakes.
- Treats video analysis as a report project by default, not a generic quick summary.
- Asks or inherits the report audience and purpose before choosing the report structure.
- Builds a structured project folder for sources, transcripts, frames, OCR notes, evidence, analysis, reports, and deliverables.
- Uses platform subtitles when available; otherwise supports low-memory segmented transcription for long/speech-heavy videos.
- Shows a user-friendly material map before final writing so the user knows what evidence is available and what still needs supplementing.
- Diagnoses the report structure from user purpose + video structure + evidence, instead of forcing one template.
- Generates Markdown-first reports and can package them into clean HTML/DOCX/PDF outputs.

## Default workflow

1. Source confirmation card
2. Report audience and purpose confirmation
3. Project spine
4. Subtitle/transcript + frames/OCR + verification materials
5. Material map card
6. Report structure diagnosis card
7. Evidence table
8. Markdown/HTML/DOCX/PDF report packaging

## Important rule

This skill is for detailed video reports. It should **not** automatically downgrade to quick-summary mode just because a video is short. Only skip the report workflow when the user explicitly asks for a simple gist, quick summary, or says no report is needed.

## Contents

- `SKILL.md` — core skill instructions and trigger description
- `references/` — workflow, evidence, interaction gates, transcription, source, quality, frame-capture, and report-mode rules
- `templates/` — report and evidence-table templates
- `scripts/` — helper scripts for project initialization and report building

## Usage

Copy this folder into your OpenClaw skills directory, then invoke it through a task such as:

> Analyze this launch video and produce an evidence-backed visual insight report with screenshots.

## License

MIT — see `LICENSE`.
