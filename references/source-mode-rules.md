# Source Mode Rules

Classify source status before choosing the workflow. This is separate from report mode (launch / long-video / competitor).

## Source modes

- **live-only**: livestream is ongoing or only live access exists.
- **replay-full**: complete replay/video file is available.
- **replay-partial**: only clips, highlights, or partial replay are available.
- **mixed**: live captures + replay + official clips/articles + external sources.
- **transcript-only**: transcript/subtitles exist but video frames are unavailable.

## Decision rules

- Prefer **replay-full** for final reports whenever possible.
- Use **live-only** for monitoring, early notes, and first-pass evidence capture; do not present it as complete coverage.
- Use **replay-partial** only with explicit gap labels.
- Use **mixed** when filling gaps; distinguish primary replay evidence from secondary official clips/articles.
- If the final report depends on a missing full replay, state the blocker and what can/cannot be concluded.

## Live-only workflow

Goal: preserve evidence and avoid missing major moments, not final certainty.

1. Open official livestream source when available.
2. Capture periodic screenshots and important manual/key screenshots.
3. Record wall-clock time, page URL/title, and visible screen text.
4. Create `02_transcript/live-notes.md` and/or timeline notes.
5. Mark claims as provisional unless clearly visible/heard and captured.
6. When replay appears, run replay-full workflow and reconcile gaps.

## Replay-full workflow

Goal: build a reproducible report from complete source evidence.

1. Save source URL/metadata and local video/audio when available.
2. Get duration and stable video timestamps.
3. Extract clean frames/contact sheets from the video stream.
4. Extract subtitles if available; otherwise extract audio and transcribe when feasible.
5. OCR important frames/screens.
6. Align transcript/subtitles, OCR, frames, and timestamps.
7. Build evidence table before final writing.

## Replay-partial / mixed workflow

- Create a gap map: covered ranges, missing ranges, secondary sources used.
- Never let official clips imply full-event timing unless verified against full replay.
- Use secondary sources to identify likely topics, then label them as secondary support.
