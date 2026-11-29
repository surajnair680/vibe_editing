"""Builds plan/plan.html: the reel-20 planning table with a cordia reference frame and our cut's frame per row.
Images from plan/img/ are embedded as data URIs. Run: python3 plan/build_page.py"""
import base64, html
from pathlib import Path

HERE = Path(__file__).resolve().parent


def img(name):
    return "data:image/jpeg;base64," + base64.b64encode((HERE / "img" / f"{name}.jpg").read_bytes()).decode()


ROWS = [
    # n, start, end, words, layout, type no, type name, on screen, cordia ref caption
    (1, 0.00, 2.30, "If Apple were like everyone else,", "title", "04", "Title over A-roll",
     "Frame 1: small lead-in <i>if apple were like</i> + huge 2-line serif caps <b>EVERYONE / ELSE</b> on his chest.",
     "r04 at 41.6 s: small lead-in, one huge serif caps word on the chest"),
    (2, 2.30, 4.61, "a marketing message from them might sound like this.", "panel", "09", "Photo card + name",
     "He shrinks into a photo card on light paper. Caps label <b>SIMON SINEK, TEDx 2009</b>; under it "
     "<i>how leaders <em>inspire</em></i> in sans + italic serif.",
     "r02 at 12.0 s: name label, flat photo, sans + italic serif line"),
    (3, 4.61, 6.20, "We make great computers.", "panel", "18", "Typed question",
     "The boring ad: a cursor types <b>WE MAKE GREAT / COMPUTERS</b> in a plain outline box.",
     "r07 at 25.5 s: condensed serif caps typed with a cursor on light paper"),
    (4, 6.20, 9.94, "They're beautifully designed, simple to use, and user-friendly.", "panel", "19", "Metaphor object",
     "The golden circle appears, camera on the outer WHAT ring. Grey marker writes <b>beautiful</b> (6.50), "
     "<b>simple</b> (7.50), <b>user-friendly</b> (8.62) around it. The WHY centre sits empty and grey.",
     "r18 at 11.0 s: one object that is the idea, on light paper. Second frame: r18 checklist, marker words on lines"),
    (5, 9.94, 11.00, "Want to buy one?", "full", "07", "Full A-roll",
     "Talking head, small caption <b>want to buy one?</b>",
     "r17 at 13.5 s: talking head, one small white caption on the chest"),
    (6, 11.00, 12.80, "Meh.", "title", "04", "Title over A-roll",
     "Huge <b>MEH.</b> lands on his chest at 12.00, no lead-in.",
     "r07 at 28.8 s: punch word alone, huge, over the chest"),
    (7, 12.80, 15.20, "Here's how Apple actually communicates.", "panel, dark", "16", "Dark glow title",
     "The turn. Dark paper with only the text <b>HERE'S HOW APPLE / COMMUNICATES</b> in yellow glow caps. "
     "Nothing else on screen (your note).",
     "r09 at 7.0 s: yellow glow caps on dark paper (we use the glow text only, no head sticker)"),
    (8, 15.20, 17.40, "Everything we do,", "full", "07", "Full A-roll",
     "Talking head, caption <b>everything we do</b>.",
     "r10 at 5.0 s: calm A-roll hold, small caption"),
    (9, 17.40, 20.10, "we believe in challenging the status quo.", "panel", "19", "Metaphor object",
     "Back to the circle. The camera glides into the centre, <b>WHY</b> fills red, marker writes "
     "<b>challenge the status quo</b> inside it (lands 18.82).",
     "r14 at 25.0 s: the same metaphor carried through the section, labels on it"),
    (10, 20.10, 22.87, "We believe in thinking differently.", "behind", "06", "Word behind the speaker",
     "Cream caps <b>THINK</b> (21.02) then <b>DIFFERENT</b> (21.94) behind his head; he stays in front.",
     "r18 at 45.8 s: huge cream word in the top third, speaker in front of it"),
    (11, 22.87, 25.00, "We just happen to make great computers.", "panel", "19", "Metaphor object",
     "The circle pulls back to all three rings. A red arrow draws from WHY out through HOW to WHAT; "
     "<b>great computers</b> lands last on the outer ring (23.98).",
     "r20 at 12.5 s: the metaphor shown whole, with what goes into it"),
    (12, 25.00, 26.02, "Want to buy one?", "full", "07", "Full A-roll",
     "Talking head, same caption as row 5: <b>want to buy one?</b> Now it works.",
     "r17 at 13.5 s: talking head, one small white caption"),
    (13, 26.02, 28.43, "People don't buy what you do, they buy why you do it.", "title", "05", "Spaced word build",
     "Spaced small caps build on his chest as spoken: <b>PEOPLE DON'T BUY / WHAT YOU DO / THEY BUY</b>, then one "
     "big red serif <b>WHY</b> lands at 27.56. Fade to black.",
     "r16 at 49.6 s: small spaced words, then one big serif word"),
]

LAYOUT_TAG = {"title": "Title on A-roll", "panel": "Paper", "panel, dark": "Dark paper", "full": "A-roll",
              "behind": "Behind him"}

TOTAL = 28.43
bar = []
for n, a, b, *_r in ROWS:
    lay = _r[1]
    bar.append(f'<a class="seg seg-{lay.replace(", ", "-")}" href="#row{n}" style="flex:{b - a:.2f}" '
               f'title="{n}. {a:.2f} to {b:.2f} s">{n}</a>')

cards = []
for n, a, b, words, lay, tno, tname, screen, refcap in ROWS:
    extra = ""
    if (HERE / "img" / f"ref{n}b.jpg").exists():
        extra = f'<img class="ref2" src="{img(f"ref{n}b")}" alt="cordia numbered checklist reference" loading="lazy">'
    cards.append(f"""
<article class="row" id="row{n}">
  <div class="meta">
    <div class="num">{n:02d}</div>
    <div class="time">{a:05.2f} to {b:05.2f} s <span>({b - a:.2f} s)</span></div>
    <blockquote>&ldquo;{html.escape(words)}&rdquo;</blockquote>
    <div class="chips"><span class="chip chip-{lay.replace(', ', '-')}">{LAYOUT_TAG[lay]}</span>
      <span class="chip type">Type {tno} &middot; {tname}</span></div>
    <p class="screen">{screen}</p>
  </div>
  <figure class="shot">
    <div class="frames">{extra}<img src="{img(f'ref{n}')}" alt="cordia reference: {tname}" loading="lazy"></div>
    <figcaption><b>cordia</b> {refcap}</figcaption>
  </figure>
  <figure class="shot ours">
    <div class="frames"><img src="{img(f'our{n}')}" alt="reel-20 raw cut frame at this time" loading="lazy"></div>
    <figcaption><b>our cut now</b> raw frame, before graphics</figcaption>
  </figure>
</article>""")

page = f"""<title>reel-20 Cordia Plan</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&display=swap">
<style>
/* Layout: an editor's planning board on cordia's own paper. Strip of the 28 s timeline on top, then one row per beat:
   notes left, cordia's frame and our frame side by side as phone-shaped cards. */
:root {{
  --paper: #e4e3df; --card: #f1f0ec; --ink: #1f1e1d; --grey: #5b5c5a; --rule: #c9c7c1;
  --red: #b4302f; --glow: #b08f12; --dark: #1c1b1b;
  --a-roll: #8f8b84; --title: #3d3a37; --behind: #6c5a4e;
  --serif: "Instrument Serif", Georgia, "Times New Roman", serif;
  --sans: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --paper: #1c1b1b; --card: #262524; --ink: #ecebe7; --grey: #a9a7a2; --rule: #3a3836;
  --red: #d8514f; --glow: #f2f066; --dark: #0f0e0e; --a-roll: #6f6b65; --title: #4a4744; --behind: #7d6a5c;
  color-scheme: dark; }} }}
:root[data-theme="dark"] {{
  --paper: #1c1b1b; --card: #262524; --ink: #ecebe7; --grey: #a9a7a2; --rule: #3a3836;
  --red: #d8514f; --glow: #f2f066; --dark: #0f0e0e; --a-roll: #6f6b65; --title: #4a4744; --behind: #7d6a5c;
  color-scheme: dark; }}
* {{ box-sizing: border-box; }}
body {{ background: var(--paper); color: var(--ink); font-family: var(--sans); font-size: 15px; line-height: 1.5; }}
.wrap {{ max-width: 1180px; margin: 0 auto; padding-block: 40px 72px;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }}
header .eyebrow {{ font-size: 12px; letter-spacing: .14em; text-transform: uppercase; color: var(--grey); }}
h1 {{ font-family: var(--serif); font-weight: 400; font-size: clamp(44px, 8vw, 92px); line-height: .92;
  letter-spacing: -.01em; margin: 10px 0 14px; text-transform: uppercase; text-wrap: balance; }}
h1 em {{ color: var(--red); }}
.lede {{ max-width: 64ch; color: var(--grey); margin: 0; }}
.lede b {{ color: var(--ink); font-weight: 600; }}
.timeline {{ margin: 34px 0 10px; }}
.timeline .label {{ display: flex; justify-content: space-between; font-size: 12px; color: var(--grey);
  font-variant-numeric: tabular-nums; margin-bottom: 6px; }}
.bar {{ display: flex; gap: 2px; height: 34px; }}
.seg {{ display: grid; place-items: center; color: #fff; text-decoration: none; font-size: 12px; font-weight: 600;
  border-radius: 3px; min-width: 0; overflow: hidden; }}
.seg:focus-visible, a:focus-visible {{ outline: 2px solid var(--red); outline-offset: 2px; }}
.seg-full {{ background: var(--a-roll); }} .seg-title {{ background: var(--title); }}
.seg-behind {{ background: var(--behind); }} .seg-panel {{ background: var(--red); }}
.seg-panel-dark {{ background: var(--dark); box-shadow: inset 0 0 0 1px var(--rule); }}
.legend {{ display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 12px; color: var(--grey); margin-top: 10px; }}
.legend i {{ display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 6px; vertical-align: -1px; }}
.rows {{ display: grid; gap: 18px; margin-top: 36px; }}
.row {{ display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr) minmax(0, .62fr); gap: 22px;
  background: var(--card); border-radius: 6px; padding: 22px; scroll-margin-top: 16px; }}
.meta {{ min-width: 0; }}
.num {{ font-family: var(--serif); font-style: italic; font-size: 54px; line-height: .9; color: var(--red); }}
.time {{ font-variant-numeric: tabular-nums; font-weight: 600; margin-top: 8px; }}
.time span {{ color: var(--grey); font-weight: 400; }}
blockquote {{ font-family: var(--serif); font-size: 25px; line-height: 1.15; margin: 10px 0 14px; text-wrap: balance; }}
.chips {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.chip {{ font-size: 11.5px; letter-spacing: .06em; text-transform: uppercase; padding: 3px 8px; border-radius: 3px;
  border: 1px solid var(--rule); color: var(--grey); }}
.chip-panel {{ border-color: var(--red); color: var(--red); }}
.chip-panel-dark {{ background: var(--ink); color: var(--paper); border-color: var(--ink); }}
.screen {{ margin: 14px 0 0; max-width: 58ch; }}
.screen b {{ font-weight: 650; }}
.shot {{ margin: 0; min-width: 0; display: flex; flex-direction: column; gap: 8px; }}
.frames {{ display: flex; gap: 8px; }}
.frames img {{ flex: 1; min-width: 0; aspect-ratio: 9 / 16; object-fit: cover; border-radius: 4px; display: block;
  background: var(--dark); box-shadow: 0 1px 0 var(--rule); }}
figcaption {{ font-size: 12.5px; color: var(--grey); line-height: 1.4; }}
figcaption b {{ display: block; color: var(--ink); text-transform: uppercase; letter-spacing: .1em; font-size: 11px; }}
.ours figcaption b {{ color: var(--grey); }}
section.notes {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; margin-top: 44px; }}
.notes > div {{ min-width: 0; }}
h2 {{ font-family: var(--serif); font-weight: 400; font-size: 34px; margin: 0 0 10px; text-transform: uppercase; }}
.notes ul {{ margin: 0; padding-left: 18px; display: grid; gap: 8px; }}
.cues {{ overflow-x: auto; }}
table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
td, th {{ text-align: left; padding: 7px 10px 7px 0; border-bottom: 1px solid var(--rule); vertical-align: top; }}
th {{ font-size: 11px; letter-spacing: .1em; text-transform: uppercase; color: var(--grey); font-weight: 600; }}
td:first-child {{ font-variant-numeric: tabular-nums; white-space: nowrap; }}
footer {{ margin-top: 40px; font-size: 12.5px; color: var(--grey); }}
@media (max-width: 900px) {{
  .row {{ grid-template-columns: minmax(0, 1fr) minmax(0, .6fr); }}
  .meta {{ grid-column: 1 / -1; }}
  section.notes {{ grid-template-columns: minmax(0, 1fr); }}
}}
@media (max-width: 520px) {{
  .row {{ grid-template-columns: minmax(0, 1fr); padding: 16px; }}
  .bar {{ height: 28px; }} .seg {{ font-size: 10px; }}
  .shot.ours .frames img {{ max-width: 60%; flex: 0 0 60%; }}
}}
</style>
<div class="wrap">
<header>
  <div class="eyebrow">reel-20 &middot; Simon Sinek, Start with why &middot; 28.4 s &middot; 1080 x 1920 &middot; edit-like-cordia</div>
  <h1>Start with <em>why</em></h1>
  <p class="lede">His own flip chart, the <b>golden circle</b> (WHY in the middle, HOW, WHAT on the outside), is the
  spine of the reel. The boring ad lives on the outer WHAT ring, Apple's real message starts in the red WHY centre, and
  an arrow draws from the inside out. The one turn, "Here's how Apple actually communicates", is the only dark paper
  beat. Each row shows a cordia frame of the same scene type next to our raw cut at that moment.</p>
</header>

<div class="timeline" aria-label="Timeline of the 13 scenes">
  <div class="label"><span>0.00 s</span><span>28.43 s</span></div>
  <div class="bar">{''.join(bar)}</div>
  <div class="legend"><span><i style="background:var(--title)"></i>Title on A-roll</span>
    <span><i style="background:var(--a-roll)"></i>A-roll</span><span><i style="background:var(--behind)"></i>Word behind him</span>
    <span><i style="background:var(--red)"></i>Light paper</span><span><i style="background:var(--dark)"></i>Dark paper</span>
    <span>A-roll 48 % &middot; paper 52 % &middot; 3 scene changes in the first 5 s</span></div>
</div>

<div class="rows">{''.join(cards)}</div>

<section class="notes">
  <div>
    <h2>To check in the stills</h2>
    <ul>
      <li><b>Caption at y 980, not 1272.</b> His handheld mic runs from about y 1130 to 1700 in the crop, right where the
        default caption sits. y 980 is the free strip between his chin and the mic.</li>
      <li><b>Title contrast.</b> cordia screen-blends off-white titles over dark shirts. His shirt is light salmon, so
        titles go on top normally with a soft dark shadow.</li>
      <li><b>Row 10.</b> The white flip chart sits at the left edge of the crop and could swallow a cream word. Fallback:
        ink-coloured caps.</li>
      <li><b>Ending.</b> WHY lands 0.87 s before the end. Hold the last frame about 0.5 s under the fade so it gets its
        full second.</li>
      <li><b>Assets.</b> Nothing from outside: the photo card and head sticker are frames from the talk, the circle is drawn.
        Credit "Simon Sinek, TEDxPugetSound" in the post caption (TEDx talks are CC BY-NC-ND).</li>
    </ul>
  </div>
  <div>
    <h2>Sound cues</h2>
    <div class="cues"><table>
      <thead><tr><th>Time</th><th>Event</th><th>Sound</th></tr></thead>
      <tbody>
        <tr><td>0.00</td><td>Music in</td><td>Calm modern bed, about 18 dB under the voice</td></tr>
        <tr><td>0.00</td><td>EVERYONE ELSE</td><td>Soft low hit</td></tr>
        <tr><td>2.30</td><td>Into the photo card</td><td>Paper slide</td></tr>
        <tr><td>4.61</td><td>Typing</td><td>Soft keyboard ticks</td></tr>
        <tr><td>6.50 / 7.50 / 8.62</td><td>Marker words</td><td>Marker strokes</td></tr>
        <tr><td>12.00</td><td>MEH.</td><td>Soft low thud</td></tr>
        <tr><td>12.80</td><td>Light to dark</td><td>Air swell into a low thud</td></tr>
        <tr><td>17.40</td><td>Glide into WHY</td><td>Soft cloth whoosh</td></tr>
        <tr><td>22.87</td><td>Arrow draws</td><td>Pencil line</td></tr>
        <tr><td>27.56</td><td>WHY</td><td>Soft boom, the biggest word of the reel</td></tr>
      </tbody>
    </table></div>
  </div>
</section>
<footer>cordia frames are from the edit-like-cordia style study, for reference only. Our frames are from the raw cut
v1 (crop, full screen). Plan source: projects/reel-20/brief.md.</footer>
</div>
"""
(HERE / "plan.html").write_text(page)
print(HERE / "plan.html", round(len(page) / 1024), "KB")
