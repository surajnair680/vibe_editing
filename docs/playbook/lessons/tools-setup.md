# Tools and setup

Read when: Codex, Lemo, voxel, cordia, Kimi, local Mac, a new tool, or an install that fails.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Codex in the background needs `< /dev/null`** (reel-13): a backgrounded `codex exec` waited on stdin ("Reading
  additional input from stdin...") and drew nothing for 15 minutes. **Illustrations must match the edit's look:**
  glossy 3D renders on black tiles in a light, screentone edit read as "lame" and "lazy" to him; manga ink drawings
  (black linework + screentone, one red element, white keyed to alpha) matched. No red cracks or shards: he read
  them as "blood" and dropped them. Prompts: `projects/reel-13/work/plan/codex_manga.sh`. [r13]
- **Kimi can't run the renderer unless the exact command form is allowed** (`Bash(node /home/user/vibe_editing/tools/seek_render.mjs:*)`,
  absolute path). It hung on the approval on reel-33: let it only write the page and check the stills yourself. [r33]
- **Kimi can build a whole Kallaway panel page from a spec** (scenes, exact times, positions, "read the kit first"):
  4 scenes right first time, about 10 minutes. Spec to copy: `projects/reel-32/kw/SPEC.md`. [r32]
- Freesound re-checked on 2026-11-18 (reel-11): the proxy tunnel is established, then freesound.org, its `/apiv2/` and
  cdn.freesound.org answer 403 with an empty body. An API key would not help. Every Openverse SFX hit for "whoosh",
  "swish" and "glitch" was on Freesound. Code-made 8-bit cues (`projects/reel-11/work/sfx.py`) covered a game-styled
  reel. [r11]
- **Freesound from the container, 2026-11-23 (reel-14):** some downloads worked (metal hit, boom, shield bash, shutter,
  riser) and others answered 403 from cdn.freesound.org on the same run; retrying with waits got 3 more. Try `get` a
  few times before asking him to download by hand. The project `.gitignore` ignores `*.wav`: add
  `!assets/sfx/openverse/*.wav` so the trimmed sounds are committed. [r14]
- **Sound tool setup (reel-13, 2026-11-29): Openverse, real-sfx, earshot.** earshot needs the CPU build of PyTorch
  from download.pytorch.org AND download-r2.pytorch.org (both added to the environment; without them pip falls back to a
  2.5 GB GPU build) and its Hugging Face models fetched with `HF_HUB_DISABLE_XET=1` (xet transfer error otherwise).
  System Python lacks soxr, so run mix scripts that use it with `~/.local/earshot/bin/python`. Openverse items hosted
  on Freesound give 401 on the full download, so earshot made those sounds instead (card, marker stroke, soft whooshes,
  impact, tick, paper). An earshot critique of the SFX mix scored realness 0.95 and passed loudness and sync. [r13]
- **His ElevenLabs voice clone is `ieMhoNnQQsDsyJ5Xo8jX`** (he gave the ID; `/v1/voices` and `/v1/models` answer 401
  here, so the ID has to come from him). Models that work with it: `eleven_multilingual_v2`, `eleven_v3` and
  `eleven_v4` (v4 exists and is not in older notes; he asked for it). His plan allows `mp3_44100_128` only (192 is
  Creator tier, answers 403). Hinglish: write Hindi words in Devanagari, English words in English. Each TTS line is
  spliced in front of his real voice, loudness matched on active speech, so he judges the clone-to-real join.
  Code: `projects/reel-25/work/make_hook_tts.py`, `splice_hook.py`. Ask before every paid generation. [reel-25]
- **Kimi instead of Sonnet when he says his weekly limit is low [r32];** he allowed private material to Kimi "for now", for that session.
  Ask again in a new one.
- **Style skills come from the parent skill, not by hand (style-to-skill, 2026-11-29).** He wants any set of ~20 reels
  turned into an `edit-like-<creator>` skill. Run `style-to-skill`: tools in `tools/style_study/` measure what a hand
  study measured (re-uploads, another editor's cut, 29 % full screen, median scene 1.42 s) in minutes. Read reels from
  the overview sheets (one tile per scene). Settle layout numbers over many frames: one frame or a guess gave the
  FULL caption 100 px too high and the strip corner radius twice too big in the hand-made Kallaway skill. [style]
- **cordia study (2026-11-29), the second child, `edit-like-cordia`.** (1) A top account can be an *editor*: cordia's 19
  reels have 19 different speakers, so the style is the editor's toolbox; per-client choices (accent colour, light vs
  dark) must be fixed with him: he chose light paper as the default and one red accent #B4302F. (2) No fixed grid in
  this style: the only fixed element is the small caption, and its height is set per reel (y 1272 in 7 reels, ~980 in 5),
  so measure it per reel, not as one median. (3) Fonts: compare candidates at the measured cap height and width
  (Oranienbaum looked right but was 22 % too wide; Instrument Serif at scaleX .95 landed within 8 px). (4) Titles over
  the A-roll and words behind the speaker needed two new compose options (`overlay: "screen"`, `front: true`); the panel
  draws those scenes on pure black. (5) A page copied by `new_page.sh` keeps its own `style.css`: re-copy after editing
  the kit's CSS or the test renders the old look. (6) Sound was not measured in the study: do it on the first edit. [style]
- **New outside service: test reachability first with one small request,** then give him the exact hosts to allow
  (the API host plus every host the files are served from: for Openverse that was api.openverse.org, cdn.freesound.org,
  freesound.org, upload.wikimedia.org, ccmixter.org, Jamendo). He adds them himself in the environment settings and it
  works at once. Then check each file host honestly: a 403 or 429 from the site itself (tunnel established) is the site
  blocking the cloud IP, not the network policy, and must not be worked round by faking a browser. [openverse]
- Style studies (no video yet) go in a skill, not a project folder: `.claude/skills/<name>/` with `SKILL.md`,
  `assets/`, `scripts/`, `reference/`; add it to the router table in `vibe-editing-system/SKILL.md`, CLAUDE.md and
  `docs/README.md`. Committed as a shared-file change. [vlog]
- Environment: `xxd` is not installed (use Python for pixel values); the sandcastles plugin failed to connect
  (proxy 403) on 2026-10-30. [vlog]
- Codex CLI (2026-11-01): installed by the start-up hook, signed in with the user's ChatGPT Go account via
  `codex login --device-auth` (never an API key), asked for only when a video needs Codex (his rule since 2026-12-30); full rule in CLAUDE.md.
  `codex exec` generates images with no API billing (test: `codex-images/manga-laptop.png`, a clean manga panel with
  legible thought-cloud text on the first try). A new session once wrongly said Codex needed an API key because no rule
  existed yet: any tool the user sets up needs a CLAUDE.md rule the same day. [codex]
- Lemo-Opuscar (2026-11-13): he saw a YouTube short about it and asked to "add it to our setup". It is a Claude Code
  plugin with 99 code-made film styles (the video said 66; 33 were added on 2026-11-12). He does not monetise, so
  copying from its CC BY-NC docs is fine. Set up as the `lemo-opuscar` skill (vendored SKILL + setup.sh, house rules on
  top), `tools/lemo.sh` wrapper and a start-up hook step. Container facts found on the way: the library wants ffmpeg 7+
  (system is 6.1: `loudnorm` under-reports length and its `mux.sh` rejects the file), and imageio-ffmpeg already ships
  ffmpeg 9, so the wrapper puts that first on PATH; the global Playwright (1.63) matches the library's playwright-core,
  so its browser install is a no-op; WebGL is SwiftShader (software), so 3D and shader styles render slowly. Tested: a
  sparse clone is 33 MB, core packages install in about 5 s, watercolor demo stills render in about 0.1 s each, a 3 s
  1080x1920 film in 3.5 s. Pages outside the library import `/core/lib.js` fine. Codex is detected as the image
  generator for the ✦ styles. `HYPERFRAMES_BROWSER_PATH` in the start-up hook pointed at `chromium_headless_shell-1194`,
  gone from the image (now `-1243`, with a different inner folder name): the hook now globs for the newest. A demo's
  first still failed (`paper.jpg` 404, "source image cannot be decoded") until its `build.sh` step 0 ran (fonts, paper
  texture): demos are reference code, not ready to render. [lemo]
- **New shared tool: test the start-up hook from a wiped state before pushing** (delete the install, run
  `CLAUDE_CODE_REMOTE=true bash .claude/hooks/session-start.sh`, wait for the done marker, then render through the
  wrapper). That is what a new session gets; a tool that only works in the session that set it up is not set up. [lemo]
- Environment checks: curl on auth.openai.com / chatgpt.com returns 403 with `cf-mitigated: challenge` (Cloudflare,
  fine); a real proxy block fails the CONNECT instead (see `curl -sS "$HTTPS_PROXY/__agentproxy/status"`, recent relay
  failures). developers.openai.com is not on the allowed list, so OpenAI docs come only through web search. Codex login
  lives in `~/.codex/auth.json`; copying it between sessions breaks because the token rotates (about every 8 days, and
  whenever any copy refreshes). [codex]
- Codex image test, artwork on a product (2026-11-01, Berserk poster on a black tee): let Codex make only the blank
  product (shirt came out straight and clean in one try, 1024x1536) and put the user's artwork on in code, because
  Codex redraws art and mangles lettering. "Blend into a black shirt" = no box: inside dark panels light becomes ink,
  in the light margin flip it (black text prints white), keep white-filled lettering (katakana) as its own mask, and
  zero a 5 px band on panel borders or a thin outline appears. Fabric bend must be tiny (about 1.5 px; 30 px looked like
  water). He confirmed the two-step plan before generating, which he asked for. Code and result:
  `codex-images/tee-mockup/` (`print_on_tee.py`). [codex]
- Environment: librosa is not preinstalled (`pip install librosa` works). The Google Drive connector is connected
  (lists and reads his files) but uploads pass the whole file inside one call, so it can't carry videos (even a 27 MB
  preview); deliver big files in parts through SendUserFile. Full 32 s 1080x1920 picture render with the reel-04 look:
  about 8 minutes on 4 cores; four 2 to 4 s ranges rendered in parallel took about 3 minutes. [r04]
- **Lemo Urban Sketch on a tall vertical page (reel-08):** no need for the demo's 5120 px GL world. A 2D canvas page
  with half-res wash layers per scene (revealed by noisy clip shapes), ink strokes drawn per frame with `drawPen` in
  stroke order, and the engine's `figure()` rig renders a 1080x1920 still in about 0.15 s and a 540x960 15 fps draft
  of 36 s in 22 s. Pass `smooth: false` for boxes or `penStroke` rounds them into blobs. Code: `projects/reel-08/film/film.js`. [r08]
- **Codex for characters, speed and quality (reel-08):** a 4-view character sheet (16:9) took about 60 s, each pose
  with `--ref <sheet>` about 30 s, through `sh tools/lemo.sh .venv/bin/python core/image/gen_image.py "<prompt>"
  --aspect 2:3 --ref <sheet> --out <proj>/gen --name <pose>`. Ask for "plain white paper background, nothing else
  drawn, no cast shadow, full body" so the cut-out is clean. A 4-frame walk cycle in one image stays consistent;
  the gaps between frames can be only 15 px, so split on column gaps with a tiny merge threshold. Black-hat (9 px
  ellipse) on the grey image, minus 18, over 50, gives clean ink lines for a pen draw-on. [r08]
- **The library's `video.mjs` encodes drafts big** (36 s at 540x960, 15 fps = 31 MB). Re-encode drafts at crf 28
  (2.4 MB) before sending. [r08]
- **Voxel reels setup (2026-11-14).** He pasted only an artifact link (@heyalok.ai's "Claude 3D cartoon reels" guide);
  I read it, offered options with "add it to the setup" first, and he chose that. The guide's prompts were in the
  page's script (the read summary said they were missing): extract the script text when a guide page looks empty.
  Built as the `voxel-reels` skill with a tested kit instead of copying the 7 prompts. What the test showed: [voxel]
  - ElevenLabs `/v1/text-to-speech/<voice>/with-timestamps` works through the injected key and returns character
    timings with the audio: word-timed captions with no Scribe pass. One request per line costs the same (billed per
    character) and lets one line be redone alone. Word end times can run past the trimmed line: clamp them.
  - Software WebGL (SwiftShader) is fine for box-built 3D with soft shadows: about 0.25 s a still, 0.2 s a video frame
    with 3 workers (45 s reel about 5 min). Don't assume 3D is too slow here; measure.
  - Bugs caught only by looking at the stills: captions empty (a chunk's end read the next chunk's start before it was
    set), close-ups far too tight (a 0.7 unit push-in on a vertical frame), the CTA box over the face, the mouth lost
    in a dark beard, captions on the sidekick's face. Fixed values are in the skill's "Framing" section.
  - Freesound still answers 403 for every whoosh and pop; the kit ships code-made fallback cues
    (`kit/make_code_sfx.py`) for drafts, and real sounds still need his download.
  - `/v1/voices` is not reachable, so a second voice ID has to come from him; reel-08's "Jessica" is
    `cgSgspJ2msm6clMCkdW9`.
  - The guide's sidekick is Anthropic's Clawd: ask before drawing it.
- **A bare link with no instruction (a GitHub repo, a tool) = read it, say in plain words what it does and what it would
  do for his reels, then offer numbered options** (add as a shared skill / use it now on a clip / just your opinion).
  He answered "Add it as a shared skill" in one line. [reanimate]
- **Importing an outside Claude skill:** copy only its skill folder into `.claude/skills/<name>/` with its LICENSE,
  keep the upstream text, put a "Vibe editing house rules" section at the top (what overrides what, where work goes,
  the tested numbers), patch the code as little as possible and mark each patch in a comment, gitignore its
  `node_modules/`, install it from the start-up hook in the background with an `.ok` file, add a video-specific test
  example inside the skill, then rerun setup and the example from a fresh copy before pushing. Recipe:
  `.claude/skills/reanimate/` (setup.sh, lib.ts `chromiumExecutable()`, vibe/). [reanimate]
- **Tools that pin their own Playwright** (reanimate wants 1.64.1; the container has 1.63 and Chromium build 1243)
  fail with "Executable doesn't exist". Pass `executablePath: "/opt/pw-browsers/chromium"` (a symlink to the newest
  build) instead of downloading a browser. Bun 1.4 is preinstalled; npm packages that download binaries from GitHub
  releases (ffmpeg-static) install fine through the proxy. [reanimate]
- **Imported skills packs follow the reanimate recipe (2026-11-24):** he asked to import charlie947's whole
  motion graphics pack. Copy each skill with its LICENSE, put a marked "Vibe editing house rules" block at the top of
  every SKILL.md plus one long house-rules file (`docs/library/motion-graphics-skills/HOUSE-RULES.md`), replace their
  installs and renderers with ours (`tools/seek_render.mjs` for `window.seek` pages), build and render one tested
  example, and only then write the numbers into the rules. skills.sh pages don't resolve from this container; the
  GitHub repo behind them clones fine. [mg-pack]
- **Local Mac sessions (2026-11-27).** No cloud proxy here: ElevenLabs calls get 401 until the user stores a key on
  the Mac. Built on reel-24 (2026-12-03): the key lives in `~/.config/elevenlabs/key` (chmod 600) or
  `$ELEVENLABS_API_KEY`, read by `tools/eleven_key.py` (`headers()`, `curl_config()` for `curl -K -`); Scribe uses it.
  Being signed in on the website is not enough: he must create an API key. Save it with a hidden `read -s` script
  run in a Terminal panel tab (a `!` command in the message box can't take typed input). His first paste went in
  twice (102 chars, "Invalid API key"): a real key is `sk_` + 48 chars. A key without user_read gets 401 on
  /v1/user/subscription but works for Scribe and Music, so test with the real call. [r24] Codex: the account has device code sign-in
  off, so use plain `codex login` (browser). Tools installed to `~/.local/bin` (codex, yt-dlp, ffmpeg from
  imageio-ffmpeg; there is no ffprobe, use `ffmpeg -i`) and `mlx-whisper`. The gh account signed in here (seraphae-frogg) could not push on reel-18; on reel-20 (2026-11-29) `git push` worked. [r18][r20]
- **Panel pages on the Mac without Node (reel-20):** headless Chrome per frame (`projects/reel-20/work/render_panel.py`,
  frames named by index, 8 in parallel, about 1 s per frame) and a compose copy that reads PNG frames (`panel_dir`,
  `matte_dir`). Matte only the frames a `behind` scene needs with `tools/style_study/mac_matte.swift` (92 frames, 16 s).
  `data-cam` / `data-keys` are JSON: write 0.98, never .98, or the whole page stays black. [r20]
- **Headless Chrome can hang on one frame (reel-20):** one screenshot stalled 10 minutes and held the whole panel render.
  Give every Chrome call a timeout and retry once (`projects/reel-20/work/render_panel.py`). [r20]
- **Zscaler on the local Mac breaks TLS for Python tools (reel-18).** yt-dlp and Python urllib fail with "self-signed
  certificate in certificate chain". Export the Mac's trusted roots once (`security find-certificate -a -p` for
  `/Library/Keychains/System.keychain` and `SystemRootCertificates.keychain` into a .pem), then run with
  `SSL_CERT_FILE=<pem>` (and `--compat-options no-certifi` for yt-dlp). Never use `--no-check-certificate`.
  Pinterest pins download with yt-dlp at most 720x1280; YouTube best 1080p comes as VP9 (convert to H.264 for
  QuickTime and Premiere). [r18]
- **Codex image generation on the local Mac (reel-18).** The standalone `codex` binary also needs
  `codex-code-mode-host` from the same release next to it in `~/.local/bin`, or every image fails with "image tool
  host is unavailable". In background scripts give `codex exec` `< /dev/null`, or it waits forever on "Reading
  additional input from stdin". About 45 s per image. Script: `projects/reel-18/work/codex_images.sh`. [r18]
- **No Node on the local Mac:** `tools/seek_render.mjs` and the web kits can't run; a Python compositor (Pillow +
  OpenCV, `projects/reel-18/work/render2.py`) rendered 1080x1920 drafts at about 25 fps. [r18]
- **Fonts in this container:** github raw and fonts.gstatic downloads failed; `npm pack @fontsource/<font>` gives
  the woff2 files. Node scripts load Playwright with `createRequire` from `$(npm root -g)`, and pages that use
  local fonts must be written to an html file and opened with `goto` (setContent with file:// URLs loads nothing). [r28]
- My first wait-for-sign-in loop used `grep -i "logged in"`, which also matches "Not logged in", so it ended at once.
  Match the success text exactly ("Logged in using"). [codex]
- Set up Codex without writing a CLAUDE.md rule, so the next session told him it needed an API key. Write the rule the
  same day as any new tool. [codex]
- reel-04: scaffold `.gitignore` kept scripts and paid audio out of git until noticed; piped a build into `head`
  and killed it; reused a stills folder so old frames confused a check; let x264 pass logs into git. [r04]
- Mixed units in `openverse_sfx.py`: the hit / swell thresholds compared 10 ms frames against millisecond numbers, so a
  1.6 s riser came out as "swoosh". Caught by testing the measurement on generated sounds of known shape (ffmpeg
  `anoisesrc` + `afade`: a sharp hit, a 0.2 s swoosh, a 1.6 s riser). Always test analysis code on synthetic inputs
  with a known answer before trusting it on real files. The BPM estimate can come out double (hip hop read as 154,
  really about 77): read it as "or half". [openverse]
- reanimate setup: patched `setup.sh` with Python `s.replace(old, new)` where `old` came out as an empty string, which
  inserts `new` between every character and wrecked the file. For small files, rewrite the whole file with a heredoc;
  when replacing in Python, `assert old in s and old` first. A frame comparison's auto-align also hid a 0.33 s timing
  error by shifting the clone 15 frames: when both sides start at t = 0, compare with a fixed offset and always read
  the offset the report prints. [reanimate]
