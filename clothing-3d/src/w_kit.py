"""Wardrobe kit: extends kit.py/wardrobe.py. Every mesh is still written as a .sculta script and built by Sculta.
Output tree: clothing-3d/wardrobe/{src,models,ready,textures}. Surface positions are in turns: 0 front, .25 outer/left, .5 back, .75 inner/right."""
import kit
from wardrobe import *
from scipy.interpolate import PchipInterpolator as _PC
W=ROOT+'/wardrobe'
for d in('src/glb','src/sculta','src/prev','models','ready','textures'):os.makedirs(f'{W}/{d}',exist_ok=True)
PIECES.clear();INFO={};CUR=['A']
def AT(x):CUR[0]=x
def G(g,lst):return [(q[0],q[1],g) for q in (lst if isinstance(lst,list) else [lst]) if q]
for k,c in dict(lin_T=(.7,.7,.66),deep_T=(.3,.3,.3),stripe_T=(.6,.6,.6),check_T=(.6,.6,.6),loz_T=(.6,.6,.6),fur_T=(.75,.72,.68),fur=(.7,.62,.5),straw_T=(.72,.6,.36),reed_T=(.72,.6,.36),
 lac_T=(.6,.2,.2),oil_T=(.4,.42,.4),leath_T=(.5,.35,.25),wood=(.4,.27,.16),wood_T=(.5,.35,.2),iron=(.3,.3,.33),linen=(.8,.74,.62),redc=(.55,.18,.14),indigo=(.22,.27,.38),bone=(.8,.74,.62),rope=(.62,.5,.32),quilt_T=(.6,.6,.6)).items():MATS[k]=c
def P(name,weld,slot,cols,mirror=False,px=1.,cage=.14,title=None):
    """cols = colourways {name: hex}; first one is the default"""
    def d(fn):
        piece(name,weld,mirror=mirror,px=px,cage=cage,tint='primary')(fn);INFO[name]=dict(atlas=CUR[0],slot=slot,cols=cols,title=title or name.replace('_',' '));return fn
    return d
A_=np.asarray
def wavecols(cols,per=4):
    c=np.concatenate([cols,[1.+cols[0]]]);n=len(cols);k=max(1,round(n/per))*2/n;return lambda t:np.cos(np.pi*k*np.interp((np.asarray(t,float)-cols[0])%1.,c-cols[0],np.arange(n+1)))
def rise(ax):return (.10+.08*np.clip((1-ax)/.36,0,1))*(1-smooth(.80,.50,ax))
class S:
    """garment surface around a body part. rows top->bottom: (z,front,back,outer,inner[,corner r])"""
    def __init__(s,part,rows,rr=.12,fold=None,jag=None,jp=2.,ext=None,flat=(3,2),cor=2,wave=None,free=False,slope=True):
        s.free=free;s.slope=slope and part is not LEG and part is not HEAD;s.part=part;s.rr=rr;s.P=perim(part[2],part[3],rr);s.fold=fold;s.jag=jag;s.jp=jp;s.ext=ext
        r=A_([(q+(rr,))[:6] if len(q)<6 else q for q in rows],float);r=r[np.argsort(r[:,0])];s.z0,s.z1=r[0,0],r[-1,0];s.rows=r;s.capped=r[-1,1]<-.4;s.f=_PC(r[:,0],r[:,1:],extrapolate=True)
        s.cols=lp_s(part,rr,flat,cor);s.wv=wavecols(s.cols,wave[2] if len(wave)>2 else 4) if wave else None;s.wave=wave   # wave=(amp,ztop)
    def X(s,x):return x/s.P          # front position at stud x
    def B(s,x):return .5-x/s.P
    def at(s,t,z,off=0.,hp=True,ret=False):
        t,z=np.broadcast_arrays(A_(t,float),A_(z,float));q=s.f(np.clip(z,s.z0,s.z1));f,b,o,i,r=[q[...,k] for k in range(5)];hx0,hy0=s.part[2],s.part[3]
        hx=np.maximum(hx0+(o+i)/2,.003);hy=np.maximum(hy0+(f+b)/2,.003);mo=np.minimum(np.minimum(f,b),np.minimum(o,i+.02));r=np.where(z<3.97,np.minimum(r,np.maximum(mo+.03,.03)/.293),r);x,y,nx,ny=rrect(t,hx,hy,np.maximum(r,.001),ref=(hx0,hy0,s.rr))
        d=A_(off,float)*np.ones(t.shape);v=(s.z1-z)/(s.z1-s.z0)
        if s.fold is not None:d=d+s.fold((t%1)*s.fold.P,z,1. if hp else 1.2)*(1. if hp else .92)*(1. if s.free else 1-.85*smooth(1.35,1.75,z) if s.part is LEG else 1-.6*smooth(2.6,2.2,z) if s.part is T else 1.)
        if s.wave:d=d+s.wave[0]*smooth(s.wave[1],s.z0,z)*s.wv(t)
        if s.ext is not None:d=d+s.ext(t,z,hp)
        d=d*(np.clip((s.z1-z)/.10,0,1) if s.capped else 1.)
        zz=z if s.jag is None else z+s.jag(t%1)*np.clip(v,0,1.2)**s.jp
        X_=s.part[0]+(o-i)/2+x+nx*d;Y_=s.part[1]+(b-f)/2+y+ny*d
        if s.slope:   # shoulders fall from the neck to the arm, neckline dips at the front
            wz=smooth(3.55,3.98,z);ax=np.abs(X_)
            if s.part is ARM:zz=zz+wz*.10*np.clip(2.-ax,0,1)
            else:zz=zz+wz*rise(ax)
        p=np.stack([X_,Y_,zz],-1);return (p,nx,ny) if ret else p
    def _t(s,hp,arc,st=.024):
        if arc is None:
            return np.arange(int(s.P*1.15/st))/int(s.P*1.15/st) if hp else s.cols
        a,b=arc
        if hp:return np.linspace(a,b,max(4,int((b-a)*s.P*1.15/st)))
        c=np.concatenate([s.cols+k for k in(-1,0,1,2)]);c=c[(c>a+.018)&(c<b-.018)];return np.concatenate([[a],c,[b]])
    def body(s,hp,lz,arc=None,t=.04,off=0.,st=.024,z=None):
        T_=s._t(hp,arc,st);z1,z0=z or(s.z1,s.z0)
        if hp:
            zr=s.rows[:,0];zz=np.unique(np.concatenate([np.linspace(z0,z1,max(4,int((z1-z0)/st))),[q for q in zr if z0<=q<=z1]]))
        else:
            zz=np.sort(A_(lz,float))
            if s.capped:zz=np.concatenate([zz[zz<s.z1-.10],[s.z1-.065,s.z1-.022,s.z1-.004,s.z1]])
        return sheet([s.at(T_,0*T_+q,off,hp) for q in zz],t,arc is None)
    def pan(s,hp,sz,off=.05,n=(40,40),ln=(2,3),t=.03,puff=.5,edge=.12,disp=None):
        a=np.linspace(0,1,(n if hp else ln)[0]+1);b=np.linspace(0,1,(n if hp else ln)[1]+1)
        if hp:e=lambda q:.5-.5*np.cos(np.pi*q);a=.4*a+.6*e(a);b=.4*b+.6*e(b)
        Aa,Bb=np.meshgrid(a,b);U,Z=sz(Aa,Bb);k=1.
        if hp:k=np.clip(np.minimum(np.minimum(Aa,1-Aa),np.minimum(Bb,1-Bb))/edge,0,1);k=np.sqrt(1-(1-k)**2)
        o=off*((1-puff)+puff*k)+(0 if disp is None else disp(Aa,Bb,hp));return sheet(s.at(U,Z,o,hp),t)
    def diag(s,hp,pts,w,off=.05,n=(10,60),ln=(1,4),t=.03,**k):
        """strip along [(x-turn,z)...] bottom->top, horizontal width w turns"""
        p=A_(pts,float);p=p[np.argsort(p[:,1])];f=lambda z:np.interp(z,p[:,1],p[:,0]);return s.pan(hp,lambda a,b:(f(p[0,1]+(p[-1,1]-p[0,1])*b)+(a-.5)*w,p[0,1]+(p[-1,1]-p[0,1])*b),off,n,ln,t,**k)
    def band(s,hp,z,w,off=.05,t=.04,arc=None,cord=False,rnd=.012):
        T_=s._t(hp,arc);zf=z if callable(z) else (lambda q:0*q+z);vs=np.linspace(-.5,.5,7) if hp else (-.5,.5)
        return sheet([s.at(T_,zf(T_)+v*w,off+(rnd*np.sqrt(max(0,1-(2*v)**2)) if hp else 0),hp) for v in vs],t,arc is None)
    def cord(s,hp,path,r=.03,off=.04,sub=10,segs=None):
        p=A_(path,float);q=np.linspace(0,1,(len(p)-1)*(sub if hp else 2)+1);x=np.linspace(0,1,len(p));t=np.interp(q,x,p[:,0]);z=np.interp(q,x,p[:,1])
        return tubep(s.at(t,z,off,hp),r,hp)
    def ring(s,hp,z,r=.04,off=.05):
        T_=np.arange(120)/120 if hp else s.cols;g=s.at(T_,0*T_+(z(T_) if callable(z) else z),off,hp);return tubep(np.vstack([g,g[:1]]),r,hp)
    def put(s,lst,t,z,off=.05,rot=0,tilt=0,hp=True):
        p,nx,ny=s.at(A_([t]),A_([z]),off,hp,True);a=np.degrees(np.arctan2(ny[0],nx[0]))+90
        return [(f"({e}) | rot({F(tilt)},{F(rot)},0) | rot(0,0,{F(a)}) | move{pt(p[0])}",m) for e,m in lst]
    def stitch(s,path,off=.05,L=.06,gap=.05,w=.016,m='thread'):
        p=A_(path,float);d=np.hypot(np.diff(p[:,0])*s.P,np.diff(p[:,1]));c=np.concatenate([[0],np.cumsum(d)]);n=max(1,int(c[-1]/(L+gap)));o=[]
        for i in range(n):
            q=(i+.5)*c[-1]/n;j=min(np.searchsorted(c,q)-1,len(d)-1);j=max(j,0);a=np.degrees(np.arctan2(p[j+1,1]-p[j,1],(p[j+1,0]-p[j,0])*s.P));o+=s.put([(f"box({L},{w},{w})",m)],np.interp(q,c,p[:,0]),np.interp(q,c,p[:,1]),off,-a)
        return o
def tubep(g,r,hp,m=12,l=6):
    l=min(l,4 if r<.032 else 5);return "tube(["+','.join(pt(p) for p in g)+f"],r={F(r)},segs={m if hp else l})"
def gen(fn,hp,nu,nv,lnu,lnv,t=.04,closed=False):
    """fn(q 0..1, v 0..1, hp)->(x,y,z) arrays"""
    U,V=(nu,nv) if hp else (lnu,lnv);q=np.arange(U)/U if closed else np.linspace(0,1,U+1);return sheet([np.stack(np.broadcast_arrays(*fn(q,0*q+v,hp)),-1) for v in np.linspace(0,1,V+1)],t,closed)
def disc(hp,prof,lnu=16,t=.035,disp=None,sq=(1,1),tilt=0.,cy=0.,lp=None,nu=200):
    """revolved hat shape; prof=[(r,z)] centre->rim"""
    p=A_(prof,float);c=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))])
    if hp:l=np.unique(np.concatenate([np.linspace(0,c[-1],max(8,int(c[-1]/.022))),c]));R=_PC(c,p[:,0])(l);Z=_PC(c,p[:,1])(l)
    else:R,Z=A_(lp or prof,float).T
    U=nu if hp else lnu;th=2*np.pi*np.arange(U)/U;G=[]
    for r,z in zip(R,Z):
        d=0*th if disp is None else disp(th,0*th+r,hp);x=r*sq[0]*np.sin(th);y=-r*sq[1]*np.cos(th);G.append(np.stack([x,y+cy,z+d+y*np.sin(np.radians(tilt))],-1))
    return sheet(G,t,True)
def collar(hp,h,r0=.70,flare=.12,half=150,t=.05,z0=3.98,wing=0.,lnu=12,sq=(1.05,1.),ruf=0.,seed=0,dip=0.):
    """standing collar open at the front. h(q) height, q=-1..1 from one front edge round the back to the other"""
    R=np.random.default_rng(seed);ph=R.uniform(0,6,3)
    def f(q,v,hp):
        q=2*q-1;th=np.pi/2+np.radians(half)*q;w=ruf*(np.sin(q*9+ph[0])*.6+np.sin(q*17+ph[1]+v*3)*.4)*v if hp else 0
        r=r0+flare*v**1.4+wing*smooth(.6,1,np.abs(q))*v+w;return r*sq[0]*np.cos(th),r*sq[1]*np.sin(th),z0-dip*np.abs(q)**4+h(q)*v
    return gen(f,hp,110,26,lnu,3,t)
def ribbon(hp,pts,side,w0,w1=None,t=.025,ruf=.02,seed=0,ln=5,rag=0.):
    """loose cloth strip along 3D points (smooth), width along `side`"""
    p=A_(pts,float);x=np.linspace(0,1,len(p));w1=w0 if w1 is None else w1;sd=A_(side,float);f=_PC(x,p)
    n=max(12,int(np.sum(np.linalg.norm(np.diff(p,axis=0),axis=1))/.03)) if hp else ln;v=np.linspace(0,1,n+1);c=f(v);tg=np.gradient(c,axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None];nr=np.cross(tg,sd);nr/=np.linalg.norm(nr,axis=1)[:,None]
    q=np.linspace(-1,1,17 if hp else 3);G=[]
    for i,vv in enumerate(v):
        w=(w0+(w1-w0)*vv)/2;d=ruf*(np.sin(q*4+seed+vv*4)+.5*np.sin(q*9+vv*7+seed*2)) if hp else ruf*np.sin(q*4+seed+vv*4)
        g=c[i]+sd*(q*w)[:,None]+nr[i]*d[:,None]
        if i==n and rag:g=g+tg[i]*(rag*np.sin(q*7+seed*3))[:,None]
        G.append(g)
    return sheet(G,t)
def knot(x,y,z,r,hp,sq=(1.1,.75,1.)):return f"sphere({r},segs={24 if hp else 7},rings={16 if hp else 5}) | scale{pt(sq)} | move({x},{y},{z})"
bx=lambda w,d,h,b,hp,seg=3:f"box({w},{d},{h}) | bevel(all,{b},segs={seg if hp else 1})"
def mv(lst,*v):return [(f"({e}) | move{pt(v)}",m) for e,m in lst]
def rt(lst,*v):return [(f"({e}) | rot({v[0]},{v[1]},{v[2]})",m) for e,m in lst]
def jagf(seed,n,amp,base=None):
    """ragged hem: random zigzag with n knots"""
    R=np.random.default_rng(seed);k=np.arange(n+1)/n;v=-R.uniform(0,amp,n+1);v[1::2]*=.3;v[-1]=v[0];return lambda t:np.interp(np.asarray(t)%1,k,v)+(0 if base is None else base(t))
CAP=lambda z,k=0.:[(z+.055,)+(-.499,)*4,(z+.051,)+(-.30+k,)*4,(z+.033,)+(-.12+k,)*4,(z-.01,)+(.0+k,)*4]
def dome(R,o,i,zs=(.42,.28,.12)):
    """hip rows above z=2 so skirts stay closed when the leg swings"""
    return [(2+h,np.sqrt(R*R-h*h)-.5,np.sqrt(R*R-h*h)-.5,o,i) for h in zs]
# ---------- build ----------
def write(name,hp):
    parts=PIECES[name]['fn'](hp);tag=name+('_hp' if hp else '_lp');L=[]
    for k,q in enumerate(sorted([q for q in parts if q],key=lambda q:q[1])):
        e,m=q[:2];g=q[2] if len(q)>2 else 0;e=f'({e}) | move(0,0,{50*g})' if g else e
        L.append(f"p{k}__{m} = {e} | mat(\"{m}\",color={pt(MATS[m])},metallic=0,roughness=.6) | smooth({50 if hp else 40})")
    p=f"{W}/src/sculta/{tag}.sculta";open(p,'w').write(f"# Kurai wardrobe: {name}, welds to {PIECES[name]['weld']}\n"+'\n'.join(L)+'\n');return p,tag
def build(name,hp):
    try:p,tag=write(name,hp)
    except Exception as e:
        import traceback;return f"{name} PYFAIL {traceback.format_exc()[-700:]}"
    g=f"{W}/src/glb/{tag}.glb"
    if os.path.exists(g):os.remove(g)
    r=subprocess.run([SC,'eval','--scene','--no-strict','--out',g,p],capture_output=True,text=True,errors='replace');o=r.stdout+r.stderr
    return f"{tag} ok" if os.path.exists(g) and r.returncode in(0,3) else f"{tag} FAIL {[l for l in o.splitlines() if 'tags' not in l][:4]}"
def main(names):
    json.dump({k:{a:b for a,b in v.items() if a!='fn'} for k,v in PIECES.items()},open(W+'/src/meta.json','w'));json.dump(INFO,open(W+'/src/info.json','w'),indent=0)
    names=names or list(PIECES)
    with ThreadPoolExecutor(4) as ex:r=list(ex.map(lambda a:build(*a),[(n,h) for n in names for h in(True,False)]))
    bad=[x for x in r if not x.endswith(' ok')];print(len(r)-len(bad),'built');print('\n'.join(x[:900] for x in bad));return not bad

PCH=_PC

def oval(hp,path,rx,rz,seg=(24,8),side=(1,0,0),taper=None):
    """solid with an oval section along a path (sheaths, hilts): path [(x,y,z)...], capped"""
    p=A_(path,float);x=np.linspace(0,1,len(p));f=PCH(x,p);n=40 if hp else max(3,len(p)-1);v=np.linspace(0,1,n+1);c=f(v);tg=np.gradient(c,axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None];sd=A_(side,float);up=np.cross(sd,tg);up/=np.linalg.norm(up,axis=1)[:,None]
    m=seg[0] if hp else seg[1];a=2*np.pi*np.arange(m)/m;G_=[]
    for i in range(n+1):
        k=1. if taper is None else taper(v[i]);G_.append(c[i]+np.outer(np.cos(a)*rx*k,sd)+np.outer(np.sin(a)*rz*k,up[i]))
    G_=[c[0]+(G_[0]-c[0])*.02]+G_+[c[-1]+(G_[-1]-c[-1])*.02];return sheet(G_,.004,True)
def bow(hp,p,r,m,g=1,loops=True,w=None,ang=0,out=.6):
    """tied knot: wrapped centre plus two soft loops, facing -y"""
    x,y,z=p;w=w or r*1.1;o=[(f"sphere({r*.62:.4f},segs={26 if hp else 8},rings={18 if hp else 6}) | scale(1.05,.80,1.25) | move({x},{y-r*.25},{z})",m)]
    if hp:o+=[(f"torus({r*.60:.4f},{r*.10:.4f},segs=30,rings=8) | rot(0,90,0) | scale(1,.82,1.25) | move({x+q*r},{y-r*.25},{z})",m) for q in(-.22,.05,.3)]
    if loops:
        for s_ in(1,-1):
            L=r*2.3;c,q=np.cos(np.radians(ang)),np.sin(np.radians(ang));pp=[(s_*.2*L,0,.0),(s_*.62*L,-r*.35*out,.12*L),(s_*1.0*L,-r*.25,-.02*L),(s_*.95*L,r*.05,-.16*L),(s_*.6*L,r*.12,-.10*L),(s_*.2*L,r*.05,-.02*L)]
            o.append((ribbon(hp,[(x+a*c-d*q,y+b,z+a*q+d*c) for a,b,d in pp],(0,.35,1) ,w,w,.03,.006,ln=6),m))
    return G(g,o)
PCH=_PC
