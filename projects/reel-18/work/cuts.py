# Source in/out points (seconds) for reel-18, placed from the 10 ms voice envelope
# (work/audio/env10ms.npy), not Whisper word times (those run 0.2 to 0.7 s early here).
PIECES = [
    ("p1",  209.95, 224.85),  # Chris: "It just takes work ... it just cares that it gets done."
    ("p2",  313.75, 322.82),  # "And I hear the same thoughts ... makes me sick to even say that."
    ("p3a", 332.18, 335.45),  # "One that is probably the most common is: I will do what is required."
    ("p3b", 339.18, 350.95),  # "And this work needs doing ... no one else is going to do it."
    ("p4a", 374.30, 378.30),  # "And the second one is: but I'll know." (+ part of the pause)
    ("p4b", 379.60, 394.40),  # "And so like, even if it does go well ... could have done better."
    ("p5",  397.63, 402.74),  # "I've never regretted working harder. Ever. Not once."
]

# 9:16 crop: 608x1080 window from the 1920x1080 source, left edge x per piece (placed by eye on
# gridded frames, work/frames/grid.jpg), scaled to 1080x1920.
CROP_W = 608
CROP_X = {"p1": 310, "p2": 921, "p3a": 896, "p3b": 860, "p4a": 910, "p4b": 896, "p5": 896}

# Snap every in/out to the source's 30 fps frame grid so picture and sound cut at the same instant
# (unsnapped points made the video 0.15 s shorter than the voice in the first v1 render).
FPS = 30
PIECES = [(n, round(s * FPS) / FPS, round(e * FPS) / FPS) for n, s, e in PIECES]
