"""Kurai clothing kit: writes .sculta scripts (all geometry is built by Sculta) for high + low detail versions.
Units = studs, Z up, character faces -Y, character's left = +X. R6: legs z0-2, torso z2-4, head centre z4.5."""
import numpy as np, subprocess, os, sys, json
from concurrent.futures import ThreadPoolExecutor
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SC=r"C:\Users\matvo\tools\sculta\bin\sculta.exe"
TORSO=(0,0,1.0,.5); ARM=(1.5,0,.5,.5); LEG=(.5,0,.5,.5)          # cx,cy,half x,half y (left side)
MATS={ # preview colour, metallic, rough ; suffix _T = village-tinted
 'cloth_T':(.24,.36,.22),'canvas_T':(.26,.38,.23),'dark_T':(.15,.17,.2),'cloth':(.16,.17,.19),'wrap':(.72,.66,.54),'leather':(.30,.19,.12),
 'dleather':(.13,.11,.10),'metal':(.55,.57,.6),'brass':(.62,.45,.22),'thread':(.75,.68,.5),'cord':(.62,.30,.13),'cord_T':(.62,.30,.13),'paper':(.8,.73,.58),'sole':(.09,.085,.08),
 'skin':(.80,.58,.44),'hair':(.10,.08,.08),'eyew':(.95,.95,.95),'eyed':(.05,.05,.06),'grey':(.5,.5,.5)}
F=lambda v:('%.4f'%v).rstrip('0').rstrip('.') if abs(v)>5e-5 else '0'
def pt(p):return '('+','.join(F(c) for c in p)+')'
def fr(x):return x-np.floor(x)

# ---------- rounded-rectangle surface ----------
def rrect(s,hx,hy,r,ref=None):
    """s in turns, 0 = front centre (-Y), increasing towards +X. returns x,y,nx,ny"""
    s=np.asarray(s,float); hx=np.broadcast_to(np.asarray(hx,float),s.shape); hy=np.broadcast_to(np.asarray(hy,float),s.shape); r=np.broadcast_to(np.minimum(np.asarray(r,float),np.minimum(hx,hy)*.98),s.shape)
    RX,RY,RR=ref or (float(np.mean(hx)),float(np.mean(hy)),float(np.mean(r)))
    a=RX-RR;c=RR*np.pi/2;b=2*(RY-RR); L=[a,c,b,c,2*a,c,b,c,a]; cum=np.concatenate([[0],np.cumsum(L)]); P=cum[-1]
    u=fr(s)*P; k=np.clip(np.searchsorted(cum,u,side='right')-1,0,8); f=(u-cum[k])/np.maximum(np.array(L)[k],1e-9)
    A=hx-r;B=hy-r; x=np.zeros_like(u);y=np.zeros_like(u);nx=np.zeros_like(u);ny=np.zeros_like(u)
    def st(m,X,Y,NX,NY): x[m]=X[m];y[m]=Y[m];nx[m]=NX[m];ny[m]=NY[m]
    o=np.zeros_like(u);i=o+1
    st(k==0,A*f,-hy,o,-i)
    for kk,cx,cy,a0 in((1,A,-B,-90),(3,A,B,0),(5,-A,B,90),(7,-A,-B,180)):
        t=np.radians(a0+90*f); st(k==kk,cx+r*np.cos(t),cy+r*np.sin(t),np.cos(t),np.sin(t))
    st(k==2,hx,-B+2*B*f,i,o); st(k==4,A-2*A*f,hy,o,i); st(k==6,-hx,B-2*B*f,-i,o); st(k==8,-A+A*f,-hy,o,-i)
    return x,y,nx,ny
def perim(hx,hy,r):return 4*(hx-r)+4*(hy-r)+2*np.pi*r
def s_of(u,part,r=.1):
    """arc distance (studs) from front centre -> turns"""
    return np.asarray(u,float)/perim(part[2],part[3],r)
def lp_s(part,r=.1,flat=(2,1),cor=2):
    """low-poly column positions: corners get `cor` segments"""
    RX,RY=part[2],part[3];a=RX-r;c=r*np.pi/2;b=2*(RY-r);P=perim(RX,RY,r);out=[];pos=0
    for L,n in((a,flat[0]),(c,cor),(b,flat[1]),(c,cor),(2*a,flat[0]*2),(c,cor),(b,flat[1]),(c,cor),(a,flat[0])):
        out+=[pos+L*i/n for i in range(n)];pos+=L
    return np.array(out)/P

# ---------- cloth folds ----------
class Folds:
    def __init__(s,seed=0,P=4.):s.c=[];s.rng=np.random.default_rng(seed);s.P=P
    def add(s,u,z,ang,L,w,amp,bend=0.):s.c.append((u,z,ang,L,w,amp,bend));return s
    def scatter(s,n,z,ang,L=(.4,.9),w=(.05,.1),amp=(.02,.05),bend=.4,u=None,both=True):
        R=s.rng
        for i in range(n):
            uu=(i+R.uniform(0,.8))/n*s.P if u is None else R.uniform(*u); a=R.uniform(*ang)*(R.choice([-1,1]) if both else 1)
            s.add(uu,R.uniform(*z),a,R.uniform(*L),R.uniform(*w),R.uniform(*amp),R.uniform(-bend,bend))
        return s
    def __call__(s,u,z,blur=1.):
        d=np.zeros(np.broadcast(u,z).shape)
        for (cu,cz,ang,L,w,amp,bend) in s.c:
            du=(u-cu+s.P/2)%s.P-s.P/2; dz=z-cz; a=np.radians(ang); al=du*np.cos(a)+dz*np.sin(a); pe=-du*np.sin(a)+dz*np.cos(a)-bend*al*al
            w1=w*.85*blur;amp=amp*1.45; q=np.where(pe>0,pe/w1,pe/(w1*1.9)); tp=np.clip(1-(al/(L*.5))**2,0,1)**1.5
            d+=amp*tp*(np.exp(-np.abs(q)**1.5)-.35*np.exp(-((pe-1.9*w1)/(w1*1.1))**2))
        return d
def smooth(e0,e1,x):t=np.clip((x-e0)/(e1-e0),0,1);return t*t*(3-2*t)

# ---------- mesh emitters ----------
def _g(G):return '['+',\n'.join('['+','.join(pt(p) for p in row)+']' for row in G)+']'
def sheet(G,t,closed=False):return f"sheet({_g(G)},t={F(t)},closed={'true' if closed else 'false'})"
def surf(part,s,z,off,r=.1,disp=None,hxy=None):
    """points on the body box pushed out by off (+disp)."""
    s=np.asarray(s,float);z=np.asarray(z,float);s,z=np.broadcast_arrays(s,z);off=np.broadcast_to(off,s.shape)
    hx,hy=(part[2],part[3]) if hxy is None else hxy
    x,y,nx,ny=rrect(s,hx+off,hy+off,r+np.maximum(off,0)*.8,ref=(part[2],part[3],r))
    d=0 if disp is None else disp
    return np.stack([part[0]+x+nx*d,part[1]+y+ny*d,z],-1)
def shell(part,prof,hp,fold=None,r=.1,N=None,M=None,flat=(2,1),cor=2,lz=None,extra=None,shape=None,step=.02):
    """closed tube/solid around a limb. prof=[(z,offset)...] top->bottom or bottom->top. Built with loft (capped)."""
    P=perim(part[2],part[3],r); zz=np.array([p[0] for p in prof],float);oo=np.array([p[1] for p in prof],float)
    if hp:
        N=N or int(P/step); s=np.arange(N)/N
        seg=np.concatenate([[0],np.cumsum(np.hypot(np.diff(zz),np.diff(oo)))]);M=M or max(3,int(seg[-1]/step));t=np.linspace(0,seg[-1],M)
        t=np.unique(np.concatenate([t,seg]));Z=np.interp(t,seg,zz);O=np.interp(t,seg,oo)
        if len(oo)>2:
            k=np.exp(-np.linspace(-2,2,9)**2);k/=k.sum();O2=np.convolve(np.pad(O,4,'edge'),k,'valid');O=np.where((t>.06)&(t<seg[-1]-.06),O2,O)
    else:
        s=lp_s(part,r,flat,cor); Z=zz;O=oo
        if lz is not None:
            o=np.argsort(zz);Z=np.array(lz,float);O=np.interp(Z,zz[o],oo[o])
    rows=[]
    for z,o in zip(Z,O):
        d=0
        if fold is not None: d=fold(s*P,np.full_like(s,z),1.0 if hp else 1.6)
        if extra is not None: d=d+extra(s*P,np.full_like(s,z),hp)
        hxy=None if shape is None else shape(z,o)
        rows.append(surf(part,s,z,o,r,d,hxy))
    if rows[0][0][2]>rows[-1][0][2]:rows=rows[::-1]
    # keep z strictly increasing for loft
    out=[];last=-9
    for R in rows:
        zc=max(R[0][2],last+.0008);last=zc;out.append(f"({F(zc)},["+','.join(f"({F(p[0])},{F(p[1])})" for p in R)+"])")
    return "loft(["+',\n'.join(out)+"],t=0)"
def patch(part,sz,off,hp,n=(40,30),ln=(4,3),t=.02,r=.1,puff=.35,edge=.12,disp=None,base=.0):
    """pillowed panel lying on the body surface. sz(a,b)->(u arc studs, z). a,b in 0..1"""
    na,nb=n if hp else ln
    a=np.linspace(0,1,na+1);b=np.linspace(0,1,nb+1)
    if hp:
        e=lambda q:.5-.5*np.cos(np.pi*q); a=.35*a+.65*e(a); b=.35*b+.65*e(b)
    if not hp and r<.2:      # low poly: put columns on the body's rounded corners so panels follow them
        q=np.linspace(0,1,400);uq=np.broadcast_to(sz(q,np.full(400,.5))[0],q.shape);P=perim(part[2],part[3],r);A_=part[2]-r;B_=2*(part[3]-r);C_=r*np.pi/2;cs=[]
        for c0 in(A_,A_+C_+B_,3*A_+2*C_+B_,3*A_+3*C_+2*B_):cs+=[c0,c0+C_/2,c0+C_]
        cs=[c+k*P for c in cs for k in(-1,0,1)];lo,hi=uq.min(),uq.max();o_=np.argsort(uq)
        ca=[float(np.interp(c,uq[o_],q[o_])) for c in cs if lo+.03<c<hi-.03]
        if ca and hi-lo>.25:a=np.array(sorted(set([0.,1.]+ca+[x for x in a if min(abs(x-c) for c in ca)>.09])))
    A,B=np.meshgrid(a,b); U,Z=sz(A,B)
    ed=np.minimum(np.minimum(A,1-A)*na/max(na,1),np.minimum(B,1-B))
    k=np.clip(ed/edge,0,1); k=np.sqrt(np.clip(1-(1-k)**2,0,1)) if hp else 1.
    o=base+(off-base)*((1-puff)+puff*k) if hp else np.full_like(A,off)
    d=None if disp is None else disp(U,Z,A,B,hp)
    G=surf(part,s_of(U,part,r),Z,o,r,d); return sheet(G,t)
def rectp(u0,u1,z0,z1):return lambda A,B:(u0+(u1-u0)*A,z0+(z1-z0)*B)
def quadp(p00,p10,p11,p01):
    return lambda A,B:tuple((1-A)*(1-B)*p00[i]+A*(1-B)*p10[i]+A*B*p11[i]+(1-A)*B*p01[i] for i in(0,1))
def band(part,zf,w,off,hp,t=.035,r=.1,n=None,flat=(2,1),cor=2,disp=None):
    """closed strap around a body part; zf(s)=centre height"""
    P=perim(part[2],part[3],r); s=np.arange(n or int(P/.035))/(n or int(P/.035)) if hp else lp_s(part,r,flat,cor)
    vs=np.linspace(-.5,.5,7) if hp else np.array([-.5,.5]); G=[]
    for v in vs:
        z=zf(s)+v*w; o=off+(.012*np.sqrt(max(0,1-(2*v)**2)) if hp else 0); d=None if disp is None else disp(s*P,z,hp)
        G.append(surf(part,s,z,o,r,d))
    return sheet(G,t,True)
def strap(pts,nrm,w,t,hp,sub=6):
    """free strap along 3D points with surface normals"""
    pts=np.array(pts,float);nrm=np.array(nrm,float)
    if hp:
        x=np.linspace(0,1,len(pts));q=np.linspace(0,1,(len(pts)-1)*sub+1);pts=np.stack([np.interp(q,x,pts[:,i]) for i in range(3)],-1);nrm=np.stack([np.interp(q,x,nrm[:,i]) for i in range(3)],-1)
    T=np.gradient(pts,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];nrm/=np.linalg.norm(nrm,axis=1)[:,None];S=np.cross(T,nrm)
    vs=np.linspace(-.5,.5,5) if hp else (-.5,.5)
    return sheet([pts+S*v*w+nrm*(.01*(1-(2*v)**2) if hp else 0) for v in vs],t)
def place(expr,part,u,z,off,rot=0,r=.1,tilt=0):
    """put a local part (x right, z up, -y outward) on the body surface"""
    s=s_of(np.array([u]),part,r);x,y,nx,ny=[float(v[0]) for v in rrect(s,part[2]+off,part[3]+off,r+off*.8,ref=(part[2],part[3],r))]
    ang=np.degrees(np.arctan2(ny,nx))+90
    return f"({expr}) | rot({F(tilt)},{F(rot)},0) | rot(0,0,{F(ang)}) | move({F(part[0]+x)},{F(part[1]+y)},{F(z)})"
def stitches(path,part,off,r=.1,L=.075,gap=.055,w=.022):
    """row of raised thread stitches along [(u,z)...] on the surface -> list of placed capsules"""
    p=np.array(path,float);d=np.hypot(*np.diff(p,axis=0).T);c=np.concatenate([[0],np.cumsum(d)]);n=max(1,int(c[-1]/(L+gap)));out=[]
    for i in range(n):
        m=(i+.5)*c[-1]/n;u=np.interp(m,c,p[:,0]);z=np.interp(m,c,p[:,1]);j=min(np.searchsorted(c,m)-1,len(d)-1);a=np.degrees(np.arctan2(p[j+1,1]-p[j,1],p[j+1,0]-p[j,0]))
        o=off(u,z) if callable(off) else off
        out.append(place(f"box({L},{w},{w}) | bevel(all,{w*.35:.4f},segs=1)",part,u,z,o,-a,r))
    return out
def pouch(w,h,d,hp,flap=.5,button=True,mat='leather'):
    """box pouch, origin at the back face centre, sticks out to -y. returns [(expr,mat)]"""
    if not hp:
        return [(f"box({w},{d},{h},at=(0,{-d/2:.4f},0)) | bevel(all,{min(w,h,d)*.2:.4f},segs=1)",mat),(f"box({w*1.06:.4f},{d*1.1:.4f},{h*flap:.4f},at=(0,{-d*.55:.4f},{h*.5-h*flap/2+.015:.4f})) | bevel(all,{min(w,h,d)*.13:.4f},segs=1)",mat)]
    o=[(f"box({w},{d},{h},at=(0,{-d/2:.4f},0)) | bevel(all,{min(w,h,d)*.24:.4f},segs=4)",mat),
       (f"box({w*1.06:.4f},{d*1.1:.4f},{h*flap:.4f},at=(0,{-d*.55:.4f},{h*.5-h*flap/2+.015:.4f})) | bevel(all,{min(w,h,d)*.16:.4f},segs=4)",mat)]
    y=-d*1.1-.004; zb=h*.5-h*flap+.05; zt=h*.5-.03; xs=w*.53-.045
    seg=[((-xs,zt),(-xs,zb)),((-xs,zb),(xs,zb)),((xs,zb),(xs,zt))]
    for (x0,z0),(x1,z1) in seg:
        L=np.hypot(x1-x0,z1-z0);n=max(1,int(L/.075))
        for i in range(n):
            f=(i+.5)/n;v=abs(x1-x0)<1e-6;sx,sz=(.018,.045) if v else (.045,.018)
            o.append((f"box({sx},.018,{sz},at=({x0+(x1-x0)*f:.4f},{y:.4f},{z0+(z1-z0)*f:.4f}))",mat if mat.endswith('_T') else 'thread'))
    if button:o.append((f"cyl(.04,.035,segs=20,axis=y,at=(0,{y-.01:.4f},{zb+.055:.4f})) | bevel(all,.01,segs=2)",'brass'))
    return o
def buckle(w,h,hp,th=.03,bar=.028):
    """rectangular frame buckle lying in xz"""
    if not hp:return [(f"box({w},{th},{h}) | bevel(all,{th*.3:.4f},segs=1)",'metal')]
    b=bar;f=f"extrude2d([({-w/2},{-h/2}),({w/2},{-h/2}),({w/2},{h/2}),({-w/2},{h/2})],{-th/2},{th/2},holes=[[({-w/2+b},{-h/2+b}),({w/2-b},{-h/2+b}),({w/2-b},{h/2-b}),({-w/2+b},{h/2-b})]]) | bevel(sharp,{th*.28:.4f},segs=2) | rot(90,0,0)"
    return [(f,'metal'),(f"box({w*.95:.4f},{th*.7:.4f},{b*.8:.4f})",'metal')]
def putall(lst,part,u,z,off,rot=0,r=.1,tilt=0):return [(place(e,part,u,z,off,rot,r,tilt),m) for e,m in lst]

# ---------- piece registry ----------
PIECES={}
def piece(name,weld,keep='',tint=None,mirror=False,px=1.,cage=.09):
    """decorator: fn(hp)->[(sculta expr, material)]. keep: which loft caps stay ('top','bottom')"""
    def deco(fn):PIECES[name]=dict(fn=fn,weld=weld,keep=keep,tint=tint,mirror=mirror,px=px,cage=cage);return fn
    return deco
def write(name,hp):
    parts=PIECES[name]['fn'](hp);tag=name+('_hp' if hp else '_lp');L=[]
    by={}
    for e,m in parts:by.setdefault(m,[]).append(e)
    k=0
    for m,es in by.items():
        c=MATS[m]
        for e in es:
            L.append(f"p{k}__{m} = {e} | mat(\"{m}\",color={pt(c)},metallic={1 if m in('metal','brass') else 0},roughness=.6) | smooth({50 if hp else 40})");k+=1
    p=f"{ROOT}/src/sculta/{tag}.sculta";open(p,'w').write(f"# Kurai clothing: {name} ({'high detail, bake source' if hp else 'game mesh'}), welds to {PIECES[name]['weld']}\n"+'\n'.join(L)+'\n');return p,tag
def build(name,hp,view=None,size=800):
    p,tag=write(name,hp);cmd=[SC,'eval','--scene','--no-strict','--out',f"{ROOT}/src/glb/{tag}.glb"]
    if view:cmd+=['--render',f"{ROOT}/src/prev/{tag}.png",'--view',view,'--size',str(size)]
    r=subprocess.run(cmd+[p],capture_output=True,text=True);o=r.stdout+r.stderr
    if not os.path.exists(f'{ROOT}/src/glb/{tag}.glb') or r.returncode not in(0,3):return f"{tag} FAIL {[l for l in o.splitlines() if 'p'!=l[2:3] and 'tags' not in l][:4]}"
    return f"{tag} ok {os.path.getsize(f'{ROOT}/src/glb/{tag}.glb')//1024}KB"
def main(names,view='quad'):
    json.dump({k:{a:b for a,b in v.items() if a!='fn'} for k,v in PIECES.items()},open(ROOT+'/src/meta.json','w'))
    names=names or list(PIECES)
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(lambda a:build(*a),[(n,h,view) for n in names for h in(True,False)]):print(r)





