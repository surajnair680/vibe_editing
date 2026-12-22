"""Rough cut plan -> work/cut_plan.json. In/out from the isolated voice envelope (10 ms) and frame strips (edge_sheet.py).
Dropped: 9.2 noise, 39.2 "is study mein ek...", four false starts of "There was this study" (47.9 to 57.6), the slip
"na testosterone badha" (64.8), take 1 of the testosterone line (68.4, mic drops on "badha"), all laptop reading."""
import json
FPS = 30
S = [(1.94, 6.60, "If you eat soy chunks as a man, tumhara female hormone badh jaayega aur tum aurat ban jaoge."),
     (11.14, 13.17, "Ye cheez agar tumhare trainer ne tumhe bola,"),
     (13.50, 14.95, "then your trainer is a piece of..."),
     (59.08, 62.43, "There was this study where they made this man consume soy"),
     (62.76, 63.62, "throughout the year."),
     (72.24, 75.17, "Unka na testosterone kam hua, na estrogen badha. (take 2)"),
     (81.18, 86.23, "Mere transformation ke starting se hi main bahut saara soy chunks kha raha hoon mera protein intake fulfill karne ke liye."),
     (88.45, 92.05, "In the end, did I turn into a female? I mean, you can be the judge."),
     (102.03, 105.62, "Let's just focus on more important things like training hard and being consistent."),
     (105.95, 107.00, "See you in the next one.")]
segs, f = [], 0
for a, b, t in S:
    i, o = round(a * FPS), round(b * FPS)
    segs.append({"src_in": i / FPS, "src_out": o / FPS, "edit_in": f / FPS, "text": t}); f += o - i
json.dump({"fps": FPS, "length": f / FPS, "segments": segs}, open("work/cut_plan.json", "w"), indent=1, ensure_ascii=False)
json.dump({"parts": ["raw/take1.mp4"], "offsets": [0], "length": 113.8667}, open("work/parts.json", "w"))
for s in segs: print(f"{s['edit_in']:6.2f}  {s['src_in']:.2f}-{s['src_out']:.2f}  {s['text']}")
print("length", round(f / FPS, 2))
