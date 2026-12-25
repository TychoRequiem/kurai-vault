"""Textures of the other five round 1 skills. python rtex2.py <skill> ..."""
import sys
from rtex import *
def lines(N,L,ss_=3,H=None):
    """[(points 0..1, width px at 1x start, end)] -> coverage"""
    H=H or N; im=Image.new("L",(N*ss_,H*ss_),0); d=ImageDraw.Draw(im)
    for P,w0,w1 in L:
        n=len(P)
        for i in range(n-1):
            w=(w0+(w1-w0)*i/max(1,n-2))*ss_; a=(P[i][0]*N*ss_,P[i][1]*H*ss_); b=(P[i+1][0]*N*ss_,P[i+1][1]*H*ss_); d.line([a,b],fill=255,width=max(1,int(w)))
            for q in(a,b): d.ellipse([q[0]-w/2,q[1]-w/2,q[0]+w/2,q[1]+w/2],fill=255)
    return np.asarray(im.resize((N,H),Image.LANCZOS),float)/255
def quad_sheet(cells):
    """4 (grey,alpha) of 512 -> 2x2"""
    q=[rgba(g,a) for g,a in cells]; return np.concatenate([np.concatenate(q[:2],1),np.concatenate(q[2:],1)],0)
def framed(a,m=4): a=a.copy(); a[:m]=a[-m:]=0; a[:,:m]=a[:,-m:]=0; return a
def xy(N): y,x=np.mgrid[0:N,0:N]; return (x+.5)/N*2-1,(y+.5)/N*2-1
# ---------------------------------------------------------------- kenjutsu
def hanging_cut():
    sk="hanging_cut"; brush(sk,seed=9,dry=.72,width=.62); glint(sk)
    # glass: pale pane with diagonal light bands, planar mapped on the pieces of air
    N=512; x,y=xy(N); u=(x*.8+y*.6); b=ss(np.sin(u*7+.6),.62,.66); g=.72+.28*b; a=.42+.46*b+.14*ss(np.sin(u*7-1.1),.93,.95); save(sk,"glass",rgba(g,np.clip(a,0,1)))
# ---------------------------------------------------------------- ninjutsu
def folded_return():
    sk="folded_return"; brush(sk,seed=21,dry=.55,width=.66); glint(sk)
    # panel: one folded facet, triangle (0,0)-(1,0)-(0,1) in uv; pale crease along every side, slow shade inside, faint grid of old folds
    N=512; y,x=np.mgrid[0:N,0:N]; u=(x+.5)/N; v=1-(y+.5)/N; e=np.minimum(np.minimum(u,v),(1-u-v)/1.414); edge=1-ss(e,.018,.028); fold=(1-ss(np.abs(u-v)/1.414,.002,.006))*.22; g=np.clip(.60+.16*ss(u+v*.4,.1,1.)-.10*(v>u)+fold+edge,0,1); save(sk,"panel",rgba(g,np.clip(.80+.20*edge,0,1)*np.ones((N,N))))
# ---------------------------------------------------------------- medical
def lifeline_stitch():
    sk="lifeline_stitch"; brush(sk,seed=33,dry=.5,width=.6); glint(sk)
    # thread: twisted cord, u along (tiles), v round
    N=256; y,x=np.mgrid[0:N,0:N]/N; tw=(x*4+y)%1; g=.62+.38*ss(np.abs(tw-.5),.10,.16)-.25*(1-ss(np.abs(tw-.5),.0,.06)); save(sk,"thread",rgba(np.clip(g,0,1),np.ones((N,N))))
    # leaf dash: what the thread falls apart into, 2x2 for particles
    N=128; out=[]
    for k in range(4):
        x,y=xy(N); a=.35*k+.2; X=x*math.cos(a)+y*math.sin(a); Y=-x*math.sin(a)+y*math.cos(a); Y=Y+.25*(k%2*2-1)*(X*X-.4); w=.20*np.clip(1-(X/.86)**2,0,1)**.8; al=ss(w-np.abs(Y),0,.03); out.append((np.where(np.abs(Y)<.025,.55,1.),framed(al,2)))
    save(sk,"dash",quad_sheet(out))
    N=256; y,x=np.mgrid[0:N,0:N]/N; w=.46*np.clip(1-(2*x-1)**2,0,1)**.55*(1.12-.35*x); e=w-np.abs(y-.5); g=np.where(e<.05,1.,.62+.16*(y>.5)); g=np.where(np.abs(y-.5)<.012,1.,g); save(sk,"petal",rgba(g,ss(e,0,.012)))
# ---------------------------------------------------------------- fuinjutsu
def person(c,ox,oy,s,pose,seed,w=1.):
    """painted figure; s = height px. pose: joints in body units (x right, y down, 0 = top of the head, 1 = feet)"""
    P=lambda q:np.array([[ox+a*s,oy+b*s] for a,b in q]); from gen_tex import bez
    pr=lambda f:min(1,.45+f/.15)*(1-.45*f)
    hx,hy=pose["head"]; c.blot(ox+hx*s,oy+hy*s,.062*s,0,seed); c.stroke(P([(hx-.075,hy-.012),(hx+.13,hy+.0),(hx+.21,hy+.05)]),.026*s*w,0,1,press=pr,dry=.5,seed=seed)
    for i,(k,wd) in enumerate((("spine",.150),("side",.085),("armL",.060),("armR",.060),("legL",.105),("legR",.105),("sash",.030))):
        c.stroke(P([tuple(q) for q in bez(pose[k])]),wd*s*w,0,1,press=pr if k!="spine" else (lambda f:1-.25*f),dry=.38,seed=seed+i,wob=.03)
POSE_A=dict(head=(.0,.08),spine=[(0,.16),(.02,.28),(.0,.44),(-.01,.60)],side=[(-.05,.18),(-.08,.32),(-.05,.46),(-.09,.62)],armL=[(-.06,.19),(-.20,.24),(-.22,.12),(-.26,.0)],armR=[(.07,.19),(.20,.26),(.24,.18),(.25,.05)],legL=[(-.03,.50),(-.12,.68),(-.08,.82),(-.16,.99)],legR=[(.03,.50),(.12,.66),(.07,.82),(.14,.99)],sash=[(-.09,.42),(.0,.45),(.08,.42),(.20,.52)])
POSE_B=dict(head=(.05,.10),spine=[(.03,.17),(.0,.28),(-.03,.42),(-.01,.60)],side=[(-.02,.19),(-.09,.32),(-.07,.46),(-.10,.62)],armL=[(-.04,.20),(-.18,.20),(-.26,.26),(-.27,.14)],armR=[(.10,.20),(.18,.16),(.20,.06),(.17,-.03)],legL=[(-.03,.50),(-.16,.62),(-.13,.80),(-.22,.97)],legR=[(.03,.50),(.08,.68),(.10,.82),(.09,.99)],sash=[(-.10,.42),(-.02,.45),(.07,.43),(.17,.44)])
def hanging_scroll():
    sk="hanging_scroll"; brush(sk,seed=14,dry=.75,width=.78); glint(sk)
    # paper: 1024, whole sheet of the scroll. cream comes from the tint; mount borders, fibres, light worn edges
    N=1024; x,y=xy(N); n1=noise(N,N,2,2,3); n2=noise(N,N,7,1.2,50); g=.93+.05*(n1-.5)+.05*(n2-.5); bx=ss(np.abs(x),.80,.806); by=ss(np.abs(y),.86,.863); b=np.maximum(bx,by); g=g*(1-.42*b)+0; ln=((np.abs(np.abs(x)-.84)<.006)&(np.abs(y)<.9))|((np.abs(np.abs(y)-.885)<.0035)&(np.abs(x)<.846)); g=np.where(ln,.95,g); g=g*(1-.10*ss(noise(N,N,1,1,300),.75,.95)); save(sk,"paper",rgba(g,np.ones((N,N))))
    # painting: 2x2, blot -> figure pushing -> figure turning -> running out. cell is stretched to 1.24 x 2.45 m, so draw it squeezed
    M=512; CX=[]
    for k in range(4):
        w,h=1012,2000; c=Canvas(w,h,1); r=np.random.default_rng(k+3)
        if k==0:
            for i in range(26): a=r.uniform(0,6.28); R=r.uniform(.05,.36); c.stroke(np.array([[w/2,h*.47],[w/2+math.cos(a)*R*w*.7,h*.47+math.sin(a)*R*h*.62],[w/2+math.cos(a)*R*w*1.25,h*.47+math.sin(a)*R*h*1.15]]),r.uniform(60,190),0,1,press=lambda f:(1-f)**.7+.04,dry=.5,seed=i)
        else:
            person(c,w*.5,h*.085,h*.80,POSE_A if k!=2 else POSE_B,60+k)
            c.stroke(np.c_[np.linspace(w*.16,w*.86,40),h*.93+10*np.sin(np.linspace(0,5,40))],70,0,1,press=lambda f:math.sin(PI*min(1,f**.7))**.8+.05,dry=.8,seed=9)
        for i in range(30): a=r.uniform(0,6.28); c.blot(w*(.5+.42*math.cos(a)*r.uniform(.4,1)),h*(.48+.42*math.sin(a)*r.uniform(.4,1)),r.uniform(3,13),0,i)
        C=np.asarray(c.cov.resize((M,M),Image.LANCZOS),float)/255
        if k==3: F,_=stages(C,noise(M,M,1.6,3.,70),4); C=F[2]
        CX.append((1.,framed(C)))
    save(sk,"painting",quad_sheet(CX))
    # stamp: square name seal, own mark: three hooks round a gap
    N=256; x,y=xy(N); box=(np.maximum(np.abs(x),np.abs(y))<.86)&(noise(N,N,2,2,8)>.06)
    L=[([(.50,.20),(.49,.5),(.51,.80)],22,16),([(.27,.33),(.5,.30),(.72,.34)],17,15),([(.34,.50),(.5,.49),(.80,.47)],15,20),([(.51,.80),(.40,.78),(.30,.66)],16,7),([(.62,.62),(.72,.70),(.74,.80)],18,8)]
    m=lines(N,L); fr=(np.maximum(np.abs(x),np.abs(y))>.70)&(np.maximum(np.abs(x),np.abs(y))<.76); save(sk,"stamp",rgba(1.,framed(np.clip(box*1.-m-fr*1.,0,1),3)))
    # scraps of paper and ink drops for particles
    N=128; out=[]
    for k in range(4):
        r=np.random.default_rng(k+70); n=8; P=[(.5+.40*r.uniform(.55,1)*math.cos(2*PI*i/n),.5+.40*r.uniform(.4,1)*math.sin(2*PI*i/n)) for i in range(n)]; al=poly(N,[P]); g=np.where(noise(N,N,.6,.6,90*k)>.72,.12,1.); out.append((g,framed(al,2)))
    save(sk,"scraps",quad_sheet(out))
# ---------------------------------------------------------------- genjutsu
def upturned_lake():
    sk="upturned_lake"; brush(sk,seed=52,dry=.6,width=.6); N=1024
    # lake: disc seen from below. centre dark and glassy, thin perfectly round ripples, bright soft-cornered rim with a lapping edge
    x,y=xy(N); r=np.hypot(x,y); th=np.arctan2(y,x); R=.90+.022*np.sin(th*5+.6)+.014*np.sin(th*9+2)+.008*np.sin(th*17); d=R-r; al=ss(d,0,.008); rim=al*(1-ss(d,.020,.030)); rim2=ss(d,.055,.060)*(1-ss(d,.066,.071))*.5
    rip=sum(k*(1-ss(np.abs(r-q-.006*np.sin(th*3+q*20)),w,w+.005)) for q,w,k in((.12,.006,1.),(.22,.005,.8),(.35,.004,.6),(.50,.004,.45),(.68,.003,.35))); br=ss(np.sin(th*2+r*5+3*noise(N,N,.5,.5,80)),.72,.80)*ss(r,.18,.3)*(1-ss(r,.66,.8))*.20
    g=np.clip(.075+.05*ss(r,.2,.9)+rim+rim2+rip+br,0,1); save(sk,"lake",rgba(g,al*np.clip(.86+rim+rip,0,1)))
    # ripple: rings only, for the ground; 1 image
    N=512; x,y=xy(N); r=np.hypot(x,y); a=sum(k*(1-ss(np.abs(r-q),w,w+.008)) for q,w,k in((.92,.020,1.),(.74,.011,.8),(.50,.007,.55))); save(sk,"ripple",rgba(1.,framed(np.clip(a,0,1),3)))
    # curtain: water that falls out of the lake, strands that hang from the top edge; 4 rows, whole -> last drops. tiles left-right
    W,H=1024,256; c=Canvas(W,H,3); q=np.random.default_rng(12)
    for i in range(70):
        X=q.uniform(0,W); L=H*(q.uniform(.45,.95) if i%3 else q.uniform(.2,.4)); w=q.uniform(5,20); f=np.linspace(0,1,40)
        for dx in(-W,0,W):
            if -40<X+dx<W+40: c.stroke(np.c_[X+dx+3*np.sin(f*5+i),4+L*f],w,0,1,press=lambda f:.35+.25*(1-f)+.4*math.exp(-((f-.93)/.05)**2),dry=.05,seed=i,wob=.01,bristles=6); c.blot(X+dx,min(H-8,4+L*1.04),w*.42,1,i)
    C=margin(cov(c),3); v=np.linspace(0,1,H)[:,None]; F,_=stages(C,.35*noise(W,H,8,.4,5)+.65*v,4); save(sk,"curtain",rgba(1.,rows(F)))
    # drop for particles
    N=128; x,y=xy(N); w=np.where(y>.25,np.sqrt(np.clip(.30**2-(y-.25)**2*.55,0,1)),.30*np.clip((y+.85)/1.10,0,1)**1.3); save(sk,"drop",rgba(np.where((np.abs(x+.09)<.05)&(np.abs(y-.25)<.14),1.,.8),framed(ss(w-np.abs(x),0,.03)*(y<.8)*(y>-.85),2)))
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
