"""Brush-ink textures. Channels: R=ink coverage, G=reveal time, B=soft halo, A=1"""
import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); T=D+"/tex/"
rng=np.random.default_rng(5)

class Canvas:
    def __init__(s,w,h,ss=2):
        s.w,s.h,s.ss=w,h,ss
        s.cov=Image.new("L",(w*ss,h*ss),0); s.tim=Image.new("L",(w*ss//2,h*ss//2),255)
        s.dc=ImageDraw.Draw(s.cov); s.dt=ImageDraw.Draw(s.tim)
    def stroke(s,pts,width,t0,t1,press=None,dry=.35,bristles=None,seed=0,wob=.02):
        """pts Nx2 px, width px, press(f)->0..1. dry = share of tail that breaks into bristles"""
        r=np.random.default_rng(seed); p=np.asarray(pts,float)
        seg=np.hypot(*np.diff(p,axis=0).T); L=np.r_[0,np.cumsum(seg)]; n=max(24,int(L[-1]/3)); n=min(n,600)
        f=np.linspace(0,1,n); x=np.interp(f*L[-1],L,p[:,0]); y=np.interp(f*L[-1],L,p[:,1])
        dx,dy=np.gradient(x),np.gradient(y); m=np.hypot(dx,dy)+1e-9; nx,ny=-dy/m,dx/m
        pr=np.array([press(a) for a in f]) if press else np.clip(np.minimum(f/.06,1)**.6,0,1)*(1-.35*f)
        k=bristles or max(5,int(width/3.2)); off=np.linspace(-1,1,k)
        for o in off:
            end=1-dry*r.random()**1.4*(0.35+.65*r.random()); st=.03*r.random()*(abs(o)**2)
            gapy=r.random()<dry*1.1
            wv=wob*np.interp(f,np.linspace(0,1,9),r.normal(0,1,9))
            oo=(o*(1+.0*f)+wv)*width*.5*pr
            q=np.c_[x+nx*oo,y+ny*oo]; bw=np.maximum(width/k*1.75*(.7+.6*r.random())*np.clip(pr*1.15,.15,1.2),.6)
            on=(f>=st)&(f<=end)
            if gapy:
                for _ in range(r.integers(1,4)):
                    c=r.uniform(.45,1); ln=r.uniform(.02,.12); on&=~((f>c-ln/2)&(f<c+ln/2))
            for i in range(0,n-1):
                if on[i] and on[i+1]:
                    fade=np.clip((end-f[i])/.05,.25,1); w=max(1,int(round(bw[i]*s.ss*fade)))
                    a=(q[i,0]*s.ss,q[i,1]*s.ss); b=(q[i+1,0]*s.ss,q[i+1,1]*s.ss)
                    s.dc.line([a,b],fill=255,width=w)
                    if w>2: s.dc.ellipse([b[0]-w/2,b[1]-w/2,b[0]+w/2,b[1]+w/2],fill=255)
        for i in range(0,n-1):
            w=max(2,int((width*pr[i]*1.25+4)*s.ss/2)); v=int(255*(t0+(t1-t0)*f[i])); z=s.ss/2
            s.dt.line([(x[i]*z,y[i]*z),(x[i+1]*z,y[i+1]*z)],fill=v,width=w)
            s.dt.ellipse([x[i+1]*z-w/2,y[i+1]*z-w/2,x[i+1]*z+w/2,y[i+1]*z+w/2],fill=v)
    def blot(s,x,y,r,t,seed=0):
        q=np.random.default_rng(seed); n=48; a=np.linspace(0,2*np.pi,n,endpoint=False)
        rr=r*(1+sum(q.uniform(0,.22)/k*np.cos(k*a+q.uniform(0,6.28)) for k in (1,2,3,5))); P=[((x+rr[i]*math.cos(a[i]))*s.ss,(y+rr[i]*math.sin(a[i]))*s.ss) for i in range(n)]
        s.dc.polygon(P,fill=255); z=s.ss/2; R=r*1.35
        s.dt.ellipse([(x-R)*z,(y-R)*z,(x+R)*z,(y+R)*z],fill=int(255*t))
    def out(s,name,halo=14):
        c=s.cov.resize((s.w,s.h),Image.LANCZOS); t=s.tim.resize((s.w,s.h),Image.BILINEAR)
        c2=np.asarray(c.filter(ImageFilter.GaussianBlur(halo)),float); c3=np.asarray(c.filter(ImageFilter.GaussianBlur(halo/3.5)),float)
        h=np.clip(c2*1.1+c3*.75,0,255).astype(np.uint8)
        # spread reveal time outwards so the halo uses its stroke's time
        t2=np.asarray(t); m=Image.fromarray(t2).filter(ImageFilter.MinFilter(9)); 
        for _ in range(3): m=m.filter(ImageFilter.MinFilter(9))
        tt=np.where(t2<255,t2,np.asarray(m)).astype(np.uint8)
        Image.merge("RGB",(c,Image.fromarray(tt),Image.fromarray(h))).save(T+name); return c

def bez(P,n=26):
    P=np.asarray(P,float); t=np.linspace(0,1,n)[:,None]
    while len(P)<4: P=np.vstack([P[:1],P]) if len(P)<3 else np.vstack([P[0],P[0]+(P[1]-P[0])*2/3,P[2]+(P[1]-P[2])*2/3,P[2]])
    out=[]; 
    for i in range(0,len(P)-3,3):
        a,b,c,d=P[i:i+4]; out.append((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d)
    return np.vstack(out)
# Invented marks: cursive hooks, loops, forks and drops in a unit cell (x right, y down, -1..1)
G=[
 [[(-.9,-.9),(-.1,-.7),(.5,-.9),(.9,-.2),(1.1,.3),(.3,.5),(-.2,1.1)],[(-.6,-.1),(-.2,.0),(.1,.3)]],
 [[(-.4,-1.1),(-.7,.1),(-.1,1.0),(.9,.5)],[(.1,-.6),(.5,-.4),(.3,.2)],[(.6,-1),(1,-.6),(.9,-.1)]],
 [[(.1,-1.1),(-.1,-.3),(.0,.4),(-.3,1.1)],[(-.9,-.4),(-.5,-.8),(-.1,-.4)],[(.25,.0),(.7,.1),(1,.8)]],
 [[(-1,-.6),(-.3,-.1),(.3,-.1),(1,-.9)],[(.0,-.2),(.4,.3),(.1,.8),(-.8,1)],[(.5,.4),(.8,.6),(.9,1)]],
 [[(-.7,-1),(-.9,.3),(-.3,.9),(.9,1.0)],[(-.1,-.7),(.3,-.5),(.4,.3)],[(.5,-1),(.8,-.6),(.85,0)]],
 [[(-1,-.3),(-.3,-.9),(.2,.1),(1,-.6)],[(-.9,.7),(-.1,.1),(.4,1.1),(1,.3)]],
 [[(.6,-1.1),(-.2,-.6),(-.9,-.2),(-.3,.1),(.4,.4),(.6,.6),(-.5,1.1)],[(.4,-.2),(.8,-.1),(1,.3)]],
 [[(-1,-.6),(-.5,-1.1),(.0,-.4),(.3,.1),(.6,.7),(1,.6),(1.1,.1)],[(-.8,.2),(-.6,.8),(-.1,1)]],
 [[(-.8,-.9),(-.4,-.2),(-.6,.5),(-1,1)],[(-.1,-1),(.2,-.1),(.0,.5),(-.2,1)],[(.5,-1),(1,-.2),(.7,.6),(.5,1)]],
 [[(.9,-1),(-.1,-.9),(-.8,-.5),(-.2,-.1),(.3,.2),(-.4,.8),(-1,.7)],[(.2,.5),(.6,.5),(1,1)]],
 [[(-1,.4),(-.6,-.9),(.3,-1),(.5,-.2)],[(-.5,.6),(.1,.2),(.6,.6),(.9,1.1)],[(-.2,-.2),(.0,-.1),(.1,.05)]],
]
def glyph(c,k,x,y,sz,rot,t0,t1,seed,w=.21):
    ca,sa=math.cos(rot),math.sin(rot); g=G[k%len(G)]; n=len(g)
    for i,st in enumerate(g):
        p=bez(st)*sz*.5; q=np.c_[x+p[:,0]*ca-p[:,1]*sa, y+p[:,0]*sa+p[:,1]*ca]
        a=t0+(t1-t0)*i/n; b=t0+(t1-t0)*(i+1)/n
        pr=lambda f:(.45+.75*math.sin(math.pi*min(1,f*1.25+.12))**2)*(1 if f<.75 else max(.12,(1-f)/.25))
        c.stroke(q,sz*w*(1 if i==0 else .8),a,b,press=pr,dry=.12,seed=seed+i,wob=.05)

R=2.3
def seal():
    N=2048; c=Canvas(N,N); C=N/2; S=N/2/R
    def pol(a,r): return np.c_[C+np.cos(a)*r*S, C+np.sin(a)*r*S]
    # centre: rosette of six overlapping open loops, tied over each other
    for i in range(6):
        a0=2*np.pi*i/6; f=np.linspace(0,1,60); th=a0-2.0+f*4.1; rr=.30-.03*f
        x=C+(np.cos(a0)*.25+np.cos(th)*rr)*S; y=C+(np.sin(a0)*.25+np.sin(th)*rr)*S
        c.stroke(np.c_[x,y],.062*S,.02*i,.12+.02*i,press=lambda f:min(1,f/.08+.3)*(1-.55*f),dry=.5,seed=i)
    # inner enso
    f=np.linspace(0,1,160); c.stroke(pol(.6+f*2*np.pi*1.03,.70+.02*np.sin(f*9)),.075*S,.12,.40,press=lambda f:(.7+.3*math.sin(f*7))*(1-.35*f),dry=.4,seed=11)
    # curling script arms, alternately large and small
    for i in range(10):
        big=i%2==0; m=5 if big else 6; a0=2*np.pi*i/10
        for j in range(m):
            f=j/(m-1); r=.86+.52*f; a=a0+.62*f; sz=(.20+.085*f if big else .115+.04*f)*S
            x,y=pol(np.array([a]),r)[0]; t=.25+.33*f
            glyph(c,i*3+j*7,x,y,sz,a+np.pi/2+.35,t,t+.12,100+i*10+j)
    # lashed ring: five long strokes, each running over the next and flicking outwards
    for i in range(5):
        a0=2*np.pi*i/5; f=np.linspace(0,1,120); r=1.52+.035*np.sin(f*np.pi)+.33*np.clip((f-.8)/.2,0,1)**2
        c.stroke(pol(a0+f*1.62,r),.125*S,.48,.80,press=lambda f:min(1,f/.05+.25)*(1-.25*f)*(1 if f<.8 else 1-.75*(f-.8)/.2),dry=.42,seed=40+i)
        c.stroke(pol(a0+.1+f*1.05,1.435-.015*f),.028*S,.52,.78,dry=.4,seed=50+i)
    # outer band of small marks
    for i in range(40):
        a=2*np.pi*i/40
        if (i%8) in (0,): continue
        x,y=pol(np.array([a+.08]),1.735)[0]; glyph(c,i*7+3,x,y,.155*S,a+np.pi/2,.66,.86,700+i,w=.21)
    # thin outer ring in five arcs + anchor blots with flicks
    for i in range(5):
        a0=2*np.pi*i/5; f=np.linspace(0,1,90); c.stroke(pol(a0+.13+f*1.02,1.90+0*f),.040*S,.70,.95,dry=.5,seed=60+i)
        x,y=pol(np.array([a0]),1.60)[0]; c.blot(x,y,.085*S,.60,seed=i)
        for k,(da,l,w) in enumerate([(0,.42,.06),(-.09,.28,.035),(.10,.30,.035),(.05,.5,.02)]):
            c.stroke(np.array([pol(np.array([a0+da*.6]),1.64)[0],pol(np.array([a0+da]),1.64+l*.5)[0],pol(np.array([a0+da*1.2]),1.64+l)[0]]),w*S,.66,.98,press=lambda f:(1-f)**.7+.05,dry=.5,seed=80+i*5+k)
    # spatter
    for i in range(170):
        a=rng.uniform(0,2*np.pi); r=rng.choice([.7,1.5,1.62,1.9])+rng.normal(0,.09); x,y=pol(np.array([a]),r)[0]
        c.blot(x,y,abs(rng.normal(0,.012))*S+1.2,min(1,r/2.1),seed=i)
    return c.out("seal.png",halo=16)

def ribbon(name,seed,W=2048,H=192):
    r=np.random.default_rng(seed); c=Canvas(W,H); f=np.linspace(0,1,200)
    c.stroke(np.c_[20+f*(W-40),H/2+5*np.sin(f*11+seed)],H*.80,0,1,press=lambda f:min(1,.35+f/.03*.65)*(1 if f<.93 else 1-.8*((f-.93)/.07)**1.5),dry=.10,seed=seed,wob=.035,bristles=44)
    cov=np.asarray(c.cov.resize((W,H),Image.LANCZOS)).copy()
    g=Canvas(W,H); x=70; k=seed
    while x<W-190: 
        glyph(g,k,x,H/2+r.normal(0,3),H*.43,r.normal(0,.12),0,1,seed*50+k,w=.20); k+=int(r.integers(1,4)); x+=H*.66
    gl=g.cov.resize((W,H),Image.LANCZOS)
    # bristle tone along the band
    tone=np.zeros((H,W)); 
    for y in range(H):
        tone[y]=np.interp(np.arange(W),np.linspace(0,W,14),r.uniform(0,1,14))
    tone=np.asarray(Image.fromarray((tone*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)))
    Image.merge("RGB",(Image.fromarray(cov),gl,Image.fromarray(tone))).save(T+name)

def streak():  # white slash streak: tapered, split tail
    W,H=1024,128; c=Canvas(W,H); f=np.linspace(0,1,120)
    c.stroke(np.c_[10+f*(W-20),H/2+0*f],H*.7,0,1,press=lambda f:math.sin(math.pi*min(1,f**.6))**.9+.02,dry=.75,seed=4,bristles=26,wob=.03)
    c.out("streak.png",halo=6)
def noise():
    n=512; a=np.zeros((n,n))
    for o,amp in((8,1),(16,.7),(32,.5),(64,.3)):
        g=rng.random((o,o)); g=np.pad(g,((0,1),(0,1)),mode="wrap"); a+=amp*np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize((n+n//o,n+n//o),Image.BICUBIC),float)[:n,:n]
    a=(a-a.min())/(a.max()-a.min()); q=np.argsort(np.argsort(a.ravel())).reshape(n,n)/(n*n)
    Image.fromarray((q*255).astype(np.uint8)).save(T+"noise.png")
def wisp():  # curved dust sweep for ground: polar brushed ring, alpha only
    N=1024; c=Canvas(N,N); C=N/2
    for i in range(34):
        a0=rng.uniform(0,6.28); sp=rng.uniform(.7,2.3); r=rng.uniform(.62,.95)*C; f=np.linspace(0,1,70)
        c.stroke(np.c_[C+np.cos(a0+f*sp)*r*(1+.05*f),C+np.sin(a0+f*sp)*r*(1+.05*f)],rng.uniform(4,34),0,1,press=lambda f:math.sin(math.pi*f**.7)**.8+.02,dry=.8,seed=900+i)
    c.out("wisp.png",halo=8)
def splash():  # ink thrown upward: u wraps round the ring, v up
    W,H=2048,512; c=Canvas(W,H); r=np.random.default_rng(77)
    for i in range(118):
        x=r.uniform(0,W); h=H*(r.uniform(.25,.95) if i%3 else r.uniform(.12,.4)); w=r.uniform(16,64)*(.6+.6*h/H); lean=r.normal(0,50); f=np.linspace(0,1,50)
        q=np.c_[x+lean*f**1.6,H-4-h*f+0*f]; sd=int(r.integers(1e6)); pr=lambda f:(1-f)**.62*(1.15-.35*math.sin(PI_*f))+.05
        for dx in (-W,0,W):
            if -90<x+dx<W+90: c.stroke(q+[dx,0],w,0,1,press=pr,dry=.35,seed=sd,wob=.05)
        if h>H*.4:
            for k in range(r.integers(1,4)): c.blot((x+lean*1.05+r.normal(0,10))%W,max(8,H-h-r.uniform(4,46)),r.uniform(2,7),1,seed=int(r.integers(1e6)))
    a=np.asarray(c.cov); 
    c.out("splash.png",halo=6)
PI_=math.pi
def veil():  # combed silk: many long fine strands
    W,H=1024,256; c=Canvas(W,H); r=np.random.default_rng(3)
    for i in range(46):
        y=H*(.5+.42*r.normal(0,.5)); f=np.linspace(0,1,60); y=np.clip(y,14,H-14); a=r.uniform(-.05,.35); b=r.uniform(.6,1.05)
        c.stroke(np.c_[W*(a+(b-a)*f),y+r.uniform(-14,14)*np.sin(f*3+r.uniform(0,6))],r.uniform(3,15),0,1,press=lambda f:math.sin(PI_*f**.8)**.7+.02,dry=.6,seed=int(r.integers(1e6)))
    c.out("veil.png",halo=5)
if __name__=="__main__":
    splash(); veil()
    seal(); [ribbon(f"rib{i}.png",i+1) for i in range(3)]; streak(); noise(); wisp()
    Z=Image.new("RGB",(1700,1000),(150,150,155)); s=Image.open(T+"seal.png"); r,g,b=s.split()
    Z.paste(Image.new("RGB",(1000,1000),(10,8,12)),(0,0),r.resize((1000,1000),Image.LANCZOS)); Z.paste(g.resize((330,330)),(1010,0)); Z.paste(b.resize((330,330)),(1350,0))
    for i in range(3):
        q=Image.open(T+f"rib{i}.png").split(); Z.paste(q[0].resize((680,64)),(1010,340+i*140)); Z.paste(q[1].resize((680,64)),(1010,410+i*140))
    Z.paste(Image.open(T+"wisp.png").split()[0].resize((230,230)),(1010,765)); Z.paste(Image.open(T+"streak.png").split()[0].resize((430,54)),(1250,765)); Z.paste(Image.open(T+"noise.png").resize((170,170)),(1250,825))
    Z.save(D+"/out/tex.jpg")
