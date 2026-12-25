"""Sheets for the sword line, chakra paper and the cloth sail."""
from paint2 import *
def beam(sk,name="beam",seed=8,rows_=4):
    """one straight line, u along. rows: 0 taut thread of light, 1 the same, trembling, 2 the air cut open: night inside, white torn lips, 3 the wound closes in shreds"""
    W,H=1024,1024//rows_; u=(np.arange(W)+.5)[None]/W; v=((np.arange(H)+.5)/H*2-1)[:,None]; out=[]; tp=np.sin(PI*u)**.35; n=nz(H,W,30,seed,ky=2); m=nz(H,W,8,seed+1,ky=1); st=nz(H,W,6,seed+2,ky=30)
    for i in range(rows_):
        if i<2:
            c=.05*(m-.5)*i+.022*i*np.sin(u*PI*22)*np.sin(PI*u); d=np.abs(v-c); a=np.clip(1-d/.050,0,1)**.8*tp+.50*np.exp(-(d/.13)**2)*tp*(.7+.6*(n-.5))+.16*np.exp(-(d/.34)**2)*tp; g=.38+.62*np.clip(1-d/.075,0,1)
        else:
            k=i-2; half=(.50*np.sin(PI*np.clip(u*.96+.02,0,1)**.85)**.8)*(1-.62*k); up=half*(1+.18*(n-.5)*2+.10*(m-.5)); lo=half*(.86+.30*(st-.5)*2+.15*(m-.5)); d=np.where(v<0,up+v,lo-v); ins=ss(d,-.01,.02); lip=np.exp(-(d/.055)**2)*(half>.02); glow_=np.exp(-np.clip(-d,0,9)/.13)*.55*tp; shred=1 if k==0 else ss(st*.7+m*.3,.40,.56); a=np.maximum(ins*.94*shred,np.maximum(lip,glow_)*(1 if k==0 else .3+.7*shred)); streak=ss(st,.62,.70)*.30; g=np.clip(.05+streak*ins+.95*lip+.62*glow_/.55*(d<0)+.30*np.exp(-np.clip(d,0,9)/.10),0,1)
        out.append(rgba(np.clip(g,0,1),np.clip(a,0,1)*(1-ss(np.abs(v),.86,1.))*ss(u,.0,.01)*(1-ss(u,.99,1.))))
    save(sk,name,np.concatenate(out,0))
def scar(sk,name="scar",seed=15,N=512):
    """narrow cut across the paving, u along; lies on the ground"""
    H=N; y,x=np.mgrid[0:N,0:N]; u=(x+.5)/N; v=(y+.5)/N*2-1; j=nz(N,N,26,seed,ky=2); k=nz(N,N,7,seed+1,ky=1); c=.10*(k-.5); w=.075*np.sin(PI*u)**.5*(1+.9*(j-.5)); d=np.abs(v-c); a=ss(w-d,-.01,.03); chip=ss(nz(N,N,20,seed+2),.62,.70)*np.exp(-(d/.22)**2); dust_=.40*np.exp(-(d/.34)**2)*np.sin(PI*u)**.5*(.4+1.2*(nz(N,N,12,seed+3)-.3)); g=.08+.75*np.exp(-((d-w)/.028)**2)*(v>c)+.45*chip; save(sk,name,rgba(np.clip(g,0,1),fade(np.clip(a+chip*.8+dust_,0,1),8)))
def fold_paper(sk,name="fold",seed=18,N=512):
    """2x2 tones of folded chakra paper: fibres, soft shade out of the crease, light bitten edge; triangle (0,0)-(1,0)-(0,1) in each cell"""
    M=N//2; y,x=np.mgrid[0:M,0:M]; u=(x+.5)/M; v=1-(y+.5)/M; out=[]
    for i,t in enumerate((.92,.72,.54,.38)):
        f=nz(M,M,7,seed+i); f2=nz(M,M,40,seed+9+i,ky=6); e=np.minimum(np.minimum(u,v),(1-u-v)/1.414); g=t*(.86+.20*(f-.5)*2+.10*(f2-.5)*2)*(.80+.28*ss(u+.5*v,.0,1.))+.55*(1-ss(e+.012*(f2-.5),.018,.05))+.20*np.exp(-e/.06); ln=(1-ss(np.abs(u-v*.8-.04),.004,.012))*.12; out.append(rgba(np.clip(g+ln,0,1),np.clip(.90+.1*(e<.05),0,1)*np.ones((M,M))))
    save(sk,name,cellgrid(out,2))
def cloth(sk,name="sail",seed=25,N=1024):
    """dyed sail with a pale border and one painted breath curl; 2x2: whole, then burning away from the rim"""
    M=N//2; K=2; w=M*K; y,x=(np.mgrid[0:w,0:w]+.5)/w*2-1; r=np.hypot(x,y); n1=nz(w,w,5,seed); n2=nz(w,w,22,seed+1); we=.5+.5*np.sin(x*w*.5*.9)*np.sin(y*w*.5*.9); an=np.arctan2(y,x)
    fold_=0
    for cx,cy in((-1,-1),(1,-1),(-1,1),(1,1)): a=np.arctan2(y-cy,x-cx); q=np.hypot(x-cx,y-cy); fold_=fold_+np.sin(a*26+3*n1)*np.exp(-q/.75)*7
    belly=(1-np.clip(r,0,1.3)**2)*26; g=light(blur(fold_+belly+3*(n1-.5)+1.2*(n2-.5),1.5),1.0,soft=.20); sq=np.maximum(np.abs(x),np.abs(y)); bd=ss(sq,.80,.812)*(1-ss(sq,.90,.912)); bd2=ss(sq,.745,.752)*(1-ss(sq,.765,.772))
    arm=0      # own mark: three breaths, each longer than the one above
    for q,(cy,L) in enumerate(((-.27,.30),(-.01,.42),(.27,.56))): X=x/L; wd=.060*np.clip(1-((X+.25)/1.25)**2,0,1)**.7*(np.abs(X+.25)<1.25); arm=np.maximum(arm,ss(wd-np.abs(y-cy-.055*np.sin(X*2.6+.6*q)),-.004,.012)); mark=np.clip(arm*(ss(n2+.6*(n1-.5),.22,.40)),0,1); base=g*(.50+.06*we); base=base+(.40*g+.12)*np.clip(bd+bd2*.8,0,1)+(.46*g+.14)*mark; C=[]; dn=lambda a_:a_.reshape(M,K,M,K).mean((1,3)); fld=(1-sq)*.75+.42*(n1*.7+n2*.3)
    for i in range(4):
        k=(-1,.36,.58,.82)[i]; al=ss(fld,k,k+.012) if i else 1.*(sq<.985+.02*(n2-.5)); rim=np.exp(-np.clip(fld-k,0,9)/.028) if i else 0; char=np.exp(-np.clip(fld-k,0,9)/.09) if i else 0; gg=np.clip(base*(1-.55*char)+rim*1.0,0,1); C.append(rgba(dn(gg),fade(dn(al*(.93+.07*bd)),2)))
    save(sk,name,cellgrid(C,2))
