"""Builds the Kallaway-style planning table for reel-22 (bulking series episode 1), in the episode 0 format
(reel-13 work/plan/build_plan_page.py) and the series' light-tone look.
Each row: time | spoken | layout | scene type | on screen | episode 0 look | Kallaway reference | current cut.
Kallaway frames are picked by meaning from all 20 studied reels: each frame is shown with what Kallaway says at
that moment (studies/kallawaymarketing/words). Episode 0 stills: reel-13's panel page rendered with
tools/seek_render.mjs into work/plan/ep0/ (photos missing there, so cards show empty).
Run from the project folder: python3 work/plan/build_plan_page.py"""
import base64, glob, html, io, json, os, pathlib, re, subprocess
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
REPO = ROOT.parents[1]
REF = REPO / ".claude/skills/edit-like-kallawaymarketing/references/frames"
WORDS = {os.path.basename(f)[:2]: json.load(open(f)) for f in glob.glob(str(REPO / "studies/kallawaymarketing/words/*.json"))}
EP0 = ROOT / "work/plan/ep0"
CUT = ROOT / "out/reel-22-rough-v1.mp4"

# (start, end, spoken, layout, scene type, on screen, episode 0 still or "", Kallaway frame, needs)
ROWS = [
 (0.00, 2.77, "You think bulking just means eating a lot,", "SPLIT", "2 Word-by-word hook, two cards (hook A)",
  "Title builds word by word: <b>Bulking =</b> <i>eating a lot?</i> Two big cards side by side, rising from below like the episode 0 hook: your flex clip on \"bulking\", your eating clip on \"eating a lot\".",
  "t00002.png", "09-before-after/09_s017_025.57.jpg", "B-roll: you flexing, you eating"),
 (2.77, 4.90, "but that's only one of four steps,", "SPLIT", "5c Tracker, first look",
  "The eating card shrinks and slides into slot 3 of a four step row (<b>Cut</b>, <b>Maintain</b>, <b>Surplus</b>, <b>Mini cut</b>): eating a lot is only one of them. The other three pills appear blurred. Title <b>Bulking has</b> <i>4 steps</i>.",
  "t017.6.png", "05c-tracker-hub/09_s041_104.77.jpg", ""),
 (4.90, 6.03, "and I am on step three.", "SPLIT", "5a Tracker pills",
  "Your flex card drops onto pill 3 <b>Surplus</b>, which gets the red tab, with a small tag: <i>I'm here</i>.",
  "t017.6.png", "05a-tracker-pills/10_s021_037.33.jpg", ""),
 (6.03, 10.60, "Bulking has four steps, and you probably skipped two of them.", "SPLIT", "8 B-roll card + tracker (hook B)",
  "Your flex clip in a big card on the left, the four pills stacked on the right, landing one by one on \"four steps\". On \"skipped two\" pills 1 and 2 fade to grey with a small <i>skipped?</i> tag. No red strike-throughs.",
  "t017.6.png", "14-audience-icons/01_s009_015.64.jpg", "B-roll: you flexing (a different moment from row 1)"),
 (10.60, 12.17, "The first one isn't eating more; it's the opposite.", "FULL", "21 Full A-roll beat",
  "Stays on your face, full screen: the one place you talk to camera full size, on the punch word. Caption <i>the opposite.</i> with the accent in red.",
  "", "21-full-aroll/03_s013_047.38.jpg", ""),
 (12.17, 14.05, "I am two months into a bulk,", "SPLIT", "16 Line path (hook C)",
  "Title <b>Two months</b> <i>in</i>. A line draws from <b>Day 1</b> to a red dot <b>Day 60, today</b>, with your physique photo now in a rounded card at the dot.",
  "t041.5.png", "16-line-path/01_s040_107.76.jpg", "Your physique photo now (face showing)"),
 (14.05, 16.90, "and I did not start by eating more.", "SPLIT", "16 Line path, the twist",
  "The camera slides back past Day 1: before the bulk the line first dips down (a cut), then turns up. Tag on the dip: <i>first, a cut</i>.",
  "t041.5.png", "16-line-path/02_s039_055.06.jpg", ""),
 (16.90, 19.73, "This is episode one of bulking till I look like an anime villain.", "SPLIT", "8 Series card",
  "Series card in the episode 0 look: small <b>Episode 1</b> badge, title <b>Bulking until I look like</b> / an <i>anime villain</i>. You on the left, Toji on the right, the same pairing that ended episode 0.",
  "t00008.png", "02-word-by-word-hook/16_s003_001.37.jpg", "Toji image (the ones from episode 0), your physique photo"),
 (19.73, 22.57, "Step one is a cut to get as lean as possible.", "SPLIT", "5b Tracker + photo",
  "Tracker returns, pill 1 <b>Cut</b> lit. Your physique photo from your last cut in a big card with a slow parallax push, and a red tag with a leader line to your waist: <i>as lean as possible</i>.",
  "t017.6.png", "05b-tracker-hero-object/02_s012_011.01.jpg", "Your physique photo from your last cut (face showing)"),
 (22.57, 24.50, "You will gain some fat on a bulk,", "BROLL", "20 Full-screen B-roll",
  "Your B-roll full screen (training or something you do), 2 to 3 word captions running.",
  "", "20-broll-burst/10_s013_012.58.jpg", "B-roll: you training or doing something"),
 (24.50, 26.43, "So start with less of that fat.", "SPLIT", "10 Gauge",
  "Two body fat bars side by side. Both fill up by the same amount during the bulk: the one that starts high ends in the red, the one that starts low ends still lean. Title <b>Start</b> <i>lean</i>.",
  "t046.9.png", "10-graph-gauge/09_s025_063.31.jpg", ""),
 (26.43, 29.77, "Because less body fat means high insulin sensitivity.", "SPLIT", "8 Photo + gauge",
  "The same cut photo from row 9 on the left, a dial on the right: the needle swings up to <b>High</b>. Title <b>Less fat =</b> <i>insulin sensitivity</i>, small label so a child gets it: <b>your body uses food better</b>.",
  "t046.9.png", "15-brain/14_s027_076.12.jpg", "(same cut photo as row 9)"),
 (29.77, 34.63, "And high insulin sensitivity means more calories will be used to build muscle and not fat.", "SPLIT", "17 Metaphor",
  "Calories pour in from the top and split between two manga ink jars, <b>Muscle</b> and <b>Fat</b>. The Muscle jar fills (red), the Fat jar barely moves (grey).",
  "t015.2.png", "17-metaphor/17_s024_040.58.jpg", "Codex manga: two jars"),
 (34.63, 36.38, "Step two is maintenance.", "SPLIT", "5d Tracker, step number",
  "Tracker returns, pill 2 <b>Maintain</b> lit, big <b>2</b>.",
  "t017.6.png", "05d-tracker-arc/04_s013_036.08.jpg", ""),
 (36.38, 38.53, "Eat just enough to keep your weight the same.", "BROLL", "20 Full-screen B-roll",
  "Your B-roll full screen, captions running, <i>the same</i> in red.",
  "", "20-broll-burst/02_s056_079.08.jpg", "B-roll: you doing something"),
 (38.53, 40.77, "Then you slowly push your calories up.", "SPLIT", "10 Graph, steps",
  "Tracker stays on <b>Maintain</b>. Calorie bars week by week: the first ones level (maintenance), then each a little taller than the last, small <b>+100</b> tags on each step.",
  "t046.9.png", "10-graph-gauge/16_s017_016.27.jpg", ""),
 (40.77, 44.10, "Step three is surplus, eating more than you burn.", "SPLIT", "5c Tracker + metaphor + B-roll",
  "Tracker returns, pill 3 <b>Surplus</b> lit. A manga ink balance scale tips to <b>Eat</b> over <b>Burn</b>. On \"eating more\" cards of you eating and food clips slide in beside it, about 0.8 s each.",
  "t017.6.png", "05c-tracker-hub/09_s023_060.77.jpg", "Codex manga: balance scale; B-roll: you eating; food clips"),
 (44.10, 45.10, "That's where I am right now.", "BROLL", "20 Full-screen B-roll",
  "Your B-roll full screen, caption <i>right now.</i>",
  "", "20-broll-burst/10_s013_012.58.jpg", "B-roll: you doing something"),
 (45.10, 47.57, "That extra is the fuel for building muscle.", "SPLIT", "8 B-roll card + gauge",
  "Your hard training clip big in the middle; a fuel gauge tag in its corner climbs to <b>F</b> on \"fuel\". Title <b>Extra =</b> <i>fuel</i>.",
  "t015.2.png", "17-metaphor/01_s034_094.48.jpg", "B-roll: you training hard"),
 (47.57, 49.63, "But how do you know it's actually muscle?", "BROLL", "20 Full-screen B-roll",
  "Your B-roll full screen, caption <i>actually muscle?</i>",
  "", "20-broll-burst/02_s056_079.08.jpg", "B-roll: you doing something"),
 (49.63, 51.60, "Every week your lifts should go up.", "SPLIT", "10 Graph",
  "Title <b>Lifts</b> <i>go up</i>. A plain line climbs week by week (W1 to W8), no numbers, plates stacking on a small barbell as it rises.",
  "t046.9.png", "10-graph-gauge/01_s016_033.56.jpg", ""),
 (51.60, 55.77, "I also track measurements and body weight, and ideally, these should go up too.", "SPLIT", "18 Carousel, three cards",
  "Three cards in a row: the lift line from row 21 (small), your measuring clip on \"measurements\", your weigh-in clip on \"body weight\". On \"go up too\" a green up arrow lands on each (green only means growth).",
  "t015.2.png", "18-listicle-carousel/03_s028_069.71.jpg", "B-roll: you stepping on a scale, you taking a measurement"),
 (55.77, 59.97, "Step four is a mini cut around month six to drop the body fat I have gained.", "SPLIT", "5a Tracker + line",
  "Tracker returns, pill 4 <b>Mini cut</b> lit. Then a months line 0 to 6: body fat creeps up, and at <b>Month 6</b> it dips. Tag <i>mini cut</i>.",
  "t049.6.png", "05a-tracker-pills/01_s007_010.60.jpg", ""),
 (59.97, 61.80, "Then back to step three.", "SPLIT", "13 Loop recap",
  "All four pills lit together, an arrow loops from <b>Mini cut</b> back to <b>Surplus</b>: the cycle.",
  "t017.6.png", "13-orbit/07_s051_114.00.jpg", ""),
 (61.80, 62.80, "Let's see how far it takes me.", "BROLL", "20 Full-screen B-roll",
  "Your B-roll full screen, captions running.",
  "", "20-broll-burst/10_s013_012.58.jpg", "B-roll: you doing something"),
 (62.80, 65.50, "Follow me on this journey and see you in the next one.", "SPLIT", "22 CTA card",
  "The episode 0 end card: you and Toji side by side, <b>Follow me on this</b> <i>journey</i> in the red box, then a small <b>Episode 2 next</b>.",
  "t054.9.png", "22-cta/15_s070_104.19.jpg", ""),
]

def thumb(img, w=200, crop_top=None):
    img = img.convert("RGB")
    if crop_top: img = img.crop((0, 0, img.width, int(img.height * crop_top)))
    h = round(img.height * w / img.width); b = io.BytesIO()
    img.resize((w, h), Image.LANCZOS).save(b, "JPEG", quality=74)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

def frame_at(t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(CUT), "-frames:v", "1", "-vf", "scale=216:-2",
                          "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    return thumb(Image.open(io.BytesIO(raw)))

def kal_said(ref):
    m = re.match(r"(\d\d)_s\d+_(\d+\.\d+)", os.path.basename(ref)); r, t = m.group(1), float(m.group(2))
    return " ".join(w["w"] for w in WORDS.get(r, []) if t - 1.6 <= w["s"] <= t + 1.4), int(r)

def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"

cards = []
for i, (a, b, spoken, lay, typ, screen, ep0, ref, need) in enumerate(ROWS, 1):
    said, reel = kal_said(ref)
    ep0_fig = (f'<figure><img src="{thumb(Image.open(EP0 / ep0), crop_top=0.74)}" alt="Episode 0 look"><figcaption>Episode 0 look</figcaption></figure>'
               if ep0 else '<figure class="none"><div>{"Your B-roll,<br>full screen" if lay == "BROLL" else "Full screen,<br>no graphic"}</div><figcaption>Episode 0 look</figcaption></figure>')
    cards.append(f"""
<article class="row {lay.lower()}">
  <div class="meta"><span class="num">{i:02d}</span><span class="time">{ts(a)} to {ts(b)}</span><span class="dur">{b - a:.1f} s</span><span class="lay">{lay}</span></div>
  <div class="words"><p class="spoken">"{html.escape(spoken)}"</p><p class="type">{html.escape(typ)}</p>
    <p class="screen">{screen}</p>{f'<p class="need">Needs: {html.escape(need)}</p>' if need else ''}</div>
  <div class="pics">{ep0_fig}
    <figure><img src="{thumb(Image.open(REF / ref))}" alt="Kallaway reference"><figcaption>Kallaway, reel {reel}<span class="said">"{html.escape(said)}"</span></figcaption></figure>
    <figure><img src="{frame_at((a + b) / 2)}" alt="Your cut"><figcaption>Your cut now</figcaption></figure></div>
</article>""")

split = sum(r[1] - r[0] for r in ROWS if r[3] == "SPLIT"); tot = ROWS[-1][1]
runs, cur = [], 0.0
for r in ROWS:
    cur = cur + r[1] - r[0] if r[3] == "SPLIT" else (runs.append(cur) or 0.0)
runs.append(cur)
bar = "".join(f'<span class="seg {r[3].lower()}" style="flex:{r[1] - r[0]:.2f}"></span>' for r in ROWS)

page = f"""<title>Reel-22 Planning Table</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Permanent+Marker&display=swap">
<style>
/* VOICE work: a planning sheet he reviews on his phone, row by row
   IDEA the bulking series' own light-tone look: light grey paper, fading manga screentone, Kallaway red, marker accent
   PICTURE per row three frames side by side: episode 0 look, the Kallaway reference, his cut now
   COLOUR ground #E2E2E1, ink #111, red #E0102A for focus, deep red #8D0003 for tags, green only for growth
   TYPE Inter 800 titles + Inter text, Permanent Marker as the one accent (the series' accent font)
   LAYOUT laptop: meta | words | three frames; phone: meta line, words, then the three frames in a row */
:root{{color-scheme:light;--bg:#E2E2E1;--card:#F4F4F3;--line:#CFCFCD;--ink:#111;--dim:#5F5F5C;--red:#E0102A;--deep:#8D0003;--green:#1E9E50}}
*{{box-sizing:border-box;min-width:0}}
body{{background:var(--bg);background-image:radial-gradient(rgba(0,0,0,.10) 1px,transparent 1.2px);background-size:9px 9px;color:var(--ink);font:15px/1.5 Inter,system-ui,sans-serif;margin:0;overflow-x:clip;padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px));padding-block:28px 64px}}
.wrap{{max-width:1180px;margin:0 auto;display:grid;gap:14px}}
h1{{font-weight:800;font-size:clamp(30px,5vw,46px);line-height:1.05;letter-spacing:-.02em;margin:0}}
h1 em{{font-family:"Permanent Marker",cursive;font-style:normal;font-weight:400;color:var(--deep)}}
.lede{{margin:0;max-width:72ch;color:#333}}
.stats{{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;color:var(--dim);font-variant-numeric:tabular-nums}}
.stats b{{color:var(--ink)}}
.bar{{display:flex;gap:2px;height:14px;border-radius:7px;overflow:hidden}}
.seg.split{{background:#9B9B98}}.seg.full{{background:var(--red)}}.seg.broll{{background:var(--green)}}
.key{{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12px;color:var(--dim)}}
.key span::before{{content:"";display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
.key .k1::before{{background:#9B9B98}}.key .k2::before{{background:var(--red)}}.key .k3::before{{background:var(--green)}}
.row{{display:grid;grid-template-columns:118px minmax(0,1fr) minmax(0,1.15fr);gap:16px;align-items:start;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;box-shadow:0 1px 0 rgba(0,0,0,.05)}}
.row.full{{border-left:4px solid var(--red)}}
.meta{{display:grid;gap:3px;font-size:13px;color:var(--dim);font-variant-numeric:tabular-nums}}
.num{{font-size:24px;font-weight:800;color:var(--ink)}}
.lay{{justify-self:start;font-size:11px;font-weight:600;letter-spacing:.06em;padding:2px 8px;border-radius:999px;border:1px solid var(--line);color:var(--ink);background:#fff}}
.full .lay{{background:var(--red);border-color:var(--red);color:#fff}}
.row.broll{{border-left:4px solid var(--green)}}.broll .lay{{background:var(--green);border-color:var(--green);color:#fff}}
.words p{{margin:0 0 8px}}
.spoken{{font-weight:800;font-size:18px;line-height:1.3!important;letter-spacing:-.01em}}
.type{{font-size:12px;font-weight:600;color:var(--red)}}
.screen{{color:#2A2A2A}}
.screen i{{font-family:"Permanent Marker",cursive;font-style:normal;color:var(--deep)}}
.need{{font-size:13px;color:var(--green);font-weight:600}}
.pics{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}}
figure{{margin:0}}
figure img{{width:100%;display:block;border-radius:10px;border:1px solid var(--line)}}
figure.none div{{aspect-ratio:1080/1420;border-radius:10px;border:1px dashed #A9A9A6;display:grid;place-items:center;text-align:center;font-size:12px;color:var(--dim)}}
figcaption{{font-size:11px;color:var(--dim);margin-top:5px;text-align:center;line-height:1.35}}
.said{{display:block;font-style:italic;color:#444;margin-top:2px}}
.notes{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px}}
.notes h2{{margin:0 0 8px;font-size:18px}}.notes ul{{margin:0;padding-left:18px}}.notes li{{margin-bottom:6px}}
@media(max-width:820px){{.row{{grid-template-columns:1fr}}.meta{{grid-template-columns:auto auto auto auto;align-items:center;justify-content:start;gap:10px}}}}
</style>
<div class="wrap">
  <h1>Reel-22 <em>planning table</em></h1>
  <p class="lede">Bulking series, episode 1, in the episode 0 look (light grey, manga screentone, red key words, marker accent). One row per line of rough cut v1, with all three hooks still in. Version 2 with your notes. Each row shows the episode 0 graphic it borrows from, the Kallaway frame whose moment is closest to what you say (with his words at that moment), and your cut now.</p>
  <div class="stats"><span><b>{tot:.1f} s</b> long</span><span><b>{len(ROWS)}</b> scenes</span><span>Graphics (SPLIT) <b>{split / tot:.0%}</b></span><span>Full screen, you or B-roll <b>{1 - split / tot:.0%}</b></span><span>Longest graphics run <b>{max(runs):.1f} s</b></span></div>
  <div class="bar">{bar}</div>
  <div class="key"><span class="k1">SPLIT: graphic on top, you in the strip with your head popping out</span><span class="k2">FULL: you talking, full screen</span><span class="k3">B-ROLL: your footage full screen</span></div>
  {''.join(cards)}
  <section class="notes"><h2>Footage and photos to send (v2, your notes applied 1 Dec)</h2><ul>
    <li><b>Flexing</b>, two different moments: rows 1 and 3 (one clip), row 4 (another).</li>
    <li><b>Eating</b>: rows 1 and 2, plus a second moment for row 17.</li>
    <li><b>Food footage</b> for row 17: your own clips (a plate being served, a scoop of rice, chicken in a pan), or I search your Adobe Stock and you pick before anything is licensed.</li>
    <li><b>Training hard</b>, row 19: a heavy top set or the last grinding reps.</li>
    <li><b>"Doing something"</b>, rows 10, 15, 18, 20, 25 (5 different clips, 2 to 3 s each is enough): walking into the gym, a warm-up set, meal prep, shaker, packing your gym bag, a walk, at your desk. Any mix works; I'll match each to its line.</li>
    <li><b>Weigh-in and measuring</b>, row 22: stepping on the scale (the number can show), a tape around your arm or waist.</li>
    <li><b>Photos</b>: your physique from your last cut (rows 9 and 12), your physique now (rows 6 and 8), the Toji images from episode 0 (rows 8 and 26). Face showing in your physique photos.</li>
    <li><b>Made by Codex</b> in manga ink, matching episode 0: two jars (row 13), balance scale (row 17).</li>
    <li>Vertical clips are best. Send them in parts under 30 MB; I'll report each one as it lands and keep a "still needed" list.</li>
  </ul></section>
</div>
"""
out = ROOT / "work/plan/planning.html"
out.write_text(page)
print(out, len(page) // 1024, "KB", f"split {split:.1f}/{tot:.1f}, longest run {max(runs):.1f}")
