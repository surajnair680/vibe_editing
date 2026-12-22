"""Print words and voiced regions (10 ms RMS envelope) to choose cut points from sound."""
import json, wave, numpy as np
w=wave.open('work/audio/take1.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; sr=w.getframerate()
h=sr//100; n=len(a)//h; db=20*np.log10(np.sqrt((a[:n*h].reshape(n,h)**2).mean(1))+1e-6)
floor=np.percentile(db,10); print('dur',len(a)/sr,'floor',floor,'p50',np.percentile(db,50),'p95',np.percentile(db,95))
th=floor+10; on=db>th; r=[];i=0
while i<n:
    if on[i]:
        j=i
        while j<n and on[j:j+12].any(): j+=1
        if j-i>4: r.append((i/100,j/100,db[i:j].max()))
        i=j
    else: i+=1
for s,e,m in r: print(f'{s:.2f}-{e:.2f} {m:.0f}',end=' | ')
print()
d=json.load(open('work/words.json')); W=d if isinstance(d,list) else d.get('words',d)
print(' '.join(f"{x.get('word',x.get('text'))}[{x['start']:.2f}-{x['end']:.2f}]" for x in W))
