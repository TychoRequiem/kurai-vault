"""Sheets of Chalk Dog. python tex5.py chalk_dog"""
import sys
from tex3 import *
from gen_tex import bez
def chalky(a,seed,k=1.):
    """chalk on rough stone: grain eats the stroke, dust beside it"""
    h,w=a.shape; g=.6*noise(w,h,5.,5.,seed)+.4*noise(w,h,2.2,2.2,seed+9); core=a*ss(g,.26,.44); dust=blur(a,5)*.30*ss(g,.45,.70); return np.clip(np.maximum(core,dust)*k,0,1)
def draw(N,L,seed=1,ss_=2):
    c=Canvas(N,N,ss_)
    for i,(P,w_) in enumerate(L): c.stroke(np.array([[x*N,y*N] for x,y in bez(P)]),w_*N,0,1,press=lambda f:min(1,.45+f*4)*(1-.35*f),dry=.18,seed=seed+i,wob=.03)
    return cov(c)
# the dog seen from the side, nose to the right; unit cell, y down
SLEEP=[([(.16,.60),(.14,.36),(.38,.22),(.60,.28)],.030),([(.60,.28),(.78,.33),(.86,.50),(.80,.66)],.028),([(.16,.60),(.18,.78),(.40,.84),(.62,.80)],.030),
 ([(.52,.62),(.60,.52),(.76,.52),(.84,.64)],.026),([(.84,.64),(.93,.68),(.92,.78),(.80,.79)],.026),([(.80,.79),(.68,.82),(.56,.78),(.52,.62)],.026),([(.60,.56),(.56,.44),(.62,.42),(.69,.53)],.022),
 ([(.70,.67),(.73,.70),(.76,.70),(.79,.66)],.016),([(.905,.70),(.93,.70),(.93,.73),(.90,.735)],.022),([(.16,.62),(.04,.70),(.10,.88),(.30,.86)],.034),([(.30,.86),(.38,.86),(.40,.80),(.33,.78)],.026),([(.30,.40),(.36,.36),(.42,.36),(.47,.40)],.016),([(.26,.50),(.33,.45),(.40,.45),(.46,.50)],.016),([(.40,.70),(.44,.76),(.48,.78),(.54,.80)],.018)]
AWAKE=[([(.14,.64),(.14,.44),(.34,.36),(.52,.40)],.030),([(.14,.64),(.18,.82),(.44,.86),(.66,.82)],.030),([(.52,.40),(.54,.26),(.62,.18),(.72,.20)],.028),([(.72,.20),(.80,.22),(.86,.28),(.94,.31)],.026),([(.94,.31),(.98,.36),(.92,.41),(.80,.41)],.026),([(.80,.41),(.76,.52),(.76,.66),(.66,.82)],.026),
 ([(.60,.22),(.54,.06),(.60,.04),(.68,.18)],.024),([(.70,.19),(.70,.04),(.76,.05),(.78,.21)],.024),([(.765,.29),(.785,.27),(.80,.28),(.80,.31)],.026),([(.945,.315),(.97,.32),(.96,.35),(.94,.35)],.026),([(.84,.40),(.86,.44),(.90,.44),(.92,.41)],.016),([(.14,.66),(.02,.60),(.03,.42),(.14,.36)],.034),([(.14,.36),(.20,.34),(.21,.40),(.16,.43)],.026),([(.66,.82),(.78,.80),(.84,.84),(.82,.88)],.026),([(.27,.50),(.34,.46),(.41,.46),(.47,.51)],.016),([(.24,.60),(.31,.56),(.39,.56),(.44,.61)],.016)]
def chalk_dog():
    sk="chalk_dog"; smoke(sk); N=512; F=fbm(N,N,4,5,5,.6); out=[]
    for k in range(4):
        a=draw(N,SLEEP[:6] if k==0 else SLEEP if k==1 else AWAKE,seed=3+40*k); al=chalky(a,20+k)
        if k==3: a=draw(N,SLEEP,seed=43); al=np.clip(blur(chalky(a,23),(1,9))*1.5,0,1)*ss(F,.38,.60)
        out.append((.90+.10*noise(N,N,3,3,k),framed(al,4)))
    save(sk,"drawing",quad_sheet(out))
    # the line round it: half drawn, nearly, whole, rubbed out
    x,y=xy(N); r=np.hypot(x,y); th=(np.arctan2(y,x)/(2*PI)+1)%1; out=[]
    for k in range(4):
        end=[.40,.78,1.08,1.08][k]; w=.034*(1+.35*np.sin(th*2*PI*2+1)); R=.90+.012*np.sin(th*2*PI*3); a=ss(w-np.abs(r-R),0,.010)*(th<end); a2=ss(.012-np.abs(r-R+.085-.02*th),0,.008)*(th>.12)*(th<min(end,.92)); al=chalky(np.clip(a+a2,0,1),40+k)
        if k==3: al*=ss(F,.45,.62)
        out.append((np.ones((N,N)),framed(al,3)))
    save(sk,"ring",quad_sheet(out))
    # bark: broad chalk strokes that fly, rows as in the ink sheet: starting, full, wearing, dust
    W,H=1024,256; Rr=[]
    for k in range(4):
        c=Canvas(W,H,2); q=np.linspace(0,1,80); a0,a1=((.45,.97),(.04,.98),(.10,.96),(.20,.93))[k]
        for i,(o,wd) in enumerate(((0,.42),(-.27,.16),(.28,.14))): c.stroke(np.c_[W*(a0+(a1-a0)*q),H/2+o*H*(1-.25*q)+5*np.sin(q*5+i)],H*wd*(1 if k<2 else .8),0,1,press=lambda f:(min(1,f/.25)**.6)*(1-f)**.30+.02,dry=.05,seed=60+i,bristles=20,wob=.03)
        a=chalky(margin(cov(c),6),70+k)
        if k>1: a*=ss(fbm(W,H,5,90+k,4,.6,3.),[0,0,.42,.56][k],[0,0,.55,.66][k])
        Rr.append(rgba(.88+.12*noise(W,H,2,4,k),margin(a,4)))
    save(sk,"bark",np.concatenate(Rr,0))
    # coat: 1024. top 768 px = the dog from the side (x -2.3 .. 3.1, z 0 .. 4.05 at 189.6 px a stud), below: plain coat for faces that look forward, back or up
    N=1024; px=189.6; X=lambda a:(a+2.3)*px; Z=lambda b:768-b*px*.94; c=Canvas(N,768,2); r=np.random.default_rng(5); ink=[]; st=lambda P,w_,s:c.stroke(np.array([[X(a),Z(b)] for a,b in bez(P)]),w_*px,0,1,press=lambda f:min(1,.3+f*4)*(1-.55*f),dry=.45,seed=s,wob=.04)
    for i,(P,w_) in enumerate((([(-1.3,2.75),(-.9,2.95),(-.4,2.9),(.0,2.65)],.20),([(-1.0,2.45),(-.7,2.6),(-.3,2.55),(.0,2.3)],.13),([(.55,2.75),(.75,2.4),(.75,2.0),(.55,1.7)],.17),([(.2,2.1),(.35,1.9),(.35,1.7),(.2,1.5)],.10),([(-1.55,1.7),(-1.3,1.55),(-1.15,1.3),(-1.2,1.05)],.14),([(1.15,3.35),(1.25,3.6),(1.5,3.8),(1.75,3.85)],.10),([(-1.0,1.35),(-.5,1.2),(.1,1.2),(.6,1.35)],.12))): st(P,w_,100+i)
    for x0 in(-1.3,-1.12,.86,1.04): st([(x0,.32),(x0,.24),(x0+.02,.14),(x0+.03,.05)],.07,130)
    inkm=cov(c); side=np.zeros((768,N)); y,xx=np.mgrid[0:768,0:N]; zz=(768-y)/px/.94; gr=fbm(N,768,7,3,5,.6,1.6); base=.86+.12*ss(gr,.2,.8)-.18*(1-ss(zz,.3,1.9))*(.5+.5*gr); ln=Canvas(N,768,2)
    for i in range(900): a,b=r.uniform(0,N),r.uniform(0,768); L=r.uniform(18,60); an=r.normal(.45,.35); ln.stroke(np.array([[a,b],[a+L*.5*math.cos(an),b+L*.5*math.sin(an)+3],[a+L*math.cos(an),b+L*math.sin(an)]]),r.uniform(3,7),0,1,press=lambda f:math.sin(PI*min(1,f+.05)),dry=.2,seed=i,bristles=3)
    fur=cov(ln); g=base*(1-.15*fur*(1-ss(gr,.40,.60)))+.07*fur*ss(gr,.40,.60); col=np.dstack([g*1.0,g*.965,g*.89]); inkc=np.array([.085,.080,.095]); m=np.clip(inkm*ss(gr,.05,.22),0,1)[...,None]; col=col*(1-m*.92)+inkc*m*.92
    im=Image.fromarray((np.clip(col,0,1)*255).astype(np.uint8)); d=ImageDraw.Draw(im); dot=lambda a,b,rx,ry,cc:d.ellipse([X(a)-rx*px,Z(b)-ry*px,X(a)+rx*px,Z(b)+ry*px],fill=cc)
    full=np.zeros((N,N,3)); full[:768]=np.asarray(im,float)/255; full[768:]=np.clip(col[60:316]*1.0,0,1); patch=np.clip(base[100:356]*(1-.18*fur[100:356]),0,1); full[768:]=np.dstack([patch,patch*.965,patch*.89]); full[960:,:128]=(.62,.07,.05); full[960:,128:256]=(.86,.62,.22); full[960:,256:384]=(.07,.065,.08); full[960:,384:512]=(.45,.10,.10); full[960:,512:640]=(.97,.95,.90); savec(sk,"dog_color",full); H=np.zeros((N,N)); H[:768]=fur*9+gr*5; H[768:960]=fur[100:292]*9; savec(sk,"dog_normal",normal(blur(H,1.),.4)*.5+.5)
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
