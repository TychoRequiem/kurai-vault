# Pictures of Ink thunder for the game: two brush strokes x three states of wear (512x1024 each), ink storm coil (1024). python game_tex.py [tag]
# Colours are turned back for the game's grading like bolt_v2_hard.py: right at Brightness 1.5, LightEmission 0.
import numpy as np,cv2,os,glob,sys
from scipy.ndimage import map_coordinates
from make_tex import noise,ss
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,"game"); os.makedirs(OUT,exist_ok=True); TAG=sys.argv[1] if len(sys.argv)>1 else ""
G=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
INK,SHEEN,RIM,HOT,GLOW=[np.array(c,np.float32)/255 for c in ((7,7,18),(26,32,78),(22,92,255),(120,190,255),(18,74,255))]
def mix(a,b,t): return a+(b-a)*t[...,None]
def stroke(kind,stage,seed):
    """a brush stroke of light, upright: top = where the brush lands, bottom = dry tail. Bright inside, electric blue, only the torn edge and a few hairs in deep blue"""
    W,L=512,1024; u=((np.arange(L)+.5)/L)[:,None]*np.ones((1,W)); v=((np.arange(W)+.5)/W*2-1)[None,:]*np.ones((L,1))
    N=lambda fu,fv,o,s,g=.55:noise(W,L,fu,fv,o,s+seed,g).T
    wob=(N(3,1.01,3,1)[:, :1]-.5)
    if kind=="press": w=.64*(ss(-.03,.09,u)*.35+.65)*(1-.30*ss(.30,.62,u)+.24*ss(.66,.92,u)); c=.07*wob+.05*np.sin(u*4.2)
    else: w=.46*(.40+.60*ss(.0,.20,u))*(1-.70*ss(.30,1.,u)); c=.10*wob+.08*np.sin(u*3.1+1.)
    x=(v-c)/w; X=np.clip((x+1.6)/3.2,0,1)*(W-1); at=lambda a:cv2.remap(a.astype(np.float32),X.astype(np.float32),(u*(L-1)).astype(np.float32),cv2.INTER_LINEAR)
    hs,h1,h2,bl,rg=[at(a) for a in (N(1.01,64,2,3,.6),N(2,40,2,5,.5),N(6,24,3,7,.6),N(6,4,4,9),N(46,12,4,11))]
    load=.45*hs+.33*h1+.22*h2+.22*bl; load=(load-load.min())/(load.max()-load.min()); ax=np.abs(x); er=.04+.76*load+.27*(1-ss(.10,.85,ax))
    cov=ss(.10,.17,1-ax+(h1-.5)*.62+(rg-.5)*.20); head=ss(-.01,.012,u-.055*hs-.02*rg); tail=ss(.64 if kind=="press" else .36,1.,u); e0=(.22,.44,.62)[stage]; e=e0+(1.02-e0)*tail**1.3
    body=cov*head*ss(0,.05,er-e)*ss(1.,.96,u)
    heat=np.clip((1-ss(.0,.78,ax+(hs-.5)*.55))*(1.15,.46,.16)[stage]*(1-.55*tail)+(h2-.5)*.30,0,1)              # white in the middle, broken up by the hairs
    deep=np.clip(ss(.70,.90,ax+(h1-.5)*.35)+.85*ss(.70,.80,hs)*ss(.18,.5,ax),0,1)*(.90,.90,.85)[stage]            # the ink: torn edge and a few dry hairs
    DEEP,ELEC,SKY,WH=[np.array(k,np.float32)/255 for k in ((6,26,150),(14,92,255),(96,180,255),(244,250,255))]
    col=mix(np.broadcast_to(ELEC,(L,W,3)),SKY,ss(.12,.50,heat)); col=mix(col,WH,ss(.48,.86,heat)); col=mix(col,DEEP,deep*(1-ss(.35,.7,heat)))
    halo=np.clip(G(body,9)*.7+G(body,30)*.9,0,1)*(.66,.52,.32)[stage]*ss(1.,.70,np.abs(v))*ss(0,.03,u)*ss(1.,.95,u)
    return np.dstack([mix(np.broadcast_to(np.array((26,100,255),np.float32)/255,(L,W,3)),col,body),1-(1-body)*(1-halo)])
def glow():
    """soft light at the foot for the first tenth of a second"""
    S=256; y,x=np.mgrid[0:S,0:S]/S*2-1.; r=np.hypot(x,y); return np.dstack([mix(np.broadcast_to(GLOW,(S,S,3)),np.array((240,248,255),np.float32)/255,ss(.55,.08,r)),np.clip(1-r,0,1)**1.7])
def save(P):
    inv=np.load(os.path.join(H,"..","grade_inv.npy")); n=inv.shape[0]-1; back=lambda C:np.stack([map_coordinates(inv[...,c],[np.clip(C[...,k],0,1)*n for k in range(3)],order=1) for c in range(3)],-1)
    dst=[OUT]+[os.path.join(p,"ink") for p in glob.glob(os.path.expanduser(r"~\AppData\Local\Roblox\Versions\*\content\n2r"))]
    for k,s in P.items():
        im=(np.clip(np.dstack([back(s[...,:3])[...,::-1],s[...,3]]),0,1)*255).round().astype(np.uint8)
        for d in dst: os.makedirs(d,exist_ok=True); cv2.imwrite(os.path.join(d,k+TAG+".png"),im)
    T=[]
    for bg in ((150,196,232),(22,26,42)):
        b=np.array(bg,np.float32)/255; T.append(np.hstack([cv2.resize((s[...,:3]*s[...,3:]+b*(1-s[...,3:])).astype(np.float32),(256 if s.shape[1]==512 else 512,512),interpolation=cv2.INTER_AREA) for s in P.values()]))
    cv2.imwrite(os.path.join(OUT,"_tex.jpg"),(np.clip(np.vstack(T),0,1)[...,::-1]*255).astype(np.uint8),[1,92])
if __name__=="__main__":
    P={f"{k[0]}{s}":stroke(k,s,sd) for k,sd in (("press",101),("flick",207)) for s in range(3)}; P["glow"]=glow(); save(P)
