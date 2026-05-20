# Understanding Pipeline

Use multimodal evidence. Do not rely on a single channel when the video contains speech, screen text, and visuals.

## Core principle

For long or speech-heavy videos, complete speech content is the semantic backbone. Frames, OCR, and official sources are essential evidence anchors, but they do not replace subtitles/transcript when the speaker explains logic, transitions, objections, claims, or emphasis.

## Default evidence channels

- **Subtitles / transcript**: what is said, framing, transitions, emphasis, explanation.
- **Audio transcription**: fallback when no usable subtitle file exists and speech matters. Follow `transcription-sop.md` for long videos.
- **OCR**: big-screen text, product names, parameters, prices, certifications, comparison tables.
- **Visual understanding**: demos, scenes, product shots, charts, emotional packaging, proof visuals.
- **Official verification**: official pages, config tables, launch slides, press releases, verified account posts.
- **External verification**: credible media reports, industry databases, competitor refs, third-party sources.

## Preferred pipeline for long videos

1. Confirm the source and source mode.
2. Check whether downloadable subtitles exist; save `subtitle_check.md`.
3. If subtitles are unavailable and speech matters, run segmented transcription and produce coverage/QC files.
4. Extract clean frames/contact sheets from the video stream.
5. OCR important frames: prices, product names, parameters, tests, certifications, charts, comparison tables.
6. Align transcript/subtitle segments with frame timestamps and OCR.
7. Verify hard claims against official or credible external sources.
8. Build evidence table before final writing.

## Launch / press conference videos

Launch videos are multimodal by default. Do not treat visual frames as a substitute for speech.

Use transcript/audio to understand:

- speaker logic and narrative transitions
- explanation behind parameters and demos
- emphasis, comparison framing, objections handled
- claims not fully visible on screen
- how product points are translated into user scenarios

Use OCR/visual evidence to understand:

- official wording and naming
- parameters, prices, versions, certifications, test conditions
- product demos and proof visuals
- scenario packaging and emotional framing
- what should become report images

Use official/external verification to lock down:

- prices and trim/version names
- technical terms
- battery, motor, charging, safety, ADAS, dimensions
- policy/offer deadlines and conditions

## Long interview / podcast / speech

Prioritize transcript/audio. Use frames mainly for speaker/context slides unless the visual layer carries substantive information.

After transcription, identify the actual structure:

- topic blocks
- question-answer arcs
- argument chains
- case stories
- disagreement or uncertainty
- actionable frameworks

Do not default to a timeline report unless the user asks for chronological recap.

## Product demo / UI walkthrough

Prioritize visual sequence and keyframes, but still use transcript/audio for explanation and intent.

Align:

- UI step / product screen
- timestamp
- what is said
- screenshot
- analyst judgment

## Confidence rule

A strong report claim should ideally have at least one semantic source (subtitle/transcript/audio or official text) and one visual/source anchor (frame/OCR/screenshot/source URL). If only one side exists, label confidence and limitations in the evidence table or appendix, not prominently in an external-facing report body.
