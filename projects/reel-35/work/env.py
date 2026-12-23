"""env.py: words with times; then the 10 ms envelope around given spans: env.py a-b a-b ..."""
import json, sys, wave, numpy as np
W=json.load(open('work/words.json')); W=W if isinstance(W,list) else W['words']
k=W[0].keys(); print(list(k))
g=lambda x,*n: next(x[i] for i in n if i in x)
print(' '.join(f"{g(x,'w','word','text')}[{g(x,'s','start'):.2f}-{g(x,'e','end'):.2f}]" for x in W if g(x,'w','word','text').strip()))
w=wave.open('work/audio/take1.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; h=480
n=len(a)//h; db=20*np.log10(np.sqrt((a[:n*h].reshape(n,h)**2).mean(1))+1e-6)
for sp in sys.argv[1:]:
    s,e=map(float,sp.split('-')); i=int(s*100)
    print(sp,' '.join(f'{-db[j:j+2].max():.0f}' for j in range(i,int(e*100),2)))
