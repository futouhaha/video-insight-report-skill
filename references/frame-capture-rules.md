# Frame Capture Rules

Final report images should show the video content itself, not the surrounding webpage.

## Priority order

1. **Direct video-file frame extraction**
   - Best for final report images.
   - Use when an MP4/video stream can be downloaded or otherwise accessed.
   - Avoids comments, browser bars, recommendations, player controls, and page UI.

2. **Player fullscreen / theater capture**
   - Use when video cannot be downloaded but can be played in a browser.
   - Turn off danmaku/subtitles if they obstruct evidence, unless subtitles are the evidence.
   - Wait for player controls to fade before capture when possible.

3. **Player element / container screenshot**
   - Use when browser automation can target the video/player element reliably.
   - Prefer element crop over viewport screenshot.

4. **Full-page or viewport screenshot**
   - Use only for live monitoring, source proof, or when no cleaner method works.
   - Do not use in final report if it includes comment area, recommendation feed, browser UI, or unrelated page elements unless cropped and captioned as page evidence.

## Clean frame quality checklist

- No comments, recommendation list, or social UI.
- No browser address bar or tabs.
- No player controls/progress bar unless needed to prove timestamp.
- No danmaku overlays unless relevant or unavoidable.
- Frame is readable enough for OCR/key text.
- Filename includes timestamp or semantic label.

## Naming examples

- `t0123-positioning-family-luxury.jpg`
- `t1840-seat-zero-gravity-proof.jpg`
- `t4305-price-version-table.jpg`

## When using webpage screenshots

Record whether the image is:

- `clean-video-frame`
- `player-screenshot`
- `page-screenshot`
- `cropped-from-page`

For final reports, prefer `clean-video-frame` and `player-screenshot`.
