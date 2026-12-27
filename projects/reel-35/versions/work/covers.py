"""python3 versions/work/covers.py V3 1.6 : cover 1080x1920 from the opening at edit second t, no caption, headline near the middle (the Instagram grid hides 240 px at the top and bottom)"""
import sys; V,t=sys.argv[1],float(sys.argv[2]); O=sys.argv[3] if len(sys.argv)>3 else f'versions/covers/{V}.jpg'; sys.argv=['x']; sys.path[:0]=['versions/work','work']
import v as K, numpy as np, cv2, band; from PIL import Image
c=K.VS[V]; W,H,HK=K.W,K.H,K.HK
if V=='V1':
    K.meal_v1(t,c); o=K.front(K._p['v1'],t,.6,432,215,.3); o=K.over(o,K.head('c1',[([("You're wasting",HK.I(100),K.INK)],1072,None),([('your ',HK.I(100),K.INK),('PROTEIN',HK.M(122),(224,16,42,255))],1186,None)],False))
elif V=='V2': o=K.over(K.meal_v2(t,c),K.headline(c['hook'],902,1022))
elif V=='V3':
    q=cv2.imread(c['plate'])[:,:,::-1]; w=cv2.resize(q[1215:],(W,int(457*W/941)),interpolation=cv2.INTER_CUBIC); b=np.vstack([w,w[::-1],w,w[::-1]])[:H].astype(np.float32)
    o=K.plate_on(c,b,(20,915,538,1168),1.02,540,582,12,9).astype(np.float32); K.him_card(t,o,dict(x0=255,x1=825,top=1300,bot=1690,k=.54,hair=50,r=30))
    o=K.over(o,K.head('c3',[([("You're wasting",HK.I(122),HK.WH)],1005,None),([('your ',HK.I(122),HK.WH),('PROTEIN',HK.M(148),(120,200,255,255))],1143,None)]))
elif V=='V4':
    q=cv2.imread(c['plate'])[:,:,::-1]; b=cv2.GaussianBlur(cv2.resize(q[:,40:700],(W,H)),(0,0),3).astype(np.float32); o=K.plate_on(c,b,(802,1588,282,847),.86,540,520,14,12).astype(np.float32)
    K.him_card(t,o,dict(x0=40,x1=1040,top=1150,bot=2200,k=.92,hair=60,r=34))
    o=K.over(o,K.head('c4',[([("You're wasting",HK.I(118),HK.WH)],885,None),([('your ',HK.I(118),HK.WH),('PROTEIN',HK.M(140),(96,232,136,255))],1015,None)]))
elif V=='V5':
    K.meal_v5(t,c); q=cv2.imread(c['plate'])[:,:,::-1].astype(np.float32); u=np.linspace(0,1,W)[None,:,None]; b=cv2.GaussianBlur(cv2.resize(q[:,2:10].mean(1)[:,None]*(1-u)+q[:,-10:-2].mean(1)[:,None]*u,(W,H)),(0,0),20).astype(np.float32)
    o=K.front(K.plate_on(c,b,(36,894,470,1220),.78,540,555,14,6),t,.6,432,215,.4); o=K.over(o,K.head('c5',[([("You're wasting",HK.I(112),K.INK)],985,None),([('your ',HK.I(112),K.INK)],1110,118),([('PROTEIN',HK.M(134),(255,255,255,255))],1112,410)],False))
o=np.clip(o,0,255).astype(np.uint8); o[:200]=band.BG[:200]; Image.fromarray(o).save(O,quality=95,subsampling=0)
