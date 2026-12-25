import sys,cv2,numpy as np
from PIL import Image
R=r'C:\Users\matvo\Documents\Claude Game'; OUT=R+r'\progress\discord'+'\\'
LOGO=Image.open(R+r'\branding\logo\kurai-logo-wide-flat-light.png').convert('RGBA').crop((40,40,2360,893))
_a=np.asarray(LOGO.getchannel('A')); _m=(_a>128).astype(np.uint8); _c,_=cv2.findContours(_m[:640],cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); _k=max(_c,key=cv2.contourArea)
_f=np.zeros_like(_m); cv2.drawContours(_f,[_k],-1,1,-1); _f=cv2.erode(_f,np.ones((5,5),np.uint8)); _b=np.zeros(_a.shape+(4,),np.uint8); _b[...,:3]=(23,24,27); _b[...,3]=_f*225
LOGO=Image.alpha_composite(Image.fromarray(_b),LOGO)
def logo_layer(W,H,w=None,cx=None,cy=None):
    """RGBA float layers: (shade HxWx1, logo rgb premult, alpha)"""
    w=w or max(240,round(W/7.4)); h=round(LOGO.height*w/LOGO.width); g=LOGO.resize((w,h),Image.LANCZOS)
    m=round(W/40); x=(W-m-w) if cx is None else round(cx-w/2); y=(H-m-h) if cy is None else round(cy-h/2)
    a=np.zeros((H,W),np.float32); c=np.zeros((H,W,3),np.float32); g=np.asarray(g,np.float32)/255
    a[y:y+h,x:x+w]=g[...,3]; c[y:y+h,x:x+w]=g[...,:3]
    box=np.zeros((H,W),np.float32); box[y:y+h,x:x+w]=1
    sh=cv2.GaussianBlur(box,(0,0),w/7)[...,None]
    return sh,c,a[...,None]
def put_logo(im,L,k=.94,shade=.55):
    sh,c,a=L; im=im*(1-shade*k*sh); return im*(1-a*k)+c*a*k
def load(f): return np.asarray(Image.open(f).convert('RGB'),np.float32)/255
def crop(a,x,y,w,h,W,H):
    M=np.float32([[W/w,0,-x*W/w+(W/w-1)/2],[0,H/h,-y*H/h+(H/h-1)/2]])
    if w>W*1.02: 
        a=a[int(round(y)):int(round(y+h)),int(round(x)):int(round(x+w))]; return np.clip(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA),0,1)
    return np.clip(cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE),0,1)
def grade(a,con=1.08,sat=1.04,vig=.35,exp=1.):
    a=np.clip(a*exp,0,1); m=.35; a=np.clip(m+(a-m)*con,0,1); l=a.mean(2,keepdims=True); a=np.clip(l+(a-l)*sat,0,1)
    h,w=a.shape[:2]; yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j]; v=1-vig*np.clip((xx**2+yy**2)/2,0,1)**1.4
    return a*v[...,None].astype(np.float32)
def mute_green(a,g=.55,d=.72):
    k=np.clip((a[...,1]-np.maximum(a[...,0],a[...,2]))*5,0,1)[...,None]; l=a.mean(2,keepdims=True); return a*(1-k)+(l+(a-l)*g)*d*k
def save(a,n,q=93): 
    Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(OUT+n,quality=q,subsampling=0)
def gate(): return grade(mute_green(crop(load(R+r'\branding\work\raw\leaf_gate.png'),32,18,1856,1044,1920,1080)),1.10,1.02,.45)
if __name__=='__main__':
    save(put_logo(gate(),logo_layer(1920,1080)),'peek-2-village-gate.jpg')

