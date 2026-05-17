# video-insight-report-skill

An OpenClaw AgentSkill for creating evidence-backed visual insight reports from online videos, launch events, product demos, interviews, podcasts, industry talks, and competitor/event videos.

## What it does

- Builds a structured project folder for video analysis work
- Tracks sources, transcript/timeline notes, screenshots/frames, and evidence tables
- Supports multiple report modes, including launch reports, long-video reports, and competitor/industry insight reports
- Generates Markdown-first reports and can package them into HTML/DOCX with included scripts

## Contents

- `SKILL.md` — core skill instructions and trigger description
- `references/` — workflow, evidence, source, quality, frame-capture, and report-mode rules
- `templates/` — report and evidence-table templates
- `scripts/` — helper scripts for project initialization and report building

## Usage

Copy this folder into your OpenClaw skills directory, then invoke it through a task such as:

> Analyze this launch video and produce an evidence-backed visual insight report with screenshots.

## License

MIT — see `LICENSE`.
