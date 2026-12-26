"""Discord pictures without logos. Real game captures only: crop, calm grade, nothing painted in."""
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=r'C:\Users\matvo\Documents\Claude Game'; OUT=R+r'\progress\discord-branding'+'\\'
sys.path.insert(0,R+r'\progress\discord\src')
def load(f): return np.asarray(Image.open(R+'\\'+f).convert('RGB'),np.float32)/255
def crop(a,x,y,w,h,W,H):
    a=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
    return np.asarray(a.resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h)),np.float32)/255
def calm(a,sat=.8,red=.62,con=1.0,exp=1.,vig=.35,tint=(1,1,1)):
    """Quieter colours: pure reds and greens are brought down most, highlights roll off."""
    r=np.clip((a[...,0]-2.2*np.maximum(a[...,1],a[...,2]))*1.8,0,1); a=a.copy(); a[...,1]+=.11*r; a=a*exp; l=(a@np.array((.35,.5,.15),np.float32))[...,None]
    mx=a.max(2,keepdims=True); mn=a.min(2,keepdims=True); s=(mx-mn)/(mx+1e-4)
    k=sat-(sat-red)*np.clip((s-.6)/.4,0,1); a=l+(a-l)*k
    a=.4+(a-.4)*con; a=np.clip(a,0,None); a=np.where(a>.75,.75+.25*np.tanh((a-.75)/.25),a)
    h,w=a.shape[:2]; yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j]; v=1-vig*np.clip((xx**2+yy**2)/2,0,1)**1.3
    return np.clip(a*v[...,None]*np.array(tint),0,1).astype(np.float32)
def save(a,n):
    im=a if isinstance(a,Image.Image) else Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
    im.save(OUT+n,**({'quality':94,'subsampling':0} if n.endswith('jpg') else {})); return im
STREET=r'branding\work\raw\leaf_street.png'
def banner(): return calm(crop(load(STREET),512,150,1344,756,960,540),sat=.84,red=.62,con=1.06,exp=1.22,vig=.28)
def frame(f,t):
    c=cv2.VideoCapture(R+'\\'+f); c.set(1,round(t*c.get(5))); ok,x=c.read(); return cv2.cvtColor(x,cv2.COLOR_BGR2RGB).astype(np.float32)/255
def cut(a,box,label=None):
    """Lift a figure off the plain mauve wall of the fitting pictures."""
    x0,y0,x1,y1=box; a=a[y0:y1,x0:x1].copy(); h,w=a.shape[:2]
    lab=cv2.cvtColor(a,cv2.COLOR_RGB2LAB); ok=np.ones((h,w),bool)
    if label: ok[:label[1],:label[0]]=False
    yy,xx=np.mgrid[0:1:h*1j,0:1:w*1j]; F=np.stack([np.ones_like(xx),xx,yy,xx*yy,xx**2,yy**2],-1)
    med=np.median(lab[4:24,label[0] if label else 0:].reshape(-1,3),0); m=(np.linalg.norm(lab-med,axis=2)<9)&ok
    for _ in range(3):
        k=np.linalg.lstsq(F[m],lab[m],rcond=None)[0]; bg=F@k; d=np.linalg.norm((lab-bg)*np.array((.8,1.3,1.3)),axis=2); m=(d<4)&ok
    fg=((d>5.5)&ok).astype(np.uint8); fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    n,lb=cv2.connectedComponents(1-fg); edge=set(np.unique(np.r_[lb[0],lb[:,0],lb[:,-1]])); sz=np.bincount(lb.ravel()); out=np.isin(lb,[i for i in range(1,n) if i in edge or (sz[i]>25 and np.where(lb==i)[0].max()<.2*h and np.abs(d[lb==i]).mean()<4)])
    fg=cv2.morphologyEx((~out).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lb,st,_=cv2.connectedComponentsWithStats(fg); fg=(lb==1+np.argmax(st[1:,4])).astype(np.uint8)
    al=cv2.GaussianBlur(cv2.erode(fg,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)
    ys,xs=np.where(fg>0); s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]; return a[s],al[s]
def put(im,a,al,h,cx,floor):
    k=h/a.shape[0]; sz=(round(a.shape[1]*k),h); it=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4
    a=np.clip(cv2.resize(a,sz,interpolation=it),0,1); al=np.clip(cv2.resize(al,sz,interpolation=it),0,1)[...,None]
    x,y=int(cx-sz[0]/2),floor-h; H,W=im.shape[:2]; X0,Y0,X1,Y1=max(x,0),max(y,0),min(x+sz[0],W),min(y+h,H)
    s=np.s_[Y0-y:Y1-y,X0-x:X1-x]; im[Y0:Y1,X0:X1]=im[Y0:Y1,X0:X1]*(1-al[s])+a[s]*al[s]; return im
HOOD=r'progress\clothing\leaf-45-hood.jpg'
def icon(kind='face'):
    bg=crop(load(STREET),560,60,760,760,1024,1024); bg=cv2.GaussianBlur(bg,(0,0),26); bg=calm(bg,sat=.8,red=.6,exp=.85,vig=.3)
    if kind=='face': a,al=cut(load(HOOD),(60,30,1360,762)); im=put(bg,a,al,1090,560,1262)
    else: a,al=cut(load(HOOD),(6,1700,706,2134)); im=put(bg,a,al,1120,590,1260)
    im=calm(im,sat=.95,red=.9,con=1.08,exp=1.02,vig=.25)
    return crop(im,0,0,1024,1024,512,512)
ABOVE=r'progress\gallery-2026-12-24\08-sand-from-above.jpg'
def invite(): return calm(crop(load(ABOVE),250,24,1240,697.5,1920,1080),sat=.80,red=.7,con=1.08,exp=.93,vig=.4)
def pair(l,r,W=1600,H=500,g=10):
    im=np.zeros((H,W,3),np.float32)+np.array((.043,.043,.051),np.float32); w=(W-g)//2; im[:,:w]=l(w,H); im[:,W-w:]=r(w,H); return im
def villages():
    return pair(lambda W,H:calm(crop(load(STREET),575,235,800,800*H/W,W,H),sat=.84,red=.62,con=1.06,exp=1.2,vig=.28),
                lambda W,H:calm(crop(load(r'progress\gallery-2026-12-24\07-sand-market-street.jpg'),725,60,700,700*H/W,W,H),sat=.78,red=.62,con=1.04,exp=.95,vig=.28))
def jutsu():
    return pair(lambda W,H:calm(crop(frame(r'progress\jutsu\fireball-v12-real-sound.mp4',FT),75,95,820,820*H/W,W,H),sat=.86,red=.8,con=1.05,vig=.35),
                lambda W,H:calm(crop(frame(r'progress\jutsu\thunderbolt-aftermath.mp4',BT),130,45,1000,1000*H/W,W,H),sat=.86,red=.8,con=1.05,vig=.35))
FT,BT=6.71,19.32
SV=r'progress\clothing\sand-village.jpg'
def sand(c,r): return load(SV),(c*475+6,r*606+4,c*475+469,r*606+592),(48,44)
OUTF=[sand(5,1),(load(r'progress\clothing\leaf-6.jpg'),(516,40,1000,740),None),sand(2,0),(load(r'progress\clothing\leaf-45.jpg'),(790,8,1262,628),None),sand(4,0),sand(2,1)]
def outfits(W=1600,H=500,ht=352,gap=261,floor=440):
    yy,xx=np.mgrid[0:1:H*1j,0:1:W*1j]; g=np.exp(-(((xx-.5)/.5)**2+((yy-.45)/.6)**2))[...,None]
    im=np.array((.06,.065,.075))*(1-g)+np.array((.25,.30,.35))*g; im=im*(1-.3*np.clip((yy-(floor-30)/H)/.05,0,1)[...,None])
    im=(im+np.random.RandomState(3).randn(H,W,1)*.005).astype(np.float32)
    for i,o in enumerate(OUTF):
        a,al=cut(*o); cx=W/2+(i-2.5)*gap; w=a.shape[1]*ht/a.shape[0]
        im*=1-.6*np.exp(-(((xx*W-cx)/(w*.42))**2+((yy*H-floor+4)/13)**2))[...,None].astype(np.float32)
        im=put(im,calm(a,sat=.92,red=.85,vig=0,exp=1.03),al,ht,cx,floor)
    return im
def welcome(W=1600,H=500):
    p=calm(crop(load(STREET),512,212,1344,1344*H/1200,1200,H),sat=.84,red=.62,con=1.06,exp=1.2,vig=.2)
    im=np.zeros((H,W,3),np.float32)+np.array((.052,.055,.066),np.float32); k=np.clip((np.arange(1200)-150)/520,0,1); k=(k*k*(3-2*k))[None,:,None]
    im[:,400:]=im[:,400:]*(1-k)+p*k
    im=Image.fromarray((im*255+.5).astype(np.uint8)); d=ImageDraw.Draw(im); F=lambda s:ImageFont.truetype(R+r'\branding\fonts\AccanthisADFStd-Regular.otf',s)
    d.text((90,250),'Kurai: The Return',font=F(62),fill=(201,194,179),anchor='lm'); return im
ALL={'server-icon-512.png':icon,'server-banner-960x540.png':banner,'invite-background-1920x1080.jpg':invite,'header-welcome-1600x500.png':welcome,
     'header-villages-1600x500.png':villages,'header-outfits-1600x500.png':outfits,'header-jutsu-1600x500.png':jutsu}
if __name__=='__main__':
    for n,f in ALL.items():
        if len(sys.argv)<2 or any(q in n for q in sys.argv[1:]): save(f(),n); print(n)