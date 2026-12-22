# reel-36 (soy chunks myth)
Raw: 1:54 phone take, 720x1280, 30 fps (`raw/take1.mp4`, not in git: ask for VID20261221170008.mp4 again).
1. `ffmpeg -i work/audio/voice_iso.mp3 -ac 1 -ar 48000 work/audio/voice_raw.wav` (paid isolation, kept in git), then
   apply one gain of -2.4 dB -> `work/audio/voice_norm.wav` (-16 LUFS over the kept lines).
2. `python3 work/plan_cut.py`, `python3 work/make_cut.py` (540x960 draft), `python3 work/check_sync.py`.
3. Timeline: export_timeline (`--voice work/audio/voice_norm.wav`), make_proxy, build_page, then `python3 work/wrap_page.py`.
   Page: https://claude.ai/artifact/F47Q8ARUBQA6SznbDoG7wc (slug 71cf1daa-1e30-4f7d-8d93-16f1c3bc7bef)
Versions: rough-v1 = 28.63 s, cut and trim only.
