# THUNDERBOLT v2: the pictures played as the game would (beams, flipbooks, stones, sparks) in a small stage, next to the reference. python bolt_v2_board.py [out.jpg]
import subprocess,glob
from bolt_v2 import *
from bolt_v2_hard import ON,STEP
ROOT=os.path.dirname(os.path.dirname(H)); REF=glob.glob(os.path.join(ROOT,"vfx-textures","reference","owner-clips","bent_*.mp4"))[0]
TW,TH=320,240; K=2; W,HH=TW*K,TH*K                                       # tile; drawn at twice the size
S={k:np.load(os.path.join(OUT,k+".npy")).astype('f4') for k in ("leadA","leadB","hitA","hitB","hitC","bitA","bitB","bitC")}
FOOT,ARC,DUST,HAND=[np.load(os.path.join(OUT,"hard_"+k+".npy")).astype('f4') for k in ("foot","arcs","dust","hand")]
HANDAT=(.455,.47)
EYE=np.array((0.,9.5,-31.)); PITCH=np.radians(7.5); FL=.5*W/np.tan(np.radians(58)/2)
fw=np.array((0,-np.sin(PITCH),np.cos(PITCH))); up=np.array((0,np.cos(PITCH),np.sin(PITCH))); rt=np.array((1.,0,0))
def proj(p): v=np.asarray(p,float)-EYE; z=v@fw; return np.stack([W/2+FL*(v@rt)/z,HH*.54-FL*(v@up)/z],-1).astype('f4'),z
def quad(im,s,corners,alpha=1.):
    """straight-alpha picture on four world corners: top left, top right, bottom right, bottom left"""
    h,w=s.shape[:2]; q,_=proj(corners); M=cv2.getPerspectiveTransform(np.array([[0,0],[w,0],[w,h],[0,h]],'f4'),q); p=np.dstack([s[...,:3]*s[...,3:],s[...,3:]]).astype('f4')
    p=cv2.warpPerspective(p,M,(W,HH),flags=cv2.INTER_LINEAR)*alpha; return p[...,:3]+im*(1-p[...,3:])
def upright(w,h,low): return [(-w/2,low+h,0),(w/2,low+h,0),(w/2,low,0),(-w/2,low,0)]
def stage(night):
    Y,X=np.mgrid[0:HH,0:W].astype('f4'); d=fw[None,None]*FL+rt*(X-W/2)[...,None]-up*(Y-HH*.54)[...,None]; t=np.where(d[...,1]<-1e-3,-EYE[1]/np.minimum(d[...,1],-1e-3),0); gx,gz=EYE[0]+d[...,0]*t,EYE[2]+d[...,2]*t
    n=fbm(1024,1024,60,60,1,6,.62); g=cv2.remap(n,np.mod(gx*13+500,1022).astype('f4'),np.mod(gz*13+300,1022).astype('f4'),cv2.INTER_LINEAR); far=np.clip(t*FL/140,0,1)
    soil=np.array((.40,.30,.24))*(1+.16*(g*(1-far))[...,None]); hz=np.clip((HH*.54-FL*np.tan(PITCH)-Y)/(HH*.42),0,1)[...,None]; sky=np.array((.62,.80,.93))*(1-hz)+np.array((.42,.66,.90))*hz
    soil=soil*(1-far[...,None]*.35)+sky*far[...,None]*.35
    if night: soil=soil*np.array((.20,.24,.38)); sky=np.array((.035,.05,.11))*(1-hz)+np.array((.015,.02,.05))*hz
    floor=(d[...,1]<-1e-3)&(t*FL<900); return np.where(floor[...,None],soil,sky).astype('f4'),floor,gx,gz
ST={n:stage(n) for n in (False,True)}
r=np.random.default_rng(12)
CHIP=[dict(v=np.array([np.cos(a)*s,u,np.sin(a)*s*.6]),z=z,w=r.uniform(-14,14),sh=r.uniform(.6,1.25,7),a0=r.uniform(0,6)) for a,s,u,z in zip(r.uniform(0,6.28,13),r.uniform(3,11,13),r.uniform(8,21,13),r.uniform(.14,.42,13))]
SPK=[dict(v=np.array([np.cos(a)*s,u,np.sin(a)*s*.6]),life=l,w=w) for a,s,u,l,w in zip(r.uniform(0,6.28,16),r.uniform(5,17,16),r.uniform(3,17,16),r.uniform(.3,.98,16),r.uniform(.05,.10,16))]
def fall(v,t,g,b=.45):
    """thrown, comes down, hops on"""
    y0=.3; x=np.zeros(3); vy=v[1]; T=t; hv=1.; px=0.
    for _ in range(4):
        tt=(vy+np.sqrt(vy*vy+2*g*y0))/g
        if T<tt: return np.array([v[0]*(px+hv*T),y0+vy*T-.5*g*T*T,v[2]*(px+hv*T)])
        T-=tt; px+=hv*tt; hv*=.55; vy=(vy+.0)*b; y0=0.
    return np.array([v[0]*px,0.,v[2]*px])
def paint(im,poly,c,a=1.):
    m=np.zeros((HH,W),'u1'); cv2.fillPoly(m,[np.round(poly*8).astype(int)],255,cv2.LINE_AA,3); m=(m/255.*a)[...,None]; return im*(1-m)+np.asarray(c)*m
COL=((-.12,-.06,"leadA"),(-.06,-.015,"leadB"),(0,.05,"hitA"),(.06,.105,"hitB"),(.16,.205,"hitC"),(.205,.255,"bitA"),(.255,.305,"bitB"),(.305,.36,"bitC"))
def LIGHT(t): i=int(t/STEP+1e-6); return 0. if t<0 or i>15 else ON[i]*(1. if t<.06 else .62)
i0=lambda t:int(t/STEP+1e-6)
def frame(t,night=False):
    im,floor,gx,gz=ST[night]; im=im.copy(); L=LIGHT(t); q=np.sqrt(gx**2+gz**2)
    im=im+(floor*np.exp(-q/5.5)*L*1.0)[...,None]*np.array((.16,.42,1.))*(.9 if night else .55);
    if 0<=t<.05: im=im+np.array((.03,.05,.09))*(1 if night else .5)
    if -.42<t<0:                                                           # warning: small arcs over the spot, more and more
        i=int((t+.42)/.05); s=ARC[(13,14,11,14,10,8,14,7,11)[min(i,8)]]; w=9.; im=quad(im,s,[(-w/2,.05,w/2),(w/2,.05,w/2),(w/2,.05,-w/2),(-w/2,.05,-w/2)])
    i=int(t/STEP+1e-6)
    if t>=0 and i<16: im=quad(im,ARC[i],[(-AW/2,.05,AW/2),(AW/2,.05,AW/2),(AW/2,.05,-AW/2),(-AW/2,.05,-AW/2)])
    if t>=.02:
        i=(t-.02)/1.02*15
        if i<15: im=quad(im,DUST[int(i)]*(1-i%1)+DUST[int(i)+1]*(i%1),upright(21,21,6.5-10.5+.0),.95)
    if t>=.0:
        for c in CHIP:
            p=fall(c['v'],t,62,.3); k=1-np.clip((t-.8)/.25,0,1)
            if k<=0: continue
            o,z=proj(p[None]); R=c['z']*FL/z[0]*k; an=c['a0']+c['w']*min(t,.55)+np.linspace(0,6.283,8)[:-1]; P_=o+np.stack([np.cos(an),np.sin(an)*.85],1)*(R*c['sh'])[:,None]; base=np.array((.30,.235,.20))*(.25 if night else 1.)
            im=paint(im,P_,base*.62); im=paint(im,P_*[1,1]*.72+o*.28+[0,-R*.22],base*1.15+np.array((.04,.18,.6))*min(1.,L*1.2))
    for a,b,k in COL:
        if a<=t<b: im=quad(im,S[k],upright(CW,CH,0))
    if t>=.03:
        for c in SPK:
            if t>c['life']: continue
            p0,p1=fall(c['v'],t,48,.6),fall(c['v'],max(0,t-.05),48,.6); o,z=proj(np.array([p0,p1])); v=o[0]-o[1]; l=np.hypot(*v)+1e-3; n=np.array([-v[1],v[0]])/l*c['w']*FL/z[0]*(1.-.5*t/c['life']); m=(o[0]+o[1])/2; e=v/l*max(l*.6,3.)
            u=t/c['life']; col=CORE*(1-ss(.35,.8,u))+BODY*ss(.35,.8,u)
            im=paint(im,np.array([m+e*1.25,m+n*1.6,m-e*1.6,m-n*1.6]),BODY,.45*(1-u*.6)); im=paint(im,np.array([m+e,m+n*.55,m-e*1.2,m-n*.55]),col,1-ss(.7,1,u))
    if t>=0 and i0(t)<16: z=17*(1.42 if t<.06 else 1.12 if t<.12 else 1.); im=quad(im,FOOT[i0(t)],upright(z,z,-2.3*z/17))
    return cv2.resize(np.clip(im,0,1).astype('f4'),(TW,TH),interpolation=cv2.INTER_AREA)
def ref(t):
    n=150+round(t*30)                                                     # frame 150 of the clip is its peak
    if n>172: return np.full((TH,TW,3),.1,'f4')
    b=subprocess.run(["ffmpeg","-v","error","-i",REF,"-vf",f"select=eq(n\\,{n}),crop=620:465:230:150,scale={TW}:{TH}","-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout; return np.frombuffer(b,'u1').reshape(TH,TW,3).astype('f4')/255
def tag(im,s): im=np.ascontiguousarray((np.clip(im,0,1)*255).astype('u1')); cv2.putText(im,s,(6,16),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA); return im
T=(-.20,-.12,-.07,-.03,.0,.034,.067,.10,.134,.167,.20,.234,.267,.30,.334,.367,.40,.45,.50,.55,.60,.68,.78,.92)
if __name__=="__main__":
    out=os.path.join(OUT,"board.jpg") if "final" not in sys.argv else os.path.join(ROOT,"progress","jutsu","lightning-v2-look.jpg"); rows=[]
    for k in range(0,24,6):
        rows+=[np.hstack([tag(ref(t),"REF %+.2f"%t) for t in T[k:k+6]]),np.hstack([tag(frame(t),"OURS %+.2f"%t) for t in T[k:k+6]]),np.full((6,TW*6,3),255,'u1')]
    rows+=[np.hstack([tag(frame(t,True),"NIGHT %+.2f"%t) for t in N6]) for N6 in ((-.07,.0,.067,.167,.267,.40),)]
    arm=cv2.imread(os.path.join(OUT,"arm.png"))[212:392,597:837,::-1].astype('f4')/255; row=[]                 # the caster of an old clip with the arm up; 34 pixels a stud
    for i,g in ((1,.45),(2,.6),(4,.75),(7,.85),(9,.95),(14,1.)):
        a=cv2.resize(arm,(TW,TH),interpolation=cv2.INTER_CUBIC); n=int(3.8*34*TW/240*g); s=cv2.resize(HAND[i],(n,n),interpolation=cv2.INTER_AREA); cy,cx=int(HANDAT[1]*TH),int(HANDAT[0]*TW); y,x=cy-n//2,cx-n//2; ya,xa=max(0,-y),max(0,-x); yb,xb=min(n,TH-y),min(n,TW-x)
        a[y+ya:y+yb,x+xa:x+xb]=over(s[ya:yb,xa:xb],a[y+ya:y+yb,x+xa:x+xb]); row.append(tag(a,"HAND, charge"))
    rows+=[np.full((6,TW*6,3),255,'u1'),np.hstack(row)]
    cv2.imwrite(out,np.vstack(rows)[...,::-1],[1,90]); print(out)
    if "big" in sys.argv:                                                 # a few moments large, to judge the brushwork
        TW,TH=W,HH; cv2.imwrite(os.path.join(OUT,"big.jpg"),(np.vstack([np.hstack([frame(t) for t in r3]) for r3 in ((.02,.08,.13),(.18,.24,.45))])*255)[...,::-1].astype('u1'),[1,92])