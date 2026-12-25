"""Wellspring in the style of Water Lash. Studs, z up, 0 = the ground. pool0-2: the swirling pool that warns (radius 1, scaled in the game). spring0-5: six moments of one column that
shoots out of it: bulge, column, full height, the top opens, it breaks up, drops. It hits 4.5 studs around, so the ring at its foot goes no further than that."""
import numpy as np
from scipy.ndimage import gaussian_filter
import ball as B
wl,ss,TAU=B.wl,B.ss,B.TAU
def pool(k,m=72,n=14):
    r=np.random.default_rng(5); ph=k*TAU/3; ed=gaussian_filter(r.standard_normal(m),2.4,mode="wrap"); ed/=np.abs(ed).max(); V=[];UV=[];F=[]
    for i in range(n+1):
        x=i/n
        for c in range(m+1):
            j=c%m; a=TAU*j/m; arm=np.cos(3*(a+2.1*x)+ph); q=x*(.9+.10*ed[j]*x+.03*np.sin(5*a+ph)*x); z=.16*(1-x**3)+.10*arm*np.sin(np.pi*min(1,x*1.02))**.7+.10*np.exp(-((x-.9)/.07)**2)*(1+.5*ed[j]) if i<n else -.03
            V.append((q*np.cos(a),q*np.sin(a),z)); UV.append((3*c/m+.9*x, .30*(1-x)**.8+.010 if i<n else -.02))
    for i in range(n):
        for c in range(m): p,q,s,d=i*(m+1)+c,i*(m+1)+c+1,(i+1)*(m+1)+c,(i+1)*(m+1)+c+1; F+=[(p,s,q),(q,s,d)]
    wl.save("pool%d"%k,V,F,UV)
M,N=72,9; r0=np.random.default_rng(31); nz=lambda sm:(lambda x:x/np.abs(x).max())(gaussian_filter(r0.standard_normal(M),sm,mode="wrap")); FING=np.clip(.45+.75*nz(1.4),0,1)**1.3; FOLD=nz(2); BIG=nz(5)
hole=gaussian_filter(r0.standard_normal((N+1,M)),(1.2,1.8),mode=("nearest","wrap")); hole=(hole-hole.min())/(hole.max()-hole.min()); ang=TAU*np.arange(M)/M
def ring(A,reach,lift,th,inn,thr): # the water thrown up around its foot: a low torn bowl
    R=reach*(.70+.10*BIG+.24*FING); I=np.full(M,inn); keep=ss(thr,thr+.16,hole) if thr>0 else np.ones((N+1,M)); V=[];UV=[];F=[]
    for side in (1,-1):
        for i in range(N+1):
            q=i/N; rho=I+(R-I)*q; t=th*(1-.45*q)*np.sqrt(max(0,1-q**6))*np.sqrt(keep[i]); z=lift*(.35+.65*FING)*q**1.9+.10*FOLD*q+side*t+.05; e=(.27*(1-q)**.8+.012)*(.25+.75*keep[i])
            for c in range(M+1): j=c%M; V.append((rho[j]*np.cos(ang[j]),rho[j]*np.sin(ang[j]),z[j])); UV.append((c/M*4+.1*q,e[j] if side>0 else 1-e[j]))
    o=(N+1)*(M+1)
    for i in range(N):
        for c in range(M):
            if max(keep[i,c],keep[i,(c+1)%M],keep[i+1,c],keep[i+1,(c+1)%M])<=0: continue
            p,q,s,d=i*(M+1)+c,i*(M+1)+c+1,(i+1)*(M+1)+c,(i+1)*(M+1)+c+1; F+=[(p,s,q),(q,s,d),(o+p,o+q,o+s),(o+q,o+d,o+s)]
    B.join(A,V,F,UV)
def column(A,h,rb,rt,neck,ph,n=44,m=24):
    r=np.random.default_rng(12); lump=gaussian_filter(r.standard_normal((n,m)),(2.6,1.8),mode="wrap"); lump/=np.abs(lump).max(); s=np.linspace(0,1,n); br=.5+.5*np.sin(s*TAU*2.7+1.1); R=(rb+(rt-rb)*s+rb*.75*np.exp(-s*h/.8)+.35*rt*np.exp(-((s-.86)/.10)**2))*np.sqrt(np.clip((1-s)*7,0,1))*(1-neck*br*(.35+.65*s)); V=[];UV=[];F=[]
    for i in range(n):
        sx,sy=.32*np.sin(s[i]*5+ph)*s[i],.32*np.cos(s[i]*4.2+ph)*s[i]
        for c in range(m+1): a=TAU*c/m; tw=s[i]*h*.42; q=R[i]*(1+.19*np.cos(3*(a-tw)+ph)+.15*lump[i,c%m]); V.append((sx+q*np.cos(a),sy+q*np.sin(a),-.4+s[i]*(h+.4))); UV.append((s[i]*h/5.0-ph*.2,2*c/m-2*tw/TAU))
    for i in range(n-1):
        for c in range(m): p,q=i*(m+1)+c,i*(m+1)+c+1; F+=[(p,q,p+m+1),(q,q+m+1,p+m+1)]
    B.join(A,V,F,UV); return R
#      height foot top  ring reach lift thick inner holes  necks  drops size
STEP=[(2.4,1.75,1.0,2.6,.8,.34,.8,0,0,8,.13),(5.6,1.70,.95,3.4,1.5,.28,.9,0,.05,18,.14),(7.9,1.55,.80,4.0,1.9,.22,1.2,.18,.15,30,.15),(7.3,1.25,.55,4.3,1.6,.16,1.8,.42,.45,46,.15),(4.2,.95,.35,4.5,.9,.10,2.6,.60,.70,64,.15),(0,0,0,0,0,0,0,0,0,84,.14)]
#      the spurts out of its top: how many, from u0 to u1 of their way, thick, how far they lean out, how far they have fallen
SPURT=[(3,.0,.55,.50,.35,0),(5,.0,.85,.52,.55,0),(6,.0,1.,.46,.95,0),(7,.42,1.,.42,1.7,.9),(9,.66,1.,.30,2.7,3.6),(0,0,0,0,0,0)]
def spring(k):
    h,rb,rt,rr,lift,th,inn,thr,neck,nd,ds=STEP[k]; A=[[],[],[]]; r=np.random.default_rng(44)
    if h:
        column(A,h,rb,rt,neck,.5*k); ring(A,rr,lift,th,inn,thr)
        for j in range([2,4,6,6,3][k]): # strands wound round it, as round the River Jet
            u=np.linspace(0,1,24); z0=r.uniform(.0,.35)*h; z=z0+(h*r.uniform(.72,.98)-z0)*u; a=TAU*j/6+u*TAU*r.uniform(.4,.7)*(.4+h/10); rad=(rb+(rt-rb)*z/h)*(1-.3*neck)*1.05+.12+.45*(2*u-1)**4+.10*np.sin(u*7+j); t=z/h
            C=np.stack([.32*np.sin(t*5+.5*k)*t+rad*np.cos(a),.32*np.cos(t*4.2+.5*k)*t+rad*np.sin(a),z],1); b=r.uniform(.17,.28)*(1-.3*neck)*np.sin(np.pi*np.clip(.03+.94*u,0,1))**.7; v,f,uv=wl.tube(C,b*1.3,b*.8,.35*np.sin(np.pi*u),j,m=8,flute=.08,ushift=j*.19+k*.2,ulen=1.2,up=np.array([.03,1.,.02]),tw=3); B.join(A,v,wl.fix(np.array(v)-C.mean(0),f),uv)
    n,u0,u1,tk,lean,dn=SPURT[k]; r=np.random.default_rng(71)
    for j in range(n): # uneven spurts straight up, never two alike; later they tear off, lean out and come down as lumps
        a0=r.uniform(0,TAU) if j else .4; long=[3.4,2.0,2.7,1.5,2.4,1.2,3.0,1.8,2.2][j]; off=r.uniform(.05,.75) if j else .05; l=lean*r.uniform(.45,1.1); u=np.linspace(u0,u1,14); w=(u-u0)/(u1-u0); base=[1.4,4.6,6.9,6.9,6.0][k]
        z=base+long*[.55,1.,1.15,1.15,1.05][k]*u-dn*(.5+.5*off); rad=off*.6+l*u**1.5+.10*np.sin(u*6+j); a=a0+.5*u; P=np.stack([rad*np.cos(a),rad*np.sin(a),z],1); b=tk*r.uniform(.8,1.2)*((1-.86*w**1.4)*(1+.22*np.sin(w*8+j)) if u0==0 else np.sin(np.pi*np.clip(.06+.9*w,0,1))**.7*(1+.2*np.sin(w*5+j)))
        v,f,uv=wl.tube(P,b*1.15,b*.95,.35*ss(.2,.7,w),j,m=9,flute=.13,ushift=j*.21+k*.1,ulen=.5*(u1-u0)*long/2,up=np.array([.03,1.,.02]),tw=3); B.join(A,v,wl.fix(np.array(v)-P.mean(0),f),uv)
    r=np.random.default_rng(90); w=[]
    for _ in range(nd): # the same drops first, so they travel on
        a=r.uniform(0,TAU); hi=r.uniform(0,1); g=r.uniform(.5,1.1); s=ds*r.uniform(.5,1.3); H=[2.6,7.0,10,10.2,8.2,5.6][k]; q=(1.2+[.7,1.4,2.2,2.9,3.2,3.3][k]*g*(.4+.6*hi)); w.append((np.array([q*np.cos(a),q*np.sin(a),max(.25,.4+hi*H*r.uniform(.75,1.04)-[0,0,.2,.6,1.2,1.6][k]*g)]),np.array([.25*np.cos(a),.25*np.sin(a),1. if k<2 else .2 if k==2 else -1.]),s))
    v,f,uv=[],[],[]; wl.drops(v,f,uv,w,k); B.join(A,v,wl.fix(v,f),uv); wl.save("spring%d"%k,*A)
if __name__=="__main__":
    for k in range(3): pool(k)
    for k in range(6): spring(k)
