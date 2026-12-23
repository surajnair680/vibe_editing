#!/bin/bash
# the invented low confidence guy: two pictures of the same person
mkdir -p /tmp/cx_conf && cd /tmp/cx_conf && codex exec --skip-git-repo-check --sandbox workspace-write "Use your image generation tool twice. Both pictures show the SAME invented ordinary Indian man, about 27, clearly an adult, neat short hair, light stubble, slim with thin arms and narrow shoulders (skinny, not ill, not starving), wearing an oversized faded grey gym vest that hangs off him. Photorealistic candid photograph, natural light, real skin texture, 35mm lens, slightly muted warm colours, square 1:1, no text, no logos, no watermark, deadpan humour. His head and body are centred, head near the top, nothing important in the bottom 12 percent.
Picture 1, save as conf1.png: he stands in a busy Indian gym, shoulders slumped forward, arms wrapped around himself, eyes down, very unsure of himself, while two big muscular men train confidently out of focus behind him.
Picture 2, save as conf2.png (use picture 1 as the reference for his face and vest): he sits slumped on a chair at home next to a big potted plant that is completely dried out, brown and drooping, his posture exactly as droopy as the plant, blank sad face, one dry leaf on his shoulder.
Save both in this folder. Do it once, then stop." < /dev/null > log.txt 2>&1
# if it says it could not save them: take the two newest files in ~/.codex/generated_images
cp conf1.png conf2.png "$OLDPWD/assets/codex/" && echo ok || tail -c 400 log.txt
