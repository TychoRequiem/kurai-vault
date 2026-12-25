"""Solid rock bodies from a density field (2026-12-22, owner: hollow mountain meshes). Step 1 of 2, system Python (numpy + scipy).
python rockfield.py  -> rock_<name>.npz (closed quad meshes, Roblox axes: x, y up, z). Step 2: rockkit.py (Blender: reduce, texture, export)."""
import numpy as np, sys, os
from scipy.ndimage import map_coordinates, gaussian_filter, label, zoom
W=os.path.dirname(os.path.abspath(__file__)); F=np.float32
def lattice(seed,n=32): return np.random.default_rng(seed).uniform(-1,1,(n,n,n)).astype(F)
def noise(seed,x,y,z,oct=3,gain=.5):
    x,y,z=np.broadcast_arrays(x,y,z); o=np.zeros(x.shape,F); a=1.; t=0
    for i in range(oct):
        L=lattice(seed+i*17); s=2.0**i; o+=a*map_coordinates(L,[(x*s+3.1*i)%32,(y*s+7.7*i)%32,(z*s+1.3*i)%32],order=1,mode='grid-wrap').astype(F)*1.6; t+=a; a*=gain
    return o/t
ss=lambda a,b,v:(lambda q:q*q*(3-2*q))(np.clip((v-a)/(b-a),0,1))
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def rbox(x,z,hx,hz,r):
    """distance inside a rounded rectangle, positive inside"""
    qx,qz=np.abs(x)-(hx-r),np.abs(z)-(hz-r); return -(np.hypot(np.maximum(qx,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-r)
def nets(f,o,s):
    """surface nets: closed quad mesh around f>0; o = grid origin, s = step"""
    f=np.pad(f,1,constant_values=-1.); f=np.where(np.abs(f)<1e-4,-1e-4,f); I=f>0; nx,ny,nz=f.shape; c=np.zeros((nx-1,ny-1,nz-1,3),F); n=np.zeros((nx-1,ny-1,nz-1),F)
    for ax in range(3):
        for a in(0,1):
            for b in(0,1):
                j,k=[q for q in range(3) if q!=ax]; s0=[None]*3; s0[ax]=slice(0,-1); s0[j]=slice(a,f.shape[j]-1+a); s0[k]=slice(b,f.shape[k]-1+b); s1=list(s0); s1[ax]=slice(1,None); A,B=f[tuple(s0)],f[tuple(s1)]; m=(A>0)!=(B>0); t=np.where(m,A/np.where(m,A-B,1),0); c[...,ax]+=np.where(m,t,0); c[...,j]+=np.where(m,a,0); c[...,k]+=np.where(m,b,0); n+=m
    act=n>0; idx=np.full(act.shape,-1,np.int64); idx[act]=np.arange(act.sum()); g=np.stack(np.nonzero(act),-1); V=(g+c[act]/n[act][:,None]-1)*s+np.asarray(o); Q=[]
    for ax in range(3):
        j,k=(ax+1)%3,(ax+2)%3; s0=[slice(1,-1)]*3; s0[ax]=slice(0,-1); s1=list(s0); s1[ax]=slice(1,None); m=I[tuple(s0)]!=I[tuple(s1)]; e=np.stack(np.nonzero(m),-1);
        base=e.copy(); base[:,j]+=1; base[:,k]+=1; inn=I[tuple(base.T)]
        def at(dj,dk): q=base.copy(); q[:,j]-=dj; q[:,k]-=dk; return idx[tuple(q.T)]
        q=np.stack([at(1,1),at(0,1),at(0,0),at(1,0)],-1); q[~inn]=q[~inn][:,::-1]; Q.append(q)
    return V,np.concatenate(Q)
def keep(f):
    l,n=label(f>0);
    if n>1: b=np.bincount(l.ravel()); b[0]=0; f=np.where((l>0)&(l!=b.argmax()),-.5,f)
    # close air pockets inside the rock
    l,n=label(f<=0); b=np.bincount(l.ravel()); b[0]=0; return np.where((l>0)&(l!=b.argmax()),.5,f) if n>1 else f
def shade(f,s):
    """soft occlusion: how much rock is around a point"""
    return gaussian_filter((f>0).astype(F),7/s)
def save(name,f,o,s,extra=None):
    f=gaussian_filter(keep(f),.75); f=keep(f); V,Q=nets(f,o,s); g=(V-np.asarray(o))/s; q=lambda a:map_coordinates(a,g.T,order=1,mode='nearest'); occ=q(shade(f,s)); G=np.stack([q(d) for d in np.gradient(gaussian_filter(f,.8))],-1); N=-G/np.maximum(np.linalg.norm(G,axis=1,keepdims=True),1e-6)
    np.savez_compressed(f'{W}/rock_{name}.npz',V=V.astype(F),Q=Q,occ=occ.astype(F),up=N[:,1].astype(F)); print(name,len(V),'verts',len(Q)*2,'tris',V.min(0).round(1),V.max(0).round(1),flush=True)
def strata(x,y,z,seed,step,inset,h0=0):
    """how far the wall has stepped back at height y: ledges at uneven heights"""
    q=(y-h0)/step+.75*noise(seed,x*.011,y*.0,z*.011,2); k=np.floor(q); fr=q-k; w=.55+.9*np.abs(np.sin(k*2.4+seed)); return inset*(k+ss(.80,1.0,fr)*1.0)*1.0+inset*.35*(w-1)*ss(.1,.9,fr)
def rockwall(x,y,z,seed,amp=11):
    big=noise(seed+1,x*.016,y*.006,z*.016,2)*amp; cr=np.abs(noise(seed+2,x*.045,y*.011,z*.045,2)); fine=noise(seed+3,x*.12,y*.10,z*.12,2); blocks=noise(seed+4,np.floor(x/9+.5*fine)*.37,np.floor(y/11)*.41,np.floor(z/9)*.37,1)
    g=np.abs(noise(seed+6,x*.021,y*.004,z*.021,1)); return big-9*(1-ss(0,.30,cr))-amp*1.15*(1-ss(0,.34,g))+2.6*fine+1.9*blocks
# ------------------------------------------------------------------ faceted blocks: rock = many steep blocks with flat faces and a real top
class Rock:
    def __init__(s,X,Y,Z,step): s.X,s.Y,s.Z,s.s=X,Y,Z,step; s.f=np.full((len(X),len(Y),len(Z)),-40.,F)
    def block(s,rng,cx,cz,rx,rz,h,rot=0,lean=.13,tilt=.10,n=8,base=-30,taper=None):
        """steep polygon block: n side planes, slanted top; union into the field"""
        X,Y,Z=s.X,s.Y,s.Z; m=max(rx,rz)*1.5+26; i0,i1=np.searchsorted(X,[cx-m,cx+m]); k0,k1=np.searchsorted(Z,[cz-m,cz+m]); j1=min(len(Y),int(np.searchsorted(Y,h+22)))
        if i1<=i0 or k1<=k0: return
        x,y,z=np.meshgrid(X[i0:i1]-cx,Y[:j1],Z[k0:k1]-cz,indexing='ij',sparse=True); c,sn=np.cos(rot),np.sin(rot); e=None
        for q in range(n):
            a=2*np.pi*(q+rng.uniform(-.28,.28))/n; nx,nz=np.cos(a),np.sin(a); d=1/np.sqrt((nx/rx)**2+(nz/rz)**2)*rng.uniform(.90,1.06); wx,wz=nx*c-nz*sn,nx*sn+nz*c; le=lean*rng.uniform(.35,1.7); L=np.hypot(1,le); p=(d-(x*wx+z*wz)-le*(y-h*.35))/L; e=p if e is None else np.minimum(e,p)
        a=rng.uniform(0,6.28); t=(h+tilt*rng.uniform(.3,1.4)*(x*np.cos(a)+z*np.sin(a))-y)*.97; e=np.minimum(e,t); e=np.minimum(e,y-base); v=s.f[i0:i1,:j1,k0:k1]; np.maximum(v,e.astype(F),out=v)
    def rough(s,seed,crack=1.):
        x,y,z=np.meshgrid(s.X,s.Y,s.Z,indexing='ij',sparse=True); near=np.abs(s.f)<20; d=np.zeros(s.f.shape,F); X,Y,Z=[np.broadcast_to(q,s.f.shape)[near] for q in(x,y,z)]
        c1=np.abs(noise(seed+2,X*.030+Y*.006,Y*.007,Z*.030,2)); fine=noise(seed+3,X*.085,Y*.060,Z*.085,3); big=noise(seed+4,X*.02,Y*.016,Z*.02,1); s.f[near]+=(-5.5*crack*(1-ss(0,.20,c1))+3.0*fine+3.2*big).astype(F)
    def foot(s,seed,h,out,ground=0):
        """broad uneven foot of loose rock and soil around the body, plus loose boulders in it"""
        from scipy.ndimage import distance_transform_edt as edt
        j=int(np.searchsorted(s.Y,ground+h*.75)); d=edt(s.f[:,j,:]<=0)*s.s; X,Z=np.meshgrid(s.X,s.Z,indexing='ij'); w=1+.55*noise(seed,X*.022,0*X,Z*.022,2); t=ground+h*w*(1-d/(out*w))**1+1.7*noise(seed+1,X*.10,0*X,Z*.10,2); t=np.where(d>out*w*1.02,-60,t); s.t=t; y=s.Y[None,:,None]; np.maximum(s.f,((t[:,None,:]-y)*.75).astype(F),out=s.f)
        g=np.random.default_rng(seed+5); c=np.argwhere((d>3)&(d<out*.95)); 
        for q in c[g.permutation(len(c))[:int(len(c)*s.s*s.s/520)]]: r=g.uniform(2.6,6.2); s.block(g,s.X[q[0]],s.Z[q[1]],r,r*g.uniform(.7,1.1),max(t[q[0],q[1]],ground-3)+r*g.uniform(.5,1.0),g.uniform(0,3),.35,.5,6)
    def solidify(s,thin=3.0):
        """nothing thinner than about 2 x thin, no bowls in the top, no pockets, one body"""
        from scipy.ndimage import distance_transform_edt as edt, minimum_filter
        I=np.pad(s.f>0,2,mode='edge'); core=edt(I)*s.s>thin; o=thin+s.s*.45-edt(~core)*s.s; s.f=np.minimum(s.f,o[2:-2,2:-2,2:-2].astype(F)); s.f=keep(s.f)
        I=s.f>0; top=np.where(I.any(1),s.Y[len(s.Y)-1-np.argmax(I[:,::-1,:],1)],-99.); w=np.full_like(top,999.); w[0]=w[-1]=top[0]; w[:,0]=w[:,-1]=-99
        for _ in range(400):
            n=np.maximum(top,minimum_filter(w,3)); 
            if np.allclose(n,w): break
            w=n
        low=(w-top)>.5; b=np.broadcast_to(low[:,None,:],s.f.shape); y=s.Y[None,:,None]; s.f=np.where(b&(y>top[:,None,:]-2*s.s),np.maximum(s.f,np.minimum(w[:,None,:]+1-y,s.s)),s.f).astype(F); return float((w-top).max())
def cliff(name,seed,w=128,d=60,h=116,s=2.6):
    X=np.arange(-w/2-52,w/2+52,s,F); Y=np.arange(-17,h+40,s,F); Z=np.arange(-d/2-50,d/2+50,s,F); R=Rock(X,Y,Z,s); g=np.random.default_rng(seed)
    tall=g.permutation(4)      # which of the four main blocks is highest
    for i in range(4): cx=(i-1.5)*w*.235+g.uniform(-4,4); R.block(g,cx,g.uniform(-3,3),w*g.uniform(.155,.20),d*g.uniform(.40,.50),h*(1.0,.90,.80,.66)[tall[i]]*g.uniform(.97,1.05),g.uniform(-.35,.35),.10,.12)
    for i in range(9): sd=1 if i%2 else -1; R.block(g,g.uniform(-.46,.46)*w,sd*d*g.uniform(.34,.48),g.uniform(12,21),g.uniform(9,15),h*g.uniform(.24,.72),g.uniform(-.6,.6),.12,.16,7)
    for sx in(-1,1): R.block(g,sx*w*.45,g.uniform(-9,9),g.uniform(14,19),g.uniform(16,24),h*g.uniform(.38,.62),g.uniform(-.5,.5),.14,.15,7)
    R.rough(seed,.8); R.foot(seed+31,11,24); b=R.solidify(); R.f=np.minimum(R.f,np.broadcast_to(Y[None,:,None]+14,R.f.shape)); print('bowl',round(b,1)); save(name,R.f,(X[0],Y[0],Z[0]),s)
VOID=(120.,17.,25.,-352.,-640.)   # tunnel: centre x, half width, height, front z, back z (terrain lines the inside)
def mountain(s=3.0):
    X=np.arange(-330,330.1,s,F); Y=np.arange(-18,266,s,F); Z=np.arange(-645,-340,s,F); R=Rock(X,Y,Z,s); g=np.random.default_rng(77)
    top=lambda x:np.interp(x,[-250,-205,-150,-95,-40,30,85,130,175,215,250],[92,142,176,206,186,214,192,204,166,124,84])
    for x in np.arange(-225,226,38): R.block(g,x+g.uniform(-6,6),-482+g.uniform(-8,8),g.uniform(33,46),g.uniform(48,62),top(x)*g.uniform(.96,1.05),g.uniform(-.25,.25),.09,.09,9)      # core
    for x in np.arange(-240,241,30):                                                                                                      # village side: buttresses, then a middle ledge
        R.block(g,x+g.uniform(-7,7),-424+g.uniform(-5,5),g.uniform(17,25),g.uniform(22,30),top(x)*g.uniform(.60,.80),g.uniform(-.3,.3),.09,.12,8)
        R.block(g,x+15+g.uniform(-7,7),-400+g.uniform(-4,5),g.uniform(13,21),g.uniform(14,20),top(x)*g.uniform(.22,.48),g.uniform(-.4,.4),.10,.16,7)
    for x in np.arange(-240,241,33):                                                                                                      # back: broken steps down
        R.block(g,x+g.uniform(-8,8),-535+g.uniform(-6,6),g.uniform(19,30),g.uniform(20,30),top(x)*g.uniform(.50,.80),g.uniform(-.4,.4),.13,.14,8)
        R.block(g,x+16+g.uniform(-8,8),-562+g.uniform(-7,6),g.uniform(15,25),g.uniform(14,22),top(x)*g.uniform(.16,.46),g.uniform(-.5,.5),.16,.18,7)
    for sx in(-1,1):
        for z in(-440,-478,-520): R.block(g,sx*g.uniform(252,268),z+g.uniform(-9,9),g.uniform(18,27),g.uniform(18,26),g.uniform(34,86),g.uniform(-.5,.5),.16,.18,7)
    R.rough(43,1.15); R.foot(131,13,27,3); b=R.solidify(3.4); print('bowl',round(b,1)); f=R.f; x,y,z=np.meshgrid(X,Y,Z,indexing='ij',sparse=True)
    cx,hw,hh,z0,z1=VOID; ax=np.abs(x-cx); t=np.maximum(ax-hw,y-(hh-6)-np.sqrt(np.maximum(36*(1-(ax/hw)**2),0))); t=np.maximum(t,np.maximum(z-z0,z1-z)); f=np.minimum(np.minimum(f,t),y+14); f=np.minimum(f,-(z+366)*.8+2).astype(F); f=keep(f)
    np.savez_compressed(W+'/rock_mtnfield.npz',f=gaussian_filter(f,.75),X=X,Y=Y,Z=Z)
    n=len(X); cuts=[0]+[int(np.searchsorted(X,c)) for c in(-168,-78,0,78,168)]+[n]
    for i,(a,b) in enumerate(zip(cuts[:-1],cuts[1:])):
        q=f.copy(); q[:a]=-1; q[b+1:]=-1; lo,hi=max(a-2,0),min(b+3,n); save('mtn_'+'abcdef'[i],q[lo:hi],(X[lo],Y[0],Z[0]),s)
def scar(name,seed,H,Rx,Ry,cuts,s=.42):
    X=np.arange(-Rx*1.7,Rx*1.7,s,F); Y=np.arange(-4,H+2,s,F); Z=np.arange(-Ry*1.9,Ry*1.9,s,F); x,y,z=np.meshgrid(X,Y,Z,indexing='ij'); v=np.clip((y+3)/(H+3),0,1.2); xx,zz=x-y*.05,z
    r=(np.abs(xx/Rx)**3+np.abs(zz/Ry)**3)**(1/3); f=((1-.30*v**2.2)*(1+.17*noise(seed,x*.16,y*.12,z*.16,2))-r)*Ry; f=np.minimum(f+.22*noise(seed+3,x*.6,y*.5,z*.6,2),(H+1.6*noise(seed+5,x*.25,0*y,z*.25,1)-y)*.8)
    for cx,cz,an,L,dp in cuts:
        a=np.radians(an); u=(xx-cx)*np.cos(a)+(y-cz)*np.sin(a); w=-(xx-cx)*np.sin(a)+(y-cz)*np.cos(a)+.006*u*u; f=f-np.where((z>0)&(np.abs(u)<L),1.1*dp*np.exp(-(w/.42)**2)*np.sqrt(np.clip(1-(u/L)**2,0,1)),0)
    save(name,np.minimum(f,y+3),(X[0],Y[0],Z[0]),s)
if __name__=='__main__':
    a=sys.argv[1:] or ['cliffs','mountain','scars']
    if 'cliffs' in a: cliff('ridge_a',101); cliff('ridge_b',202,122,64,124); cliff('ridge_c',303,138,58,106); cliff('ridge_d',411,118,62,134)
    if 'mountain' in a: mountain()
    if 'scars' in a: scar('scar_a',3,17,5.4,3.2,[(-.6,9.5,38,6.5,1.5),(.9,7.6,38,6,1.3),(-.4,12.6,-22,4.5,1.0)]); scar('scar_b',8,11,6.4,3.6,[(0,5.6,-32,6,1.5),(-.5,6.5,41,5.5,1.4),(1.8,3.0,-30,4,.9)])
