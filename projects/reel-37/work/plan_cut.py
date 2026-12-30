"""reel-37 rough cut -> work/cut_plan.json. In/out points read off the isolated voice envelope (10 ms steps):
about 2 frames before the onset, out once the word has decayed to the floor. One take of every line.
Dropped: mic click at 2.34, 10.0-17.2 reading, first "withering away" take (25.3-28.7), first "please try them"
(53.5-55.1, looking down; the retake looks at camera). Trims from the timeline page: work/timeline_edits.json."""
import json, os
FPS = 30
K = [(2.43, 7.42, "I don't like to lift weights. Are there any alternatives? I am just not interested in lifting weights."),
     (8.12, 9.98, "Don't worry, काफी अच्छे alternatives हैं।"),
     (17.25, 18.10, "जैसे कि..."),
     (20.85, 22.25, "You can die earlier"),
     (22.90, 24.62, "because non-lifters die sooner."),
     (29.52, 33.75, "You can have low confidence because you look like you're withering away into oblivion."),
     (34.42, 36.68, "Another alternative is to have high blood sugar."),
     (37.97, 40.65, "Another alternative is to have high blood pressure."),
     (41.47, 42.64, "You can be skinny fat."),
     (43.39, 44.67, "You can have bad sleep."),
     (45.07, 46.33, "You can have a slow brain."),
     (46.86, 48.27, "You can have weak bones,"),
     (48.81, 50.62, "and you can fall easily when you are old."),
     (51.27, 53.23, "अगर यह सब alternatives तुम्हें अच्छा लगा,"),
     (57.94, 60.18, "Please try them and let me know how you feel."),
     (60.88, 62.10, "See you in the next one.")]
ed = json.load(open("work/timeline_edits.json")).get("cuts", {}) if os.path.exists("work/timeline_edits.json") else {}
segs, t = [], 0
for k, (a, b, txt) in enumerate(K):
    e = ed.get(f"c{k+1:02d}", {})
    if e.get("deleted"): continue
    fa, fb = round(e.get("src_in", a) * FPS), round(e.get("src_out", b) * FPS)
    segs.append({"src_in": fa / FPS, "src_out": fb / FPS, "edit_in": t / FPS, "text": txt}); t += fb - fa
json.dump({"fps": FPS, "length": t / FPS, "segments": segs}, open("work/cut_plan.json", "w"), indent=1, ensure_ascii=False)
print(len(segs), "pieces,", round(t / FPS, 2), "s")
