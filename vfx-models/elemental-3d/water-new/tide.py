"""Rising Tide in the style of Water Lash. Studs for a wave 16 wide and 9 high; x = along the crest, y = the way it goes, z up. tide0-5: it rolls (goes round without a jump, the crest runs along
sideways); crash0-5: the lip comes down, the water leaps up in front of it, spreads, tears into patches, drops. Own picture wave.png: the four colours of Water Lash, streaks up the face and over."""
import os, numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
import ball as B
wl,ss,TAU,H=B.wl,B.ss,B.TAU,B.HERE
N,M=60,40; X=np.linspace(-1,1,N)
#        back foot ........................ crest ............ lip tip | under the lip ........ face ............ toe
CURL=np.array([(-1.25,0),(-.98,.10),(-.72,.28),(-.47,.55),(-.24,.82),(-.02,.97),(.18,1.0),(.38,.95),(.55,.84),(.66,.68),(.55,.735),(.40,.77),(.24,.72),(.12,.58),(.07,.41),(.09,.25),(.19,.11),(.36,.03),(.50,0)])
LOW=np.array([(-1.25,0),(-.98,.20),(-.72,.42),(-.47,.64),(-.24,.82),(-.02,.94),(.18,1.),(.36,.98),(.54,.90),(.70,.78),(.80,.66),(.89,.54),(.97,.42),(1.04,.32),(1.10,.23),(1.15,.15),(1.20,.09),(1.25,.04),(1.30,0)]); TIP=9/18
def curve(P,t):
    i=np.clip((t*18).astype(int),0,17); f=(t*18-i)[:,None]; g=lambda j:P[np.clip(j,0,18)]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
T=np.sort(np.concatenate([np.linspace(0,TIP,22),np.linspace(TIP,1,19)[1:]])); M=len(T)-1
near=np.exp(-((T-TIP)/.13)**2)
def crest(ph): # runs sideways, comes back to itself after one round of ph
    big=.55*np.cos(X*5.1-ph)+.45*np.cos(X*8.3+ph+1.); fine=.5*np.cos(X*19-2*ph)+.3*np.cos(X*31+3*ph+.7)+.35*np.cos(X*13+ph+2.); return big,np.clip(.45+.62*fine+.25*big,0,1.25)
def body(A,ph,hs,pitch,low,thr,seed=4):
    big,fing=crest(ph); env=np.clip(1-np.abs(X)**3.2,0,1)**.62; r=np.random.default_rng(seed); q=gaussian_filter(r.standard_normal((N,M+1)),(2.2,2.),mode="nearest"); q/=np.abs(q).max(); keep=np.ones((N,M+1))
    if thr>0: g=gaussian_filter(r.standard_normal((N,M+1)),(2.,2.6),mode="nearest"); g=(g-g.min())/(g.max()-g.min()); keep=ss(thr,thr+.2,g)
    P=curve(CURL,T)*(1-low)+curve(LOW,T)*low; V=[];UV=[];F=[]
    for i in range(N):
        h=9*hs*env[i]*(1+.10*big[i]); wide=5.2*(.40+.60*env[i])*(1+.05*big[i]); y=P[:,0]*wide+.45*q[i]*env[i]; z=P[:,1]*h
        lip=near*(.35+1.35*fing[i])*env[i]*(1-.85*low); y=y+lip*(1.15+3.4*pitch); z=z-lip*(.55+pitch*5.2*hs)-near*pitch*2.2*hs*env[i]
        ridge=.22*env[i]*np.sin(X[i]*46+T*9+ph)*np.sin(np.pi*np.clip(T*1.05,0,1)); y=y-ridge*(T<TIP)+ridge*(T>=TIP); z=np.maximum(z+.25*q[i]*env[i]*(P[:,1]>.05),0)*keep[i]
        for c in range(M+1): v=(TIP-T[c])/TIP*.46 if T[c]<=TIP else 1-(T[c]-TIP)/(1-TIP)*.46; V.append((X[i]*8,y[c]-.6,z[c]-.05)); UV.append((X[i]*1.15+.06*np.sin(T[c]*5)+ph*.03,1-v))
    for i in range(N-1):
        for c in range(M):
            a,b=i*(M+1)+c,i*(M+1)+c+1; p,s=a+M+1,b+M+1
            if thr>0 and max(keep[i,c],keep[i,c+1],keep[i+1,c],keep[i+1,c+1])<=0: continue
            F+=[(a,p,b),(b,p,s)]
    B.join(A,V,F,UV); return np.array(V).reshape(N,M+1,3),env,fing
def claw(A,P,b,j,k,m=8,flat=1.4): v,f,uv=wl.tube(P,b*flat,b*.75,.35*ss(.3,.8,np.linspace(0,1,len(P))),j,m=m,flute=.1,ulen=.3,up=np.array([.03,.02,1.]),tw=3); B.join(A,v,wl.fix(np.array(v)-P.mean(0),f),[(x+j*.137+k*.05,1-(.075+.075*np.cos(TAU*z))) for x,z in uv])
def drops(A,w,k): v,f,uv=[],[],[]; wl.drops(v,f,uv,w,k); B.join(A,v,wl.fix(v,f),[(x*.2,1-(.10+.10*z)) for x,z in uv])
def tide(k):
    A=[[],[],[]]; ph=k*TAU/6; S,env,fing=body(A,ph,1.,0,0,0); tip=S[:,np.argmin(np.abs(T-TIP))]; r=np.random.default_rng(15); w=[]
    for j in range(15): # claws of foam that hang off the lip and curl under
        x=-.86+1.72*(j+r.uniform(-.3,.3))/14; i=int((x+1)/2*(N-1)); e=env[i]; l=(.7+.9*r.random())*(1+.35*np.cos(ph+j*2.1))*e; u=np.linspace(0,1,10); o=tip[i]+np.array([0,-.55,.28]); P=o+np.stack([.35*np.sin(u*3+j)*u*l,(1.25*np.sin(u*2.5))*l*.9,-(1.25*u**1.7)*l*1.15],1); claw(A,P,.36*e*(1.02-.86*u**1.3)*r.uniform(.75,1.15),j,k)
        for _ in range(2): w.append((o+np.array([r.normal(0,.5),r.uniform(.6,2.4),r.uniform(-1.6,1.1)]),np.array([0,1,.1]),r.uniform(.07,.16)))
    drops(A,w,k); wl.save("tide%d"%k,*A)
#     height pitch low  holes leap: high forward from  drops
FALL=[(.94,.42,.10,0, 0,0,0, 34),(.74,.80,.42,0, 2.6,.8,0, 50),(.50,.55,.80,0, 6.0,1.8,0, 72),(.31,0,1.,.30, 6.6,3.2,.34, 90),(.17,0,1.,.50, 5.0,4.4,.62, 100),(0,0,0,0, 0,0,0, 100)]
def crash(k):
    hs,pitch,low,thr,leap,fwd,u0,nd=FALL[k]; A=[[],[],[]]; ph=k*.35
    if hs: S,env,fing=body(A,ph,hs,pitch,low,thr); 
    r=np.random.default_rng(52); E=lambda x:max(0,1-abs(x)**3)**.6
    for j in range(23 if leap else 0): # where the lip meets the ground the water leaps up and on, all along it, in uneven spurts; later these let go
        x=-.9+1.8*(j+r.uniform(-.42,.42))/22; e=E(x); tall=leap*(.25+.95*r.random()**1.5)*e; y0=5.0+r.uniform(-.7,.7); lean=fwd*r.uniform(.4,1.2); u1=r.uniform(.8,1.); u=np.linspace(u0,u1,13); q=(u-u0)/(u1-u0); side=x*1.6*u; drop=(0,0,0,1.2,3.4)[k]*r.uniform(.5,1.2)
        P=np.stack([x*8+side+.25*np.sin(u*5+j),y0+lean*u**1.2,np.maximum(.1,tall*np.sin(u*1.9)-drop*u+.05)],1); b=[0,.52,.54,.42,.30][k]*r.uniform(.55,1.25)*e*((1-.86*q**1.3)*(1+.2*np.sin(q*8+j)) if u0==0 else np.sin(np.pi*np.clip(.06+.9*q,0,1))**.7); claw(A,P,b,j,k,8,1.25)
    r=np.random.default_rng(66); w=[]
    for _ in range(nd): # the same drops first
        x=r.uniform(-.95,.95); e=E(x); g=r.random(); s=r.uniform(.07,.19); hi=[6.,6.5,7.2,6.4,4.6,2.6][k]; w.append((np.array([x*(8+[0,.2,.5,.9,1.2,1.4][k]),[2.6,4.2,5.4,6.6,7.4,8.][k]+r.normal(0,1.1)+[.3,.8,1.4,2.2,2.8,3.2][k]*g,max(.15,hi*e*g*r.uniform(.6,1.1)+.2)]),np.array([.15*x,.8,[.4,.8,1,0,-.8,-1][k]]),s))
    drops(A,w,k); wl.save("crash%d"%k,*A)
def paint():
    W,Q=1024,512; rg=np.random.default_rng(3); v=np.arange(Q)[:,None]/Q; nz=lambda sx,sy:(lambda a:a/a.std())(gaussian_filter(rg.standard_normal((Q,W)),(sy,sx),mode="wrap"))
    lean=lambda a,n:np.stack([np.roll(a[i],int(n*np.sin(TAU*i/Q)*40)) for i in range(Q)]); big,mid,fine=nz(26,60),lean(nz(6,46),1),lean(nz(2.4,26),1); lace=np.abs(nz(6,8))-.55+.35*nz(3,4); L=np.zeros((Q,W)); A=np.zeros((Q,W))
    def put(val,a): nonlocal L,A; a=np.clip(a,0,1); o=a+A*(1-a); L=np.where(o>1e-4,(val*a+L*A*(1-a))/np.maximum(o,1e-4),L); A=o
    face=ss(.99,.80,v)*ss(.54,.66,v); back=ss(.03,.16,v)*ss(.46,.30,v)     # v: 0 = the lip, up to .46 over the back, 1 down to .54 under the lip and down the face
    put(0.,.62*ss(.82,.93,v)*ss(1.,.965,v)); put(0.,.30*ss(.5,1.,mid+.4*big)*(face+back)); wide=lean(nz(15,40),1); put(0.,.36*ss(.45,.7,-wide+.3*mid)*(face+back)); put(1.,.30*ss(-.2,.9,big+.5*wide)*(face+back)); put(1.,.42*ss(.35,.55,wide+.35*mid)*(face+back)); put(1.,.40*ss(1.0,1.25,mid*.75+fine*.35+.5*wide)*(face+back)); put(1.,.75*ss(1.75,1.95,fine*.8+wide*.9)*(face+back))
    run=.055+.05*np.clip(nz(16,1)[:1]*1.,-.6,2.4)+.03*mid; e0=np.minimum(v,1); m=ss(.014,-.014,e0-run)*ss(-.42,-.25,lace+1.4*(run-e0)/np.maximum(run,.02)*.6); put(1.,.98*m); e1=1-v; put(1.,.97*ss(.012,-.012,e1-(.028+.02*nz(12,1)[:1]+.012*mid)))
    toe=np.abs(v-.5); f=.075+.022*nz(22,1)[:1]+.015*mid; put(1.,.95*ss(.012,-.012,toe-f)*ss(-.35,-.18,lace+1.1*(f-toe)/.05*.5)); put(1.,.85*ss(1.7,1.85,np.abs(nz(4,5))+.4*mid)*(face+back))
    g=np.clip(.46*(1-A)+L*A,0,1); deep,sea,light,foam=[np.array(q)/255 for q in ((8,44,84),(24,112,168),(96,186,214),(244,251,253))]; t=g[...,None]; c=np.where(t<.46,deep+(sea-deep)*ss(0,.46,t),np.where(t<.74,sea+(light-sea)*ss(.46,.74,t),light+(foam-light)*ss(.74,.95,t))); Image.fromarray((np.clip(gaussian_filter(c,(.6,.6,0)),0,1)*255).astype(np.uint8)).save(os.path.join(H,"wave.png"))
if __name__=="__main__":
    paint()
    for k in range(6): tide(k); crash(k)
