"""The end of the Water Ball, second version (SmexyWaffles: "the end of the move feels weird"): six moments of ONE splash. The same sheet every time, so the same fingers grow,
tear and let go: flat on the body, open, wide, first holes, strands, drops. Writes tri/splash0-5. Unit and axes as in ball.py."""
import numpy as np
from scipy.ndimage import gaussian_filter
import ball as B
wl,ss,TAU=B.wl,B.ss,B.TAU; M,N=96,16
r0=np.random.default_rng(8); nz=lambda sm:(lambda x:x/np.abs(x).max())(gaussian_filter(r0.standard_normal(M),sm,mode="wrap"))
FING=np.clip(.45+.75*nz(1.6),0,1)**1.4; BIG=nz(6); FOLD=nz(2.2); BACK=1+.4*nz(5); INN=nz(3)
hole=gaussian_filter(r0.standard_normal((N+1,M)),(1.5,2.0),mode=("nearest","wrap")); hole=(hole-hole.min())/(hole.max()-hole.min()); a=TAU*np.arange(M)/M
#      reach curl thick inner fall fingers torn drops  size of the drops
STEP=[(1.45,.02,.44,.00,.00,.20,-1.,  6,.10),(2.25,.12,.32,.00,.03,.36,-1., 14,.11),(2.85,.22,.22,.10,.12,.50,.24,22,.12),(3.20,.30,.17,.26,.32,.60,.42,34,.13),(3.42,.36,.14,.42,.62,.66,.57,50,.14),(3.60,.40,.10,.60,1.02,.70,.70,64,.13)]
def splash(k):
    reach,curl,th,inn,fall,torn,thr,nd,ds=STEP[k]; A=[[],[],[]]
    if k<2: v,f,uv=B.body(9,1.,20,24); q=np.array(v); q[:,1]=np.clip(q[:,1],-.9,1)*[.72,.4][k]; q[:,[0,2]]*=[1.02,.8][k]; B.join(A,q,wl.fix(q,f),uv)
    R=reach*(.62+.14*BIG+torn*.62*FING); I=inn*reach*(1+.35*INN)
    keep=ss(thr,thr+.16,hole-.20*np.linspace(0,1,N+1)[:,None]*0) if thr>0 else np.ones((N+1,M)); V=[];UV=[];F=[]
    for side in (1,-1):
        for i in range(N+1):
            q=i/N; W=np.maximum(R-I,.1); rho=I+W*q; x=rho/reach; t=th*(.5+.5*np.sin(np.pi*min(1,q*1.15)))*np.sqrt(max(0,1-q**6))*(1 if inn==0 else min(1,q*5)**.5)*np.sqrt(keep[i])
            y=-curl*BACK*x**2*reach+.10*FOLD*x*reach+side*t*(1+.3*FOLD); z=rho*np.sin(a)-fall*x**1.5; e=.27*(1-q)**.8+.012; e=e*(.25+.75*keep[i]) # foam along every torn edge
            for c in range(M+1): j=c%M; V.append((rho[j]*np.cos(a[j]),y[j],z[j])); UV.append((c/M*3+.12*q,e[j] if side>0 else 1-e[j]))
    o=(N+1)*(M+1)
    for i in range(N):
        for c in range(M):
            if max(keep[i,c],keep[i,(c+1)%M],keep[i+1,c],keep[i+1,(c+1)%M])<=0: continue
            p,q,s,d=i*(M+1)+c,i*(M+1)+c+1,(i+1)*(M+1)+c,(i+1)*(M+1)+c+1; F+=[(p,q,s),(q,d,s),(o+p,o+s,o+q),(o+q,o+s,o+d)]
    if k<5: B.join(A,V,wl.fix(V,F) if k<3 else F,UV) # the last moment is only drops
    r=np.random.default_rng(77); w=[]; p=(.25+FING)**3; p/=p.sum()
    for _ in range(nd): # always the same drops first, so they travel on from one moment to the next
        j=int(r.choice(M,p=p)); g=r.uniform(.72,1.22); s=ds*r.uniform(.45,1.25); u=r.normal(0,.10,3); d=np.array([np.cos(a[j]),0,np.sin(a[j])]); w.append((d*R[j]*g+np.array([0,-curl*BACK[j]*g*reach*.8,-fall*g*1.15])+u*reach*.6,d+np.array([0,-.5*curl,-1.6*fall]),s))
    v,f,uv=[],[],[]; wl.drops(v,f,uv,w,k); B.join(A,v,wl.fix(v,f),uv); wl.save("splash%d"%k,*A)
if __name__=="__main__":
    for k in range(6): splash(k)
