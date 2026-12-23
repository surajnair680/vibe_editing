# reel-36 (soy chunks myth)
Raw: 1:54 phone take, 720x1280, 30 fps (`raw/take1.mp4`, not in git: ask for VID20261221170008.mp4 again).
1. `ffmpeg -i work/audio/voice_iso.mp3 -ac 1 -ar 48000 work/audio/voice_raw.wav` (paid isolation, kept in git), then
   apply one gain of -2.4 dB -> `work/audio/voice_norm.wav` (-16 LUFS over the kept lines).
2. `python3 work/plan_cut.py`, `python3 work/make_cut.py` (540x960 draft), `python3 work/check_sync.py`.
3. Timeline: export_timeline (`--voice work/audio/voice_norm.wav`), make_proxy, build_page, then `python3 work/wrap_page.py`.
   Page: https://claude.ai/artifact/F47Q8ARUBQA6SznbDoG7wc (slug 71cf1daa-1e30-4f7d-8d93-16f1c3bc7bef)
Versions: rough-v1 = 28.63 s, cut and trim only.
draft-v2: raw/soy.mp4 (ask for 6805983-uhd_4096_2160_25fps.mp4) -> work/soy/soy.mp4 with
`ffmpeg -t 3.5 -i raw/soy.mp4 -vf "crop=2310:2160:'max(0,700-206*t)':0,scale=1080:1010:flags=lanczos,setpts=PTS*1.5,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1" -an -crf 12 work/soy/soy.mp4`,
`python3 work/hook/stills.py`, `work/hook/build_layers.py`, `work/mix.py`, `work/render.py draft`, `work/make_extra.py`, then the timeline steps.
Final: rebuild the base from the raw take at full size first, the draft reads the 540p cut.

## Final
`python3 work/gym/make.py`, `python3 work/hdr_body.py`, `python3 work/make_base.py` (full-size base from raw/take1.mp4), then `sh work/final.sh` -> out/reel-36-final.mp4 (about 2 minutes in all). Low-res: `python3 work/render.py draft`.
