"""Opening text hook, 0:00 to 0:04.9, on screen from frame 1. Position options (his note at 0:00.7 on draft v4).
A top, over the food | B right side, beside his face | C big, behind his head | D red strip under the series band
E his pick (2026-12-23): centred right above his head, him smaller, chicken clear above; caption stays at the top"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
CAP=dict(E=300,A=790,B=320,C=320,D=410)      # caption centre line for each option
W,H=1080,1920; RED=(255,60,76,255); WH=(255,255,255,255); _c={}
def I(sz):
    f=ImageFont.truetype('mg/panel/fonts/Inter-Variable.ttf',sz); f.set_variation_by_name('Black'); return f
def M(sz): return ImageFont.truetype('mg/panel/fonts/PermanentMarker-Regular.ttf',sz)
def line(d,parts,y,x=None,right=None):
    w=sum(f.getlength(t) for t,f,_ in parts); x=(W-w)/2 if x is None and right is None else (right-w if right else x)
    for t,f,c in parts: d.text((x,y),t,font=f,fill=c,anchor='ls'); x+=f.getlength(t)
def build(o):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    if o=='A': line(d,[("You're wasting",I(118),WH)],375); line(d,[('your ',I(118),WH),('PROTEIN',M(142),RED)],515)
    if o=='E': line(d,[("You're wasting",I(104),WH)],942); line(d,[('your ',I(104),WH),('PROTEIN',M(126),RED)],1064)
    if o=='B':
        for t,f,c,y in (("You're",I(92),WH,960),('wasting',I(92),WH,1062),('your',I(92),WH,1164),('PROTEIN',M(84),RED,1268)): line(d,[(t,f,c)],y,x=652)
    if o=='C': line(d,[("You're wasting",I(132),WH)],735); line(d,[('PROTEIN',M(228),RED)],945)
    if o=='D':
        d.rectangle((0,200,W,335),fill=(224,16,42,255)); line(d,[("You're wasting your protein",I(74),WH)],294); return np.array(im).astype(np.float32)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); a=np.array(im.split()[3].filter(ImageFilter.GaussianBlur(14))).astype(np.float32)*2.1
    sh.putalpha(Image.fromarray(np.clip(a,0,205).astype(np.uint8))); sh.alpha_composite(im); return np.array(sh).astype(np.float32)
def draw(o,out,behind):
    if (o=='C')!=behind: return
    if o not in _c: _c[o]=build(o)
    h=_c[o]; a=h[...,3:]/255; out[:]=out*(1-a)+h[...,:3]*a
