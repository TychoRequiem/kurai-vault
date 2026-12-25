"""River Jet in the style of Water Lash: jet0-3 = the stream (14 studs long, stretched to the length it has), jethead0-3 = the heavy head that runs in front. Studs for a jet of 2.2 wide.
y = flight, 0 = at the hands. Four moments each, shown in turn while they spin round the flight."""
import numpy as np
from scipy.ndimage import gaussian_filter
import ball as B
wl,ss,TAU=B.wl,B.ss,B.TAU; L=14.
def path(s,ph,amp=.34): e=ss(0,.35,s)*ss(1,.8,s)*amp; return np.stack([e*np.sin(s*TAU*1.6+ph),s*L,e*np.cos(s*TAU*1.25+ph*1.4)],1)
def jet(k):
    A=[[],[],[]]; ph=k*TAU/4; r=np.random.default_rng(20+k); n,m=64,18; s=np.linspace(0,1,n); P=path(s,ph)
    lump=gaussian_filter(r.standard_normal((n,m)),(2.2,1.6),mode="wrap"); lump/=np.abs(lump).max(); R=(.16+.84*ss(-.02,.55,s))*(1+.13*np.sin(s*TAU*3.2-ph))*(1-.25*ss(.9,1,s)); V=[];UV=[];F=[]
    for i in range(n):
        for c in range(m+1):
            a=TAU*c/m; tw=s[i]*TAU*1.15; q=R[i]*(1+.20*np.cos(3*(a-tw)+ph)+.15*lump[i,c%m]); V.append((P[i,0]+q*np.cos(a),P[i,1],P[i,2]+q*np.sin(a))); UV.append((-s[i]*L/5.3+ph*.16,c/m-tw/TAU))
    for i in range(n-1):
        for c in range(m): a,b=i*(m+1)+c,i*(m+1)+c+1; F+=[(a,b,a+m+1),(b,b+m+1,a+m+1)]
    B.join(A,V,wl.fix(np.array(V)-[0,L/2,0],F),UV)
    for j in range(5): # strands that wind round the stream and come loose at their ends
        s0=r.uniform(.04,.42); s1=min(.99,s0+r.uniform(.34,.6)); u=np.linspace(0,1,24); t=s0+(s1-s0)*u; a=TAU*j/5+ph*.7+u*TAU*r.uniform(.5,.85); C=path(t,ph); rad=np.interp(t,s,R)*1.0+.10+.42*(2*u-1)**4+.12*np.sin(u*7+j)
        C=C+np.stack([rad*np.cos(a),0*u,rad*np.sin(a)],1); b=r.uniform(.17,.28)*np.sin(np.pi*np.clip(.03+.94*u,0,1))**.7; v,f,uv=wl.tube(C,b*1.3,b*.8,.35*np.sin(np.pi*u),j+9*k,m=8,flute=.08,ushift=j*.19+k*.2,ulen=1.4,up=np.array([.03,.02,1.]),tw=3); B.join(A,v,wl.fix(np.array(v)-C.mean(0),f),uv)
    w=[]
    for _ in range(16): t=r.uniform(.15,.97); a=r.uniform(0,TAU); q=r.uniform(1.25,1.9); c=path(np.array([t]),ph)[0]; w.append((c+np.array([q*np.cos(a),0,q*np.sin(a)]),np.array([.2*np.cos(a),1,.2*np.sin(a)]),r.uniform(.05,.12)))
    v,f,uv=[],[],[]; wl.drops(v,f,uv,w,k); B.join(A,v,wl.fix(v,f),uv); wl.save("jet%d"%k,*A)
def head(k):
    A=[[],[],[]]; ph=k*TAU/4; r=np.random.default_rng(60+k); V,F,UV=B.body(13+k,ph,26,26); q=np.array(V); q[:,1]=np.where(q[:,1]>0,q[:,1]*.85,q[:,1]*.75); q*=1.25; B.join(A,q,wl.fix(q,F),[(u,v-.12) for u,v in UV])
    for j in range(6): # short flat lips that lie against it and fold back into the stream, no two alike
        a0=TAU*j/6+r.uniform(-.35,.35); l=r.uniform(.9,2.3); u=np.linspace(0,1,14); a=a0+r.uniform(.5,1.1)*u; rad=1.02+.30*np.sin(np.pi*u**.8)*r.uniform(.5,1.2)-.22*u; y=.42-l*u
        P=np.stack([rad*np.cos(a),y,rad*np.sin(a)],1); b=r.uniform(.24,.40)*np.sin(np.pi*np.clip(.12+.86*u,0,.985))**.8; v,f,uv=wl.tube(P,b*1.9,b*.7,.6*ss(.2,.8,u),j+k*11,m=8,flute=.12,ushift=j*.17+k*.2,ulen=.6,up=np.array([.03,.02,1.]),tw=3); B.join(A,v,wl.fix(np.array(v)-P.mean(0),f),[(x,z+.06) for x,z in uv])
    w=[]
    for _ in range(12): a=r.uniform(0,TAU); q=r.uniform(1.35,1.95); w.append((np.array([q*np.cos(a),r.uniform(-2,.5),q*np.sin(a)]),np.array([.8*np.cos(a),-.8,.8*np.sin(a)]),r.uniform(.05,.12)))
    v,f,uv=[],[],[]; wl.drops(v,f,uv,w,k); B.join(A,v,wl.fix(v,f),uv); wl.save("jethead%d"%k,*A)
if __name__=="__main__":
    for k in range(4): jet(k); head(k)
