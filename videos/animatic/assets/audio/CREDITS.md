# Main BGM (0s–47s) — `bgm_main.wav`

- Track: **"Life of Riley"** by Kevin MacLeod (incompetech.com) — same track and
  license as the ending cue, so the front runs into the "RELEASE" beat without a
  genre switch.
- License: Creative Commons: By Attribution 4.0
  https://creativecommons.org/licenses/by/4.0/
- Cut: source 15.4s–62.4s (band entry after the intro; deliberately avoids
  0–13s, which the ending cue reuses, so the 47s restart reads as a fresh
  phrase).
- Processing: static gain −1.5 dB → −19.0 LUFS integrated / peak −4.8 dBTP,
  fade-in 0.25s (lands on the opening CRACK), fade-out 45.2s–46.9s ending just
  before the existing 47.03s ending cue; no dynamic loudnorm (no pumping).
- Applied in `生爽发生_bgm.mp4` (video stream bit-identical to `生爽发生.mp4`;
  47s–58s ending mix untouched, verified −18.2 LUFS / −1.6 dBTP on both).

# Ending audio credits (47s–58s cue)

## BGM — `bgm_ending.wav`

- Track: **"Life of Riley"** by Kevin MacLeod (incompetech.com)
- License: Creative Commons: By Attribution 4.0
  https://creativecommons.org/licenses/by/4.0/
- Source: https://incompetech.com/music/royalty-free/mp3-royaltyfree/Life%20of%20Riley.mp3
- Processing: first 13s cut, loudnorm I=-18 LUFS / TP=-1.0 (ffmpeg), fades +
  voiceover carve applied in `index.html` (`#bgm-ending`).

Required attribution line (include in video description / submission notes):

> "Life of Riley" Kevin MacLeod (incompetech.com)
> Licensed under Creative Commons: By Attribution 4.0 License
> https://creativecommons.org/licenses/by/4.0/

## Voiceover — `vo_ending.wav`

- Line: 「新一代果汁气泡，生爽发生。」(approved packshot supers wording)
- Engine: Microsoft edge-tts, voice `zh-CN-XiaoxiaoNeural` (晓晓)
- Alternate take kept: `vo_ending_xiaoyi.mp3` (`zh-CN-XiaoyiNeural`)
- Processing: silence trim, loudnorm I=-16 LUFS / TP=-1.5 (ffmpeg).

Note: Bailian CosyVoice was the first-choice TTS but the account was in
arrears (HTTP 400 Arrearage) on 2026-08-25; edge-tts was the fallback.
