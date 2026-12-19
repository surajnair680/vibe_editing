# reel-30 render instructions (Porsche Taycan 4S, silent, 21.4 s)

Raw clips (not in git): ~/Downloads/taycan/IMG_40xx.MOV (32 clips from his Drive folder).
1. `python3 work/build_cut.py`  -> out/rough_v2_master.mp4 (framing, stabilisation, interpolated slow motion, plate + signage blur, stack)
2. `python3 work/style.py`      -> out/styled_v2_video.mp4 (premium grade, TAYCAN 4S title)
   (v3 = v2 with the stack's first frames fixed: `python3 work/splice_stack_v3.py` -> out/styled_v3_video.mp4.
   build_cut.py already holds the fix, so a fresh build + style gives the v3 picture directly.)
3. Final, no audio (his call): libx264 crf 17 (38 MiB, 2 parts at 11 s for sending) and crf 19 one file (24 MiB),
   `-g 30 -keyint_min 30 -sc_threshold 0 -an -movflags +faststart`.
Sound: none in the final. work/mix.py holds the car hum (v2) and the v1 effects, if ever wanted.

Alt version (signs visible, less noise): NOSIGN=1 build_cut.py, then STYLE_V=v2nosign CLEAN=1 style.py, encode as in step 3 (crf 17 = 20 MiB, one file).
