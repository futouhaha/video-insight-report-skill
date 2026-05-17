# Understanding Pipeline

Use multimodal evidence. Do not rely on a single channel when the video contains speech, screen text, and visuals.

## Default evidence channels

- **Subtitles / transcript**: what is said, framing, transitions, emphasis, explanation.
- **Audio transcription**: fallback when no official subtitles exist and speech matters.
- **OCR**: big-screen text, product names, parameters, prices, certifications, comparison tables.
- **Visual understanding**: demos, scenes, product shots, charts, emotional packaging, proof visuals.
- **External verification**: official pages, config tables, articles, media reports for claims that need checking.

## Launch / press conference videos

Launch videos are multimodal by default. Do not treat visual frames as a substitute for speech.

Preferred pipeline:

1. Use official subtitles if available.
2. If no subtitles, extract audio and transcribe when feasible.
3. Extract clean frames and contact sheets from the video stream.
4. OCR big-screen text in important frames.
5. Align transcript/subtitle segments with frame timestamps.
6. Build claims from both **what is said** and **what is shown**.
7. Mark gaps where either audio/transcript or visual evidence is missing.

Use transcript/audio to understand:

- speaker logic and narrative transitions
- explanation behind parameters and demos
- emphasis, comparison framing, objections handled
- claims not fully visible on screen

Use OCR/visual evidence to understand:

- official wording and naming
- parameters, prices, versions, certifications, test conditions
- product demos and proof visuals
- scenario packaging and emotional framing

## Long interview / podcast / speech

Prioritize transcript/audio. Use frames mainly for speaker/context slides unless the visual layer carries substantive information.

## Product demo / UI walkthrough

Prioritize visual sequence and keyframes, but still use transcript/audio for explanation and intent.

## Confidence rule

A strong report claim should ideally have at least one semantic source (subtitle/transcript/audio or official text) and one visual/source anchor (frame/OCR/screenshot/source URL). If only one side exists, label confidence and limitations.
