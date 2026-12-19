import cv2,numpy as np
from scipy.interpolate import splprep,splev
REST=np.array([[392,619],[350,606],[300,592],[255,579],[224,569],[207,571],[199,586],[197,612],[201,645],[217,676],[247,699],[300,718],[357,727]],np.float32)+[0,-2]
LOAD=np.array([[372,176],[330,163],[280,150],[235,140],[205,134],[182,141],[170,165],[166,200],[167,235],[172,265],[190,293],[230,310],[285,320]],np.float32)+[150,380]
TR=np.load('htrack.npy')
def draw(c,thick,shape=(1920,1080),ss=4):
    H,W=shape; m=np.zeros((H*ss,W*ss),np.uint8); c=c*ss
    tck,_=splprep([c[:,0],c[:,1]],s=len(c)*4*ss); xs,ys=splev(np.linspace(0,1,400),tck)
    cv2.polylines(m,[np.stack([xs,ys],1).astype(np.int32).reshape(-1,1,2)],False,255,int(thick*ss),lineType=cv2.LINE_AA)
    cv2.circle(m,(int(xs[0]),int(ys[0])),int(thick/2*ss),255,-1,cv2.LINE_AA)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
from scipy.signal import medfilt
OFF=np.stack([medfilt(TR[:,2],5),medfilt(TR[:,3],5)],1)
for i in range(961,972):
    u=(i-960)/11; OFF[i]=(1-u)*np.array([108,-28])+u*np.array([12,-8])
def pose(i):
    if 180<=i<=960: return LOAD,35
    return REST+OFF[i],32
_cache={}
def handle_mask_i(i):
    c,t=pose(i); key=(c.tobytes(),t)
    if key not in _cache:
        if len(_cache)>50: _cache.clear()
        _cache[key]=draw(c,t)
    return _cache[key]
