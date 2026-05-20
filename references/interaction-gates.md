# Interaction Gates

Use these lightweight checkpoints to prevent wrong-source work, black-box long tasks, and report-structure mismatch.

Default assumption: `video-insight-report` is a detailed report workflow. Do not automatically downgrade to quick summary mode because a video is short. Only skip these gates when the user explicitly asks for a quick/lightweight summary, says no report is needed, or asks for a simple gist.

## Gate 1: Source confirmation card

Use before deep work when the source is not already fully confirmed.

Purpose: confirm that the video is the right object before downloading, transcribing, extracting many frames, or writing analysis.

Include:

| Field | What to show |
|---|---|
| Title | video/page title |
| Platform / ID | BV, YouTube ID, livestream ID, URL |
| Publisher | official account / media / repost / user |
| Publish time | page/API timestamp |
| Event date | launch/event date if different from publish time |
| Duration | video length |
| Completeness | full replay / partial clip / highlight / live-only / uncertain |
| Risks | old source, wrong year, repost, clip, mismatched title/date |

Ask for confirmation when:

- user specified a date/event and source metadata does not match;
- the source may be a replay of an older event;
- only partial clips are found;
- multiple similar videos exist;
- the source is from a non-official or repost account and completeness matters.

If the user supplied a direct URL and metadata clearly matches, a short confirmation note is enough.

## Gate 2: Report audience and purpose mini-question

Use immediately after source confirmation if the user has not made the report goal clear. This is part of the default detailed-report flow, not an optional quick-mode selector.

Ask at most two questions:

1. Who is this report mainly for? (self / team / client / public sharing / article readers / other)
2. What should this report help them do? (deep analysis / write article / presentation / competitor judgment / idea extraction / product/communication analysis / other)

Do not ask “quick or full?” by default. This skill is for detailed reports. If the user explicitly asks for quick understanding, a simple gist, or no report, make clear that you are leaving the default report flow.

Do not over-interview. If the user already stated the purpose, inherit it.

## Gate 3: Material map card

Use after source confirmation and before final report writing for non-trivial tasks.

Purpose: show the user what evidence sources are available, what each source supports, whether the evidence is enough, and whether user-supplied materials would improve the report. This is not a technical implementation plan.

Template:

| Material type | What it supports | Status | Suggested supplement |
|---|---|---|---|
| Complete video | full flow, rhythm, visuals | acquired / pending / unavailable | - |
| Subtitles / transcript | complete speech content | official subtitle / ASR complete / partial / unavailable | - |
| Keyframes | product screens, demos, prices, charts | extracted / need more | specific moments |
| Screen text / OCR | parameters, prices, claims | read / pending / low confidence | clearer frame/source |
| Official information | prices, versions, specs, terminology | verified / pending | official page/config table |
| External reports | background and cross-check | used / optional / not used | credible sources |
| User materials | internal screenshots, PDFs, brief | included / not provided | user can add |

End with a short recommendation:

- “Material is sufficient to draft the report.”
- “I recommend adding official price/config sources before finalizing.”
- “Speech coverage is incomplete; report can be partial or wait for transcript.”

The user can respond:

- continue;
- add materials;
- ask to verify more;
- accept an initial draft with stated gaps.

When new user materials arrive later, add them to `00_sources/`, update `source-index.md`, and revise the evidence table/report as needed.

## Gate 4: Report structure diagnosis card

Use after initial transcript/frames/material map and before writing a substantial final report.

Purpose: avoid forcing the wrong template. The user may not have watched the video; the agent should use the acquired evidence to recommend a structure.

Include:

1. **Video gist**: what the video broadly covers.
2. **Observed form**: e.g. linear launch, product-point loop, interview/Q&A, themed discussion, data/trend analysis, case breakdown, brand story.
3. **User purpose/audience**: inherited or asked earlier.
4. **Recommended structure**: concise outline.
5. **Alternatives**: 1–2 useful variants if there is a real tradeoff.
6. **Confirmation**: “If you confirm, I’ll write in this structure.”

Example:

```markdown
我判断这不是传统线性发布会，而是“产品点循环叙事”：产品点 → 使用场景 → 嘉宾体验/工程师解释 → 价值收口 → 下一个产品点。

推荐结构：产品点路线 × 使用场景 × 传播判断。
备选：时间线复盘版 / 公众号文章版。
如果你确认，我按推荐结构写。
```

For explicitly quick/no-report tasks, skip this gate and answer directly. Do not treat short duration alone as a reason to skip it.
