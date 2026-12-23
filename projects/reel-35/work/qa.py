import cv2,numpy as np,glob
L='/tmp/claude-0/s/543868051316/scratchpad/f/'
def rd(f):
    c=cv2.VideoCapture(f);o=[]
    while 1:
        k,i=c.read()
        if not k:break
        o.append(i)
    return o
D=rd('out/reel-35-draft-v3.mp4'); c=cv2.VideoCapture('out/reel-35-rough-v2.mp4'); R=[]
while 1:
    k,i=c.read()
    if not k: break
    R.append(cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA))
print(len(D),len(R))
# lip sync: best frame offset between draft and approved cut in talking-only shots (crop face), per beat
def face(i): return cv2.cvtColor(cv2.resize(i,(540,960)),cv2.COLOR_BGR2GRAY).astype(np.float32)
for a,b in ((282,360),(795,810),(945,1008),(1122,1222)):
    best=[]
    for o in range(-4,5):
        e=0
        for i in range(a,b,2):
            # draft full shot: source y 90/1920 shown at y 200 -> shift +55 px at half size
            d=face(D[i])[300:560,150:420]; r=face(R[min(max(i+o,0),len(R)-1)])[245:505,150:420]; e+=np.abs(d-r).mean()
        best.append(e/len(range(a,b,2)))
    print('talking',a,b,'offset',int(np.argmin(best))-4,[round(x,2) for x in best])
g=[D[i][:].mean() for i in range(len(D))]; print('darkest',min(g),'frozen',sum(1 for i in range(1,len(D)) if np.abs(D[i].astype(int)-D[i-1]).max()==0))
B=[148,278,372,635,791,813,941,1010,1119,1226]
cv2.imwrite(L+'edges.jpg',np.vstack([np.hstack([cv2.resize(D[i+k],(150,267)) for i in B[j:j+5] for k in (-1,0,1)]) for j in (0,5)]))
cv2.imwrite(L+"meal.jpg",np.vstack([np.hstack([D[i][560:760,130:400] for i in range(k,k+45,5)]) for k in (8,55,100)]))
s=[D[i][600:760,60:480] for i in (160,200,240,270,380,420,460,500,540,580,620,1012,1040,1070,1100)]
cv2.imwrite(L+'pop.jpg',np.vstack([np.hstack(s[k:k+3]) for k in range(0,15,3)]))
