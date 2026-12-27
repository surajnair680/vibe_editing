"""python3 versions/work/resound.py file speed : new sound under a finished picture (picture copied bit for bit), then level of voice+music vs the original in mono, 100 ms steps."""
import subprocess,sys,numpy as np,os
f,sp=sys.argv[1],float(sys.argv[2]); n=int(subprocess.run(f'ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 {f}',shell=True,capture_output=True,text=True).stdout.strip().strip(','))
t=f[:-4]+'_tmp.mp4'; subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-i','work/audio/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'rubberband=tempo={sp}:pitch=1:formant=preserved:pitchq=quality:channels=together,volume=1.2dB,alimiter=limit=0.76:level=0:latency=1,apad','-t',f'{n/30:.4f}','-c:a','aac','-b:a','256k','-movflags','+faststart',t],check=True); os.replace(t,f)
pcm=lambda f:np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} -ac 1 -ar 16000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
a,o=pcm(f),pcm('work/audio/mix.wav'); db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-4); d=np.array([db(a[int(t*16000):int((t+.1)*16000)])-db(o[int(t*sp*16000):int((t+.1)*sp*16000)]) for t in np.arange(0,n/30-.2,.1)])
print(f[-14:],'mono level vs original per 100 ms: middle %.1f dB, biggest drops %s'%(np.median(d),np.round(np.sort(d)[:5],1)))
