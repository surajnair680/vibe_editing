"""python3 work/mix_check.py <previous music stem>   how much louder the music got, and voice over music in the speech range"""
import soundfile as sf,numpy as np,scipy.signal as ss,sys,json
S='work/audio/_stem_';m,sr=sf.read(S+'music.wav');v,_=sf.read(S+'voice.wav');o,_=sf.read(sys.argv[1]);r,_=sf.read('work/cut/voice.wav')
m,v,o=m.mean(1),v.mean(1),o.mean(1);r=r if r.ndim==1 else r.mean(1)
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);act=20*np.log10(np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same'))+1e-9)>-30
T=np.arange(len(v))/sr;z=act&(T>12.2)&((T<32.5)|(T>36))
print('music vs previous: %.1f dB, voice level now %.1f'%(db(m[T>36])-db(o[T>36]),db(v[act])))
for a,b,n in((30,150,'bass'),(300,900,'low mid'),(1000,4000,'speech clarity')):
    f=ss.butter(4,[a,b],'band',fs=sr,output='sos');V,M=(ss.sosfiltfilt(f,x) for x in(v,m));print(n,'voice over music %.1f dB'%(db(V[z])-db(M[z])))
w=sorted((db(V[int(max(0,p['s'])*sr):int(p['e']*sr)])-db(M[int(max(0,p['s'])*sr):int(p['e']*sr)]),p['t']) for p in json.load(open('work/phrases.json')));print('tightest phrases',[(round(float(a),1),t) for a,t in w[:8]])
e=lambda x:np.sqrt(np.convolve(x**2,np.ones(240)/240,'same'))[::24];a,b=e(r),e(v);k=ss.correlate(b-b.mean(),a-a.mean(),'full');print('voice sync ms',(np.argmax(k)-len(a)+1)*.5)
