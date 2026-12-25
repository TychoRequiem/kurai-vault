"""Richer energy and cord sheets (Helper M): coloured light with body, like flame, instead of thin threads; light on the ground without a drawn edge. python tex7.py <skill>"""
from tex4 import *
MINT_=((.02,.16,.11),(.05,.46,.29),(.28,.86,.55),(.80,1.,.84))
VIO_=((.09,.05,.22),(.28,.17,.56),(.62,.50,.90),(.95,.90,1.))
def ramp4(g,pal,st=(.0,.30,.62,.95)):
    """grey 0..1 -> deep rim, colour, light, hot heart"""
    g=np.clip(g,0,1); return np.dstack([np.interp(g,st,[p[i] for p in pal]) for i in range(3)])
def ridge(n): return 1-np.abs(n*2-1)
def wisp(sk,name="wisp",pal=MINT_,seed=3,wide=1.):
    """living light along u, 0 tail .. 1 head: tongues that split off, folds with a light and a dark side. 4 rows: shooting out, full, tearing, last shreds"""
    W,H=1024,256; y,x=np.mgrid[0:H,0:W]; u=x/W; v=(y-H/2)/(H/2); R=[]; wv=fbm(W,H,2,seed,3,.5,2.)-.5
    for k in range(4):
        w1=fbm(W,H,3,seed+k*7,4,.55,2.); w2=fbm(W,H,3,seed+k*7+1,4,.55,2.); sx=np.clip(x+(w1-.5)*150,0,W-1); sy=np.clip(y+(w2-.5)*70,0,H-1)
        a=map_coordinates(fbm(W,H,5,seed+k*7+2,5,.58,5.),[sy,sx],order=1,mode="grid-wrap"); b=map_coordinates(fbm(W,H,9,seed+k*7+3,4,.6,7.),[sy,sx],order=1,mode="grid-wrap")
        a0,a1=[(.30,.985),(.02,.98),(.04,.96),(.10,.92)][k]; f=np.clip((u-a0)/(a1-a0),0,1); in_=(u>a0)&(u<a1); wd=wide*[.66,.92,.84,.66][k]*f**[.9,.55,.5,.5][k]*np.clip((1-f)*4.5,0,1)**.62*in_
        c=wv*.5*(1-f*.5)+.10*np.sin(u*7+seed+k); d=np.where(wd>1e-3,1-np.abs(v-c)/np.maximum(wd,1e-3),-1); q=d+(a-.5)*1.5+(b-.5)*.55-[0,0,.26,.52][k]
        al=ss(q,.0,.42)*np.clip((1-np.abs(v))*6,0,1)*np.clip(f*9,0,1)*in_; hot=ss(q,.25,1.35)*.62+.42*ridge(b)**3*ss(q,.15,.6); H_=(a*.7+b*.5)*22+np.sqrt(np.clip(d,0,1))*14; li=np.clip(normal(blur(H_,1.6),.5)@np.array([-.42,.62,.66]),0,1)
        R.append(np.dstack([ramp4(hot*(.62+.55*li)+.10,pal),margin(al,4)]))
    A=np.concatenate(R,0); savec(sk,name,A[...,:3],A[...,3])
def groundlight(sk,name="spread",pal=MINT_,seed=5):
    """light that runs out over the stones, 2x2: tongues and mist without an edge"""
    N=512; x,y=xy(N); r=np.hypot(x,y); th=np.arctan2(y,x); C4=[]
    for k in range(4):
        n0=fbm(N,N,3,seed+k,4,.55); xx,yy=x+(n0-.5)*.42,y+(fbm(N,N,3,seed+9+k,4,.55)-.5)*.42; rr=np.hypot(xx,yy); t2=np.arctan2(yy,xx); n=map_coordinates(fbm(N,N,7,seed+20+k,5,.6),[(rr*95-k*14)%N,(t2/(2*PI)*N*2)%N],order=1,mode="grid-wrap")
        R0,R1=[(.0,.62),(.10,.86),(.30,.95),(.44,.97)][k]; e=np.clip((rr-R0)/(R1-R0),0,1); pr=np.where(rr<R0,np.clip(rr/max(R0,.01),0,1)**2.2,1-e)*[1.1,1.,.86,.7][k]; q=pr+(n-.5)*1.25-[.12,.12,.26,.42][k]; al=framed(ss(q,.0,.55)*(1-ss(r,.80,.98)),4)*[1,.95,.85,.7][k]; C4.append(np.dstack([ramp4(ss(q,.15,1.1)*.75+.3*ridge(n)**4*ss(q,.1,.5),pal),al]))
    A=np.concatenate([np.concatenate(C4[:2],1),np.concatenate(C4[2:],1)],0); savec(sk,name,A[...,:3],A[...,3])
def cord2(sk,name="cord",c1=(.80,.71,.54),c2=(.10,.36,.26),gl=(.55,1.,.74)):
    """hand-twisted cord: two linen strands and a jade one, worn fibres, dark grooves; light only seeps out of the grooves. u along (tiles), v round (tiles)"""
    N=512; y,x=np.mgrid[0:N,0:N]/N; w=fbm(N,N,4,2,4,.55); q=x*3+y+(w-.5)*.10; t=q%1; k=np.floor(q)%3; h=np.sqrt(np.clip(.25-(t-.5)**2,0,1))*2; f1=fbm(N,N,20,7,4,.6,3.); f2=.5+.5*np.sin((q*9-y*5+(f1-.5)*.6)*2*PI); g=(.20+.80*h**.9)*(.70+.30*f2)*(.72+.52*f1); d=np.minimum(t,1-t)
    col=np.where((k==1)[...,None],np.array(c2),np.array(c1)*(1-.10*(k==2)[...,None])); dirt=.78+.40*fbm(N,N,3,15,4,.6); gr=(np.exp(-(d/.055)**2)*(.35+.9*fbm(N,N,6,33,3)))[...,None]; savec(sk,name+"_color",np.clip(col*(g*dirt)[...,None]*1.25+np.array(gl)*np.clip(gr,0,1)*.55,0,1)); savec(sk,name+"_normal",normal(blur(h*30+f2*3.4+f1*5,.8),.42)*.5+.5); savec(sk,name+"_glow",np.dstack([np.clip(gr[...,0]+.10*h*f1,0,1)]*3))
def second_heart(): sk="second_heart"; [os.remove(f"{folder(sk)}/{f}") for f in os.listdir(folder(sk)) if f.endswith(".png")]; cord2(sk); wisp(sk); groundlight(sk); motes(sk)
HORN_=((.10,.05,.02),(.42,.25,.10),(.80,.62,.32),(1.,.93,.70))
def sheet4(L): return np.concatenate([np.concatenate(L[:2],1),np.concatenate(L[2:],1)],0)
def husk(sk,name="husk"):
    """shed skin, thin as a cicada's: plates that overlap, fine fibres, darker stains; lit from inside through the thin spots. 2x2: whole, cracked, breaking, last shreds; + normal, glow (thin spots, crack edges)"""
    N=512; y,x=np.mgrid[0:N,0:N]/N; F=fbm(N,N,4,3,5,.6); fi=fbm(N,N,22,8,4,.6,.22); q=y*6+.22*np.sin(x*2*PI*2+1)+(F-.5)*.9; t=q%1; pl=np.clip(1-t,0,1)**.7; lip=np.exp(-((t-.04)/.05)**2); r=np.random.default_rng(4); P=r.random((26,2)); D=np.sort(np.stack([np.hypot(np.abs((x-a+.5)%1-.5),np.abs((y-b+.5)%1-.5)) for a,b in P]),0); w=D[1]-D[0]+(F-.5)*.02; vein=(1-ss(w,.002,.016))*ss(fbm(N,N,3,40,3),.35,.65)
    H=pl*20+fi*7+vein*5+F*6; n=normal(blur(H,1.),.42); li=np.clip(n@np.array([-.4,.6,.69]),0,1); g=(.20+.36*pl+.22*fi+.30*(F-.4)+.30*lip-.16*vein)*(.55+.75*li); thin=ss(F,.52,.80)*(.5+.5*fi); fld=.60*F+.40*ss(D[0]/D[0].max(),0,1); fld=(fld-fld.min())/(fld.max()-fld.min()); C4=[];G4=[]
    for k in range(4):
        cut=[-1,.24,.44,.66][k]; al=ss(fld,cut,cut+.012)*np.clip(.90-.22*thin+.1*lip,0,1); e=(1-ss(fld,cut+.004,cut+.040))*(al>0) if k else np.zeros((N,N)); cr=(1-ss(np.abs(w-.004),.0,.007))*(k>0)*ss(F,.38,.50); c=ramp4(np.clip(g+.10*thin,0,1)*1.05,HORN_)*(1-.75*cr[...,None]); c=c*(1-e[...,None]*.6)+np.array([.62,1.,.72])*e[...,None]*.6; C4.append(np.dstack([c,al])); G4.append(np.clip(.55*thin+e+.25*lip,0,1))
    A=sheet4(C4); savec(sk,name,A[...,:3],A[...,3]); savec(sk,name+"_glow",np.dstack([sheet4(G4)]*3)); savec(sk,name+"_normal",np.tile(n*.5+.5,(2,2,1)))
def cut(sk,name="cut"):
    """a tear in the cloth with a dull red inside: painted, no blood"""
    N=256; x,y=xy(N); n=fbm(N,N,5,3,4,.6); n2=fbm(N,N,14,5,4,.6,3.); f=np.clip(1-(x/.93)**2,0,1); w=.17*f**.8*(1+.9*(n-.5)); d=w-np.abs(y+.10*np.sin(x*3)+.05*(n-.5)); al=framed(ss(d,-.02,.02)*(f>0),3); g=ss(d,.02,.12); c=np.array([.10,.045,.04])*(1-g[...,None])+np.array([.27,.055,.04])*g[...,None]*(.55+.8*n2[...,None]); fr=ss(-d,-.05,.01)[...,None]; savec(sk,name,np.clip(c*(1-fr*.5),0,1),al)
def clear(sk): [os.remove(f"{folder(sk)}/{f}") for f in os.listdir(folder(sk)) if f.endswith(".png")]
def shed_skin(): sk="shed_skin"; clear(sk); husk(sk); cut(sk); wisp(sk,seed=6); flakes(sk); smoke(sk); motes(sk)
if __name__=="__main__":
    for s in sys.argv[1:]: globals()[s]()
