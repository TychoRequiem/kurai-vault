"""Realistic water for all water moves (SmexyWaffles, 25 December 2026: "make it a more realistic texture"): colour + cover, normal and roughness for a SurfaceAppearance.
real_*  same layout as Water Lash's water.png (u along the water, foam lines at v = 0 and .5); wave_* same layout as wave.png (streaks up the face, foam at the lip and the toe).
Muted sea colours that run into each other, foam as a web of bubbles that thins out, small ripples in the normal map; water is smooth and a little see-through, foam is rough and covers."""
import os, sys, numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); TAU=2*np.pi
def ss(a,b,x): x=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return x*x*(3-2*x)
class Make:
    def __init__(s,W,Q,seed): s.W,s.Q,s.r=W,Q,np.random.default_rng(seed); s.y,s.x=np.mgrid[0:Q,0:W].astype(float)
    def nz(s,sx,sy): a=gaussian_filter(s.r.standard_normal((s.Q,s.W)),(sy,sx),mode="wrap"); return a/a.std()
    def fbm(s,sx,sy,n=4): return sum(s.nz(sx/2**i,sy/2**i)*.55**i for i in range(n))/1.25
    def warp(s,a,dx,dy): return map_coordinates(a,[(s.y+dy)%s.Q,(s.x+dx)%s.W],order=1,mode="wrap")
    def bubbles(s,n): # distance to the nearest bubble's middle, tiling
        p=np.stack([s.r.uniform(0,s.W,n),s.r.uniform(0,s.Q,n)],1); P=np.concatenate([p+[i*s.W,j*s.Q] for i in(-1,0,1) for j in(-1,0,1)]); return cKDTree(P).query(np.stack([s.x.ravel(),s.y.ravel()],1),k=1)[0].reshape(s.Q,s.W)
    def lace(s,sz,wd): a=s.warp(s.nz(sz,sz),s.nz(sz*1.4,sz*1.4)*sz*.9,s.nz(sz*1.4,sz*1.4)*sz*.9); return ss(wd,wd*.25,np.abs(a)) # marbled threads
def finish(m,name,dens,shade,hgt):
    W,Q=m.W,m.Q; dens=dens+.10*m.fbm(24,24)
    # foam: closed where there is much of it, with round holes; then marbled lace; then only thin threads
    wide,fine=m.lace(14,.55),m.lace(6.5,.5); holes=np.maximum(ss(7.,4.,m.bubbles(2600)),ss(3.8,2.,m.bubbles(9000))*.85); solid=ss(.62,.95,dens)*(1-.75*holes*ss(1.15,.75,dens))
    foam=np.maximum.reduce([solid,wide*ss(.20,.62,dens)*.95,fine*ss(.38,.75,dens)*.8]); foam=np.clip(gaussian_filter(foam,.8,mode="wrap"),0,1)
    haze=.42*ss(-.05,.75,gaussian_filter(dens,5,mode="wrap")) # air just under the surface: paler, greener water round the foam
    c0,c1,c2,c3=[np.array(q)/255. for q in ((14,46,58),(28,88,106),(70,138,150),(138,186,190))]; t=np.clip(shade,0,1)[...,None]; col=np.where(t<.5,c0+(c1-c0)*ss(0,.5,t),c1+(c2-c1)*ss(.5,1.,t)); col=col+(c3-col)*haze[...,None]
    fc=np.array([232,240,241])/255.*(.88+.12*ss(-1.6,1.6,m.fbm(14,14)))[...,None]; col=col+(fc-col)*foam[...,None]; cover=np.clip(.80+.12*(1-t[...,0])+.3*haze+foam,0,1)
    h=hgt+foam*1.5+.35*foam*m.nz(1.3,1.3); gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2; N=np.stack([-gx,gy,np.full_like(h,.55)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
    rough=np.clip(.07+.05*m.nz(6,6)*.3+.68*foam+.10*haze,.04,1)
    im=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8); Image.fromarray(np.dstack([im(col),im(cover)])).save(f"{H}/{name}_color.png"); Image.fromarray(im(N*.5+.5)).save(f"{H}/{name}_normal.png"); Image.fromarray(im(rough)).convert("RGB").save(f"{H}/{name}_rough.png"); print(name,"foam",round(float(foam.mean()),2))
def swirl():
    m=Make(1024,1024,7); v=m.y/m.Q; top=np.cos(TAU*(v-.25)); tw=lambda a:m.warp(a,0,m.x/m.W*m.Q) # everything winds once round over a tile
    flow=tw(m.fbm(120,26)); thread=tw(m.fbm(70,9,3)); rip=m.warp(m.fbm(26,12,4),m.nz(40,40)*14,m.nz(40,40)*10); e0=np.abs((v+.5)%1-.5); e1=np.abs(v-.5); wob=.05*m.nz(60,1)[:1]
    dens=np.maximum(1.15*ss(.10,.0,e0+wob*.6+.02*thread),1.15*ss(.10,.0,e1-wob*.6+.02*flow)); dens=np.maximum(dens,.46*ss(1.0,2.6,thread+.6*flow))+.10*flow
    finish(m,"real",np.clip(dens,0,1.2),.46+.17*top+.13*flow+.07*thread,2.2*rip+1.6*thread)
def wave():
    m=Make(1024,1024,11); v=m.y/m.Q; bend=m.nz(50,120)*16; flow=m.warp(m.fbm(30,130),bend,0); thread=m.warp(m.fbm(9,80,3),bend,0); rip=m.warp(m.fbm(14,26,4),m.nz(40,40)*12,m.nz(40,40)*12)
    lip=.055+.05*np.clip(m.nz(18,1)[:1],-.7,2.4); under=.022+.012*np.clip(m.nz(14,1)[:1],-1.2,2); toe=np.abs(v-.5)
    dens=np.maximum.reduce([1.2*ss(lip*1.9,lip*.25,v+.02*thread),1.2*ss(under*2.2,under*.5,1-v),1.1*ss(.10,.0,toe+.02*thread+.02*m.nz(26,1)[:1]),.46*ss(1.0,2.6,thread+.5*flow)])+.09*flow
    hollow=ss(.72,.90,v)*ss(1.,.95,v); face=ss(.96,.7,v)*ss(.52,.7,v); finish(m,"wave",np.clip(dens,0,1.2),.44+.14*flow+.08*thread-.34*hollow+.12*face+.16*ss(.10,.24,v)*ss(.40,.24,v),2.0*rip+1.7*thread)
if __name__=="__main__": {"swirl":swirl,"wave":wave}[sys.argv[1]]()
