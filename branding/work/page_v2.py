"""game page v2 (2026-12-22): real Leaf village shots + the masked shinobi. python page_v2.py [icon street gate forest plate]"""
import sys
from compose import *
def mute(a,g=.55,dark=.8):
    """pull the bright leaf greens down so lantern light and the marks lead"""
    k=np.clip((a[...,1]-np.maximum(a[...,0],a[...,2]))*5,0,1)[...,None];l=a.mean(2,keepdims=True);return a*(1-k)+(l+(a-l)*g)*dark*k
def cropfit(a,t,z=0):
    h,w=a.shape[:2];x=int(w*t);y=int(h*t);return fit(a[y:h-y,x:w-x],1920,1080)
def alpha(n):return np.array(Image.open(R+n+'.png').convert('RGBA'),np.float32)/255
def icon():
    a=grade(load('icon_face'),90,3,exp=1.02,con=1.30,vig=.55,s=1.6,sat=1.16,glow=.12,black=.02);save(fit(a[20:1004,20:1004],512,512),'roblox/v2/icon-512.png');save(a,'roblox/v2/icon-1024.png')
def gate():
    a=mute(cropfit(load('leaf_gate'),.022),.45,.62);a=a*np.array((1.02,.98,.94),np.float32)
    save(grade(a,520,12,exp=1.02,con=1.20,vig=.62,sat=.96,glow=.24,s=1.),'roblox/v2/thumb-2-leaf-gate-1920x1080.jpg')
def street():
    b=mute(cropfit(load('leaf_street'),.02),.5,.7);d=cv2.GaussianBlur(b,(0,0),3.0)*np.array((.70,.76,.86),np.float32);h,w=1080,1920
    # soft pool of lantern light on the wet stone behind the figure
    H=alpha('hero');s=1330/H.shape[0];H=cv2.resize(H,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);hh,hw=H.shape[:2];x0,y0=775,-40;full=np.zeros((h,w,4),np.float32);ys=max(0,y0);sy=ys-y0;H2=H[sy:sy+h-ys,:min(hw,w-x0)];full[ys:ys+H2.shape[0],x0:x0+H2.shape[1]]=H2
    al=full[...,3:];rgb=full[...,:3];sh=cv2.GaussianBlur(al[...,0],(0,0),46)[...,None];d=d*(1-.50*sh)
    # light wrap: background lanterns bleed over the edges
    wr=cv2.GaussianBlur(d,(0,0),18)*(cv2.GaussianBlur(1-al[...,0],(0,0),9)[...,None])*al;c=d*(1-al)+(rgb/(1+.34*np.clip(rgb-.45,0,1)*2))*al*1.02+wr*.55
    c=grade(c,560,22,exp=1.05,con=1.24,vig=.50,sat=1.0,glow=.22);save(over(c,lk('stacked'),640,425,470,.75),'roblox/v2/thumb-1-shinobi-1920x1080.jpg')
def forest():
    save(grade(cropfit(load('forest_gold'),.02),0,4,exp=1.0,con=1.22,vig=.55,sat=.95,glow=.14,warm=.5),'roblox/v2/thumb-3-forest-1920x1080.jpg')
def plate():
    save(fit(grade(load('rainplate'),420,1,exp=.92,con=1.24,vig=.50,sat=1.0,black=.02),1920,1080),'roblox/v2/thumb-4-headband-1920x1080.jpg')
if __name__=='__main__':
    os.makedirs(B+'/roblox/v2',exist_ok=True)
    for n in sys.argv[1:]:globals()[n]()
