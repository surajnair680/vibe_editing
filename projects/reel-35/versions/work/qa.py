"""python3 versions/work/qa.py V2 80_V2_1.10x : checks on the finished file. Pieces run side by side."""
import sys,subprocess,json,cv2,numpy as np,difflib,re; from concurrent.futures import ThreadPoolExecutor
n,name=sys.argv[1:3]; f=f'versions/out/{name}.mp4'; sp=float(name.split('_')[2][:-1]); sys.path[:0]=['work']; import band
def info():
    j=json.loads(subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,width,height,r_frame_rate,duration,nb_read_packets,pix_fmt','-of','json',f],capture_output=True,text=True).stdout)['streams']; return [tuple(s.get(k) for k in ('codec_name','width','height','r_frame_rate','duration','nb_read_packets')) for s in j]
def words():
    subprocess.run(['python3','../../tools/transcribe_elevenlabs.py',f,'-o',f'versions/work/tmp/{n}_words.json'],check=True,capture_output=True)
    g=lambda p:[re.sub(r'[^\w]','',(w.get('w') or w.get('word') or w.get('text')).lower()) for w in (lambda x:x if isinstance(x,list) else x['words'])(json.load(open(p)))]
    a=[w for w in g('versions/work/tmp/orig_words.json') if w]; b=[w for w in g(f'versions/work/tmp/{n}_words.json') if w]
    d=[(a[i:j],b[k:l]) for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if t!='equal']; return f'{len(a)} words in the posted reel, {len(b)} here, differences: {d}'
def picture():
    c=cv2.VideoCapture(f); B=band.BG[:196,:,::-1].astype(int); worst=0; dark=0; fr=0; p=None; k=0; run=0
    while True:
        ok,i=c.read()
        if not ok: break
        worst=max(worst,np.abs(cv2.blur(i[:196],(5,5)).astype(int)-cv2.blur(B.astype(np.uint8),(5,5))).mean()); s=i[200::12,::12].astype(int); dark+=s.mean()<12
        run=run+1 if p is not None and np.abs(s-p).max()<=1 else 0; fr=max(fr,run); p=s; k+=1
    return f'{k} frames, day bar worst difference {worst:.2f} levels, black frames {dark}, longest frozen run {fr} frames'
def loud():
    t=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-map','0:a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1].split(); return 'loudness',t[t.index('I:')+1],'LUFS, peak',t[t.index('Peak:')+1],'dBFS'
def sync():
    """speech onsets in the finished sound against the original voice at the version's speed"""
    r=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    e=lambda x:np.sqrt(np.convolve(x**2,np.ones(160)/160,'same'))[::8]; a=e(r('work/audio/mix.wav')); b=e(r(f)); o=[]
    for k in range(4):
        c=(5+k*11)/sp; T=np.arange(-2,2,.001)+c; q=np.interp(T*sp,np.arange(len(a))/1000,a); best=max(range(-150,151),key=lambda d:np.corrcoef(q,np.interp(T+d/1000,np.arange(len(b))/1000,b))[0,1]); o.append(best)
    return f'sound against picture clock at 4 places: {o} ms'
import os
if not os.path.exists('versions/work/tmp/orig_words.json'): subprocess.run(['python3','../../tools/transcribe_elevenlabs.py','out/reel-35-final.mp4','-o','versions/work/tmp/orig_words.json'],check=True,capture_output=True)
with ThreadPoolExecutor(5) as e:
    for q in [e.submit(x) for x in (info,picture,loud,sync,words)]: print(q.result(),flush=True)
