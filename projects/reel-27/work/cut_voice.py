import numpy as np, soundfile as sf
x,sr=sf.read('take2.wav'); env=np.load('env.npy')
regions=[(2.02,34.95),(43.30,83.66),(96.42,121.85)]
MAXGAP,KEEP=0.60,0.45
pieces=[]
for a,b in regions:
    # find silences (env < -45 dB) longer than MAXGAP inside region; shrink to KEEP
    i0,i1=int(a*100),int(b*100); quiet=env[i0:i1]<-42
    cuts=[];k=0
    while k<len(quiet):
        if quiet[k]:
            j=k
            while j<len(quiet) and quiet[j]: j+=1
            L=(j-k)/100
            if L>MAXGAP and k>0 and j<len(quiet):
                s=(i0+k)/100; mid=s+L/2; rem=L-KEEP
                cuts.append((mid-rem/2,mid+rem/2))
            k=j
        else: k+=1
    t=a
    for c0,c1 in cuts: pieces.append((t,c0)); t=c1
    pieces.append((t,b))
fade=int(0.012*sr); out=[]
for idx,(a,b) in enumerate(pieces):
    seg=x[int(a*sr):int(b*sr)].copy()
    r=np.linspace(0,1,fade)[:,None]
    seg[:fade]*=r; seg[-fade:]*=r[::-1]
    out.append(seg)
y=np.concatenate(out)
# 0.25 s fade-out tail
ft=int(0.25*sr); y[-ft:]*=np.linspace(1,0,ft)[:,None]
sf.write('day66_take2_clean.wav',y,sr,subtype='PCM_24')
print(len(pieces),'pieces, %.2f s'%(len(y)/sr))
for p in pieces: print('%.2f-%.2f'%p)
