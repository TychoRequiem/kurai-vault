"""Water Ball in the style of Water Lash (SmexyWaffles, 25 December 2026): solid twisted bodies of water with torn tails, one painted picture.
Plain Python (numpy, scipy, Pillow). Unit = radius of the ball; y = flight, z = up. Writes tri/*.tri (position, normal, uv). Paint: water.png of Water Lash.
ball0-3: moments of the flight, shown in turn while the body spins round its flight. burst0-3: it breaks on whoever it meets."""
import os,sys
import numpy as np
from scipy.ndimage import gaussian_filter
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"../../pvp-moves/src"))
import water_lash as wl
wl.TRI=os.path.join(HERE,"tri"); os.makedirs(wl.TRI,exist_ok=True); TAU=2*np.pi; ss=wl.ss
TILE=2.6 # units along for one picture
def join(A,v,f,uv): o=len(A[0]); A[0].extend(map(tuple,v)); A[1].extend(tuple(o+int(i) for i in t) for t in f); A[2].extend(map(tuple,uv))
def body(seed,ph,n=36,m=30):
    r=np.random.default_rng(seed); lump=gaussian_filter(r.standard_normal((n,m)),(2.4,2.0),mode="wrap"); lump/=np.abs(lump).max()
    h=np.linspace(0,1,n); y=np.where(h<.5,-2.3+(h/.5)*2.2,-.1+1.1*np.sin((h-.5)/.5*np.pi/2)); V=[];UV=[];F=[]
    for i in range(n):
        q=y[i]; R=np.sqrt(max(0,1-max(0,q/1.0)**2)) if q>0 else (max(0,(q+2.42)/2.42))**1.15
        tail=ss(.1,-2.2,q); sx,sz=.20*np.sin(q*2.1+ph)*tail,.16*np.cos(q*1.8+ph*1.3)*tail
        for k in range(m+1):
            a=TAU*k/m; tw=1.15*q; R2=R*(1+(.07+.20*tail)*np.cos(3*(a-tw)+ph)+.11*lump[i,k%m])
            V.append((sx+R2*np.cos(a),q,sz+R2*np.sin(a))); UV.append((-q/TILE+ph*.13,2*k/m-tw*2/TAU))
    for i in range(n-1):
        for k in range(m): a,b=i*(m+1)+k,i*(m+1)+k+1; c,d=a+m+1,b+m+1; F+=[(a,b,c),(b,d,c)]
    return V,wl.fix(V,F),UV
def ball(k):
    A=[[],[],[]]; ph=k*TAU/4; join(A,*body(3+k,ph)); r=np.random.default_rng(40+k)
    for j in range(6): # torn tongues that wind off the body and stream behind it
        a0=TAU*j/6+ph*.5+r.uniform(-.25,.25); L=r.uniform(1.5,2.7); s=np.linspace(0,1,14); a=a0+1.5*s; q=-.05-L*s; rad=.86*(1-.45*s)+.16*np.sin(s*5+ph+j)*s
        P=np.stack([rad*np.cos(a),q,rad*np.sin(a)],1); b=r.uniform(.20,.32)*np.sin(np.pi*np.clip(.18+.82*s,0,.985))**.8
        v,f,uv=wl.tube(P,b*1.25,b*.8,.45*ss(.3,.8,s),j+k*9,m=8,flute=.08,ushift=j*.17+k*.2,ulen=.9,up=np.array([.03,.02,1.]),tw=4); join(A,v,wl.fix(v,f),uv)
    w=[]
    for _ in range(9): a=r.uniform(0,TAU); q=r.uniform(-3.2,-.7); w.append((np.array([np.cos(a)*r.uniform(.6,1.15),q,np.sin(a)*r.uniform(.6,1.15)]),np.array([.1*np.cos(a),-1,.1*np.sin(a)]),r.uniform(.035,.085)))
    v,f,uv=[],[],[]; wl.drops(v,f,uv,w,k); join(A,v,wl.fix(v,f),uv); wl.save("ball%d"%k,*A)
def sheet(A,seed,reach,curl,th,hole,fall,torn,m=84,n=11):
    """one torn sheet of water, thrown open like a bowl that folds back. The rim runs out in fingers of every length; foam sits on the rim (v = 0)"""
    r=np.random.default_rng(seed); a=TAU*np.arange(m)/m
    def nz(sm): x=gaussian_filter(r.standard_normal(m),sm,mode="wrap"); return x/np.abs(x).max()
    fing=np.clip(.45+.75*nz(1.5),0,1)**1.5; big=nz(6); R=reach*(.66+.16*big+torn*fing); I=hole*reach*(1+.35*nz(3)); fold=nz(2.2); back=1+.45*nz(5)
    W=np.maximum(R,I+.12)-I; close=ss(.36,.75,W) if hole>.5 else np.ones(m) # where the sheet gets thin it tears through, and the pieces close to an edge
    V=[];UV=[];F=[]
    for side in (1,-1):
        for i in range(n+1):
            q=i/n; rho=I+(np.maximum(R,I+.12)-I)*q; x=rho/reach; thick=th*(.55+.45*np.sin(np.pi*min(1,q*1.15)))*(1-.0*q)*np.sqrt(np.clip(1-q**6,0,1))*(1 if hole==0 else np.sqrt(np.clip(q*5,0,1)))*close
            y=-curl*back*x**2*reach+.16*fold*x*reach*.6+side*thick*(1+.35*fold); z=rho*np.sin(a)-fall*x**2
            for k in range(m+1): j=k%m; V.append((rho[j]*np.cos(a[j]),y[j],z[j])); UV.append((k/m*3+.12*q, (.27*(1-q)**.8+.012)*side%1 if side>0 else 1-(.27*(1-q)**.8+.012)))
    o=(n+1)*(m+1)
    for i in range(n):
        for k in range(m):
            p,q,c,d=i*(m+1)+k,i*(m+1)+k+1,(i+1)*(m+1)+k,(i+1)*(m+1)+k+1; F+=[] if hole>.5 and min(W[k],W[(k+1)%m])<.42 else [(p,q,c),(q,d,c),(o+p,o+c,o+q),(o+q,o+c,o+d)]
    join(A,V,wl.fix(V,F),UV); return a,R,back
def burst(k):
    A=[[],[],[]]; r=np.random.default_rng(8+k); reach,curl,th,hole,fall,torn=[(1.55,.10,.42,0,0,.25),(2.45,.30,.27,0,.08,.42),(3.1,.42,.17,.30,.35,.55),(3.5,.50,.10,.62,.85,.62)][k]
    if k<2: v,f,uv=body(9,1.,20,24); q=np.array(v); q[:,1]=np.clip(q[:,1],-.9,1)*[.75,.45][k]; q[:,[0,2]]*=[1.02,.85][k]; join(A,q,wl.fix(q,f),uv)
    a,R,back=sheet(A,8,reach,curl,th,hole,fall,torn)
    w=[]
    for _ in range([5,14,20,22][k]): # drops torn from the longest fingers
        j=int(r.choice(len(a),p=R**6/(R**6).sum())); d=np.array([np.cos(a[j]),0,np.sin(a[j])]); g=r.uniform(1.03,1.4); w.append((d*R[j]*g+np.array([0,-curl*back[j]*(R[j]/reach)**2*reach*g,-fall*g])+r.normal(0,.08,3),d+np.array([0,-.8*curl,-.5*fall]),r.uniform(.05,.15)))
    v,f,uv=[],[],[]; wl.drops(v,f,uv,w,k); join(A,v,wl.fix(v,f),uv); wl.save("burst%d"%k,*A)
if __name__=="__main__":
    for k in range(4): ball(k); burst(k)
