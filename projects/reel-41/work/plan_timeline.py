"""Timeline page data: both sets are one piece, so a trim cuts them together.  python3 work/plan_timeline.py (after render.py draft)"""
import sys,json,subprocess; sys.path.insert(0,"work"); import scene as S
D=S.N/30; json.dump(dict(fps=30,length=D,segments=[dict(src_in=0.0,src_out=round(D,4),text="Both sets together, 14 Dec left, 28 Dec right",edit_in=0.0)]),open("work/cut_plan.json","w"),indent=1)
json.dump(dict(parts=["out/draft.mp4"],offsets=[0.0],length=D),open("work/parts.json","w"),indent=1)
it=lambda i,l,a,b,d:dict(id=i,label=l,start=round(a,3),end=round(b,3),anchor="edit",detail=d)
def reps(s):
    t=[0]+[S.ev(s,k)/30 for k in range(len(S.R[s]["lockouts"]))]+[D]
    return [it(f"{s}{k}",f"{k} rep{'' if k==1 else 's'}",t[k],t[k+1],"the number changes when the arms lock out") for k in range(len(t)-1)]
json.dump(dict(tracks=[dict(id="ra",label="14 Dec reps",items=reps("a")),dict(id="rb",label="28 Dec reps",items=reps("b")),
 dict(id="grade",label="HDR",items=[it("g1","HDR on skin only",0,D,"same strength on both sides, gym untouched")]),
 dict(id="music",label="Music",items=[it("m0","Garou speech, build-up",0,8.17,"Garou's speech x Help Urself (hxi remix), from 0:34.3 in the song"),it("m1","Bass cuts out",8.17,S.ev("b",3)/30,"I reject them both"),it("m2","DROP on rep 4",S.ev("b",3)/30,D,"the bass comes back on the lockout of rep 4, the rep that beats 14 Dec")])]),open("work/timeline_extra.json","w"),indent=1)
subprocess.run("ffmpeg -v error -y -i out/draft.mp4 -vf scale=360:640 -c:v libx264 -preset veryfast -crf 28 -g 15 -keyint_min 15 -sc_threshold 0 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart work/timeline/proxy.mp4".split(),check=True)
