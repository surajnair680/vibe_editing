import subprocess,sys,json
F,out,scale,crf=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
segs=[(281/30,281/30+5.0),(789/30,789/30+2.5),(1190/30,None)]
END=40.0; S0=30.055
segs[2]=(segs[2][0],segs[2][0]+(END-7.5))
json.dump({'segs':segs,'song_start':S0,'len':END},open('plan.json','w'))
args=['ffmpeg','-v','error','-y']
for a,b in segs: args+=['-ss',f'{a:.4f}','-t',f'{b-a:.4f}','-i',F]
args+=['-i','overlay_final.png','-ss',f'{S0}','-t',f'{END}','-i','music.wav']
w,h=scale.split('x')
fc=[f'[{i}:v]setpts=PTS-STARTPTS,fps=30,scale={w}:{h}:flags=lanczos,setsar=1[v{i}]' for i in range(3)]
fc.append('[v0][v1][v2]concat=n=3:v=1:a=0[cat]')
fc.append(f'[3:v]scale={w}:{h}[ov];[cat][ov]overlay=0:0,format=yuv420p[v]')
fc.append(f'[4:a]afade=in:st=0:d=0.02,afade=out:st={END-1.0}:d=1.0[a]')
args+=['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t',f'{END}','-c:v','libx264','-crf',crf,'-preset','veryfast',
 '-g','30','-keyint_min','30','-sc_threshold','0','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
 '-c:a','aac','-b:a','256k','-movflags','+faststart',out]
subprocess.run(args,check=True)
