# Animation

- Something changes every 0.5-1 s, on a spoken word. 34 % of scenes are under 0.5 s; long scenes (16 % over 4 s) are
  one canvas that builds per word while the camera moves.
- Entrances: rise (fade + 14 px up, 0.25 s, easeOutCubic), pop (scale 0.9 to 1 with a slight overshoot, 0.3 s), blur-in
  (10 px to 0, 0.3 s), wipe for doc lines (0.3 s, 0.04-0.1 s stagger), type-on for UI and object labels (30 ms per letter).
- Trackers: upcoming items blurred 8 px at 40 % opacity; the active one sharp, scale 1.04, red tab; done items 55 %.
- Camera: slow push (scale 1 to 1.1 over a scene), slides along timelines and arcs, whip moves on hero objects
  (0.2 s, motion blur), pull back to show the whole object at a recap.
- Counters ease out (followers 6k to 44k). Lines draw left to right. Needles swing with a small overshoot.
- Cuts are hard. Bursts: one image per word for 1-3 s (hooks, lists, B-roll).
- Never: bounce, spin, glitch, confetti, emoji, more than one red focus at a time, two accents in one title.
All of this is in kit/stage.js (data-in / data-anim / data-states / data-cam / data-count).
