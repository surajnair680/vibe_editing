"""Captions of the original reel (same words, same chunks, same key words, same times) -> versions/work/data.js for the graphics pages."""
import json,sys,re
sys.path.insert(0,'../../.claude/skills/edit-like-kallawaymarketing/kit'); import compose as K
P=json.load(open('kw_plan.json')); T0=22.30; out=[dict(s=c['s'],e=c['e'],t=c['t'],p=0) for c in json.load(open('work/opening_captions.json'))]
c=K.Captions(json.load(open('work/kw_words.json')),[],P['caption_hold'],(224,16,42)); c.chunk(cuts=[0]+P['cuts'],**P['caption_phrases'])
for i,w in enumerate(c.words):
    n=c.words[i+1]['s'] if i+1<len(c.words) else 1e9; e=n if n-w['e']<c.hold else min(n,w['e']+c.hold)
    ws=w['w'].split(' '); key=-1; best=0
    for j,x in enumerate(ws):
        b=x.strip('.,!?;:"').lower()
        if b not in K.STOP and len(b)>=best: key,best=j,len(b)
    if key>=0: ws[key]=f'*{ws[key]}*'
    out.append(dict(s=round(T0+w['s'],3),e=round(T0+e,3),t=' '.join(ws),p=1))
open('versions/work/data.js','w').write('window.CAPS='+json.dumps(out,ensure_ascii=False)+';\n'); print(len(out)); print(' / '.join(x['t'] for x in out if x['p']))
