"""python3 versions/work/sound.py V2 1.10 : the finished original mix (voice, music, effects) stretched by the version's speed, pitch kept.
Voice is stretched on its own (formants kept), music and effects on theirs, then summed with the original's limiter and loudness."""
import subprocess,sys,numpy as np,soundfile as sf
n,sp=sys.argv[1],float(sys.argv[2]); N=round(1354/sp)*1600; S='work/audio/_stem_'; d='versions/work/tmp/'
if sp==1: import shutil; shutil.copy('work/audio/mix.wav',f'{d}{n}_mix.wav'); print(n,'original mix, untouched'); sys.exit()
def st(k,o): subprocess.run(['ffmpeg','-v','error','-y','-i',f'{S}{k}.wav','-af',f'rubberband=tempo={sp}:{o}','-c:a','pcm_f32le',f'{d}{n}_{k}.wav'],check=True); x,_=sf.read(f'{d}{n}_{k}.wav',always_2d=True); y,_=sf.read(f'{S}{k}.wav',always_2d=True); r=lambda z:np.sqrt((z**2).mean()); x=x*r(y)/r(x); return np.pad(x[:N],((0,max(0,N-len(x))),(0,0)))      # the stretcher turns things down: give every part its own level back
x=st('voice','formant=preserved:pitchq=quality:transients=smooth')+st('music','pitchq=quality:transients=crisp')+st('sfx','transients=crisp'); e=1440; x[-e:]*=np.linspace(1,0,e)[:,None]
sf.write(f'{d}{n}_pre.wav',x.astype(np.float32),48000,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{d}{n}_pre.wav','-af','alimiter=limit=0.84:attack=3:release=60:level=disabled:latency=1','-c:a','pcm_s16le',f'{d}{n}_mix.wav'],check=True)
print(n,N/48000,subprocess.run(['ffmpeg','-hide_banner','-i',f'{d}{n}_mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1].split())
