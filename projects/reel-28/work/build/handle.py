import cv2,numpy as np,sys
def handle_mask(shape=(1920,1080),dx=0,dy=0,ss=4):
    H,W=shape; m=np.zeros((H*ss,W*ss),np.uint8)
    # tube centreline in output px on the reference frame (72.1 s)
    c=np.array([[392,619],[350,606],[300,592],[255,579],[224,569],[207,571],[199,586],[197,612],[201,645],[217,676],[247,699],[300,718],[357,727]],np.float32)
    c=(c+[dx,dy-2])*ss
    # smooth with Catmull-like resampling
    from scipy.interpolate import splprep,splev
    tck,_=splprep([c[:,0],c[:,1]],s=len(c)*4*ss)
    xs,ys=splev(np.linspace(0,1,400),tck)
    cv2.polylines(m,[np.stack([xs,ys],1).astype(np.int32).reshape(-1,1,2)],False,255,int(32*ss),lineType=cv2.LINE_AA)
    cv2.circle(m,(int(xs[0]),int(ys[0])),int(16*ss),255,-1,cv2.LINE_AA)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
if __name__=='__main__':
    im=cv2.imread(sys.argv[1]); k=handle_mask()
    vis=im.astype(np.float32); vis[...,2]=vis[...,2]*(1-k*.6)+255*k*.6
    cv2.imwrite(sys.argv[2],cv2.resize(vis[480:780,120:480].astype(np.uint8),(720,600)))
