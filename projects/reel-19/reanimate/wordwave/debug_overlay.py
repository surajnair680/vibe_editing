import json,sys,cv2,numpy as np
S=sys.argv[1]; d=json.load(open('track.json')); fr=d['frames']
pick=[float(x) for x in sys.argv[2].split(',')]
tiles=[]
for t in pick:
    r=min(fr,key=lambda r:abs(r['t']-t))
    im=cv2.imread(f"{S}/f60/{r['i']+1:04d}.png")
    th=np.array(r['thread'])
    if len(th):
        for k in range(len(th)-1):
            c=(0,int(255*k/len(th)),255-int(255*k/len(th)))
            cv2.line(im,tuple(map(int,th[k])),tuple(map(int,th[k+1])),c,2)
        cv2.circle(im,tuple(map(int,th[0])),5,(255,0,0),2)
    for w,e in r['words'].items():
        if 'tc' in e: cv2.drawMarker(im,tuple(map(int,e['tc'])),(255,0,255),cv2.MARKER_CROSS,10,1)
        if e.get('pill'): x,y,ww,hh=e['pill']; cv2.rectangle(im,(int(x-ww/2),int(y-hh/2)),(int(x+ww/2),int(y+hh/2)),(0,200,0),1)
    for w,(x,y,ww,hh) in r['grey'].items(): cv2.rectangle(im,(int(x-ww/2),int(y-hh/2)),(int(x+ww/2),int(y+hh/2)),(200,0,200),1)
    cv2.putText(im,f"{r['t']:.2f}",(5,60),0,0.6,(0,0,255),2); tiles.append(im)
while len(tiles)%3: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(tiles[k:k+3]) for k in range(0,len(tiles),3)]))
