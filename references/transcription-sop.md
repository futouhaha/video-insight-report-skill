# Long Video Transcription SOP

Use this when a video is long or speech-heavy and a reliable report depends on what is said, not only what is shown.

## Principle

For long videos, complete speech content is the semantic backbone. Frames and OCR are evidence anchors, but they do not replace subtitles/transcript when the speaker explains logic, transitions, objections, claims, or emphasis.

## Evidence priority

1. **Downloadable official/platform subtitles**
   - Best semantic source when available.
   - Save the original subtitle file and, if useful, a normalized Markdown version.

2. **Platform AI subtitles**
   - Use when downloadable or reliably extractable.
   - Label as platform-generated, not official wording.

3. **Burned-in subtitles**
   - Useful for OCR spot checks, but not a complete text source unless fully OCRed and quality checked.

4. **ASR transcription**
   - Use when speech matters and no usable subtitle file exists.
   - For long audio, use segmented low-memory mode by default.

5. **Frames/OCR/official sources**
   - Use to verify hard facts: prices, versions, parameters, safety tests, certifications, charts, product names.

## Subtitle check

Create `02_transcript/subtitle_check.md` with:

- checked platform/API/page locations
- whether subtitles are downloadable
- subtitle type: official / platform AI / burned-in / unavailable / uncertain
- language(s)
- whether login or special access may change availability
- decision: use subtitles / ASR needed / OCR supplement needed

## Segmented ASR default

Do not run one full Whisper/ASR process over a long video/audio file unless the file is short and memory risk is low.

Default segmentation:

- body length: 5–8 minutes per chunk
- overlap: 10–15 seconds
- one chunk per process
- no parallel transcription by default
- save every chunk result immediately
- if a chunk fails, retry only that chunk with a smaller model or shorter split

Suggested folder layout:

```text
02_transcript/
  subtitle_check.md
  chunks_audio/
    chunk_000.m4a
    chunk_001.m4a
  raw_chunks/
    chunk_000.md
    chunk_001.md
  transcript_merged_raw.md
  transcript_clean.md
  transcript_coverage.md
  transcription_qc.md
```

## OOM prevention

- Do not load a heavy model for an entire long file.
- Do not transcribe multiple chunks in parallel unless the host is known to have enough memory.
- Start with a small/base model or a known safe ASR setting; only use a larger model for selected important segments.
- If OOM or process exit code 137 occurs:
  1. stop the failing strategy;
  2. reduce chunk length;
  3. downgrade model/compute settings;
  4. record the blocker in `transcription_qc.md`;
  5. continue other evidence work if possible.

## Raw vs clean transcript

Keep raw chunks unchanged. Never overwrite raw chunk text during cleanup.

Generate:

- `transcript_merged_raw.md`: all chunk transcripts joined with original overlaps preserved.
- `transcript_clean.md`: de-duplicated and boundary-cleaned transcript for report use.
- `transcript_coverage.md`: what time ranges are covered, failed, low confidence, or manually corrected.
- `transcription_qc.md`: sample quality notes, terminology issues, ASR model/settings, and recommended verification.

## De-dup and boundary rules

- Overlap regions default to the earlier chunk.
- If a sentence crosses a boundary, keep the more complete sentence.
- Use timestamp overlap + text similarity to remove duplicates.
- Preserve global timestamps after merging.
- If a boundary looks uncertain, keep a note rather than silently deleting content.

## QC before full transcription

Before full ASR, transcribe three samples when feasible:

1. opening segment
2. middle/product/argument-heavy segment
3. ending/price/summary/high-stakes segment

Check:

- language recognition
- terminology accuracy
- timestamp stability
- repetition around chunk boundaries
- whether the model hallucinates during music/silence
- whether key terms need an official glossary

If sample quality is poor, adjust model/chunking before full transcription.

## Coverage report template

`transcript_coverage.md` should include:

```markdown
# Transcript Coverage

- Video/audio duration:
- Subtitle source or ASR model/settings:
- Chunk count:
- Chunk design:
- Raw chunks completed:
- Nominal coverage:
- Failed intervals:
- Low-confidence intervals:
- Overlap/de-dup handling:
- Hard facts needing external verification:
- Ready for evidence table: yes/no + reason
```

## When transcript is enough for report work

Transcript/subtitle is ready to support evidence-table/report work when:

- coverage is complete or gaps are explicitly mapped;
- raw chunks are preserved;
- clean transcript exists;
- low-confidence technical/price/configuration terms are marked for verification;
- important claims can be aligned to timestamps and frames/OCR/source anchors.

If coverage is incomplete, the report may still proceed only with explicit gap labels and a material map explaining what can and cannot be concluded.
