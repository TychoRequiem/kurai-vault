"""The Fallen Elder (big root arch on the Leaf square), second version: arch and both feet as ONE grown skin.
Steps (geometry runs in the system python, Blender only thins out, exports and renders):
  python root2.py field            -> root2/_dense.npz   smooth body from the old centre lines (soft union), cut under the ground
  blender -b --python root2.py -- thin   -> root2/_low.npz     fewer triangles, most of them kept at eye level
  python root2.py bark             -> root2/_skin.npz    normals and bark coordinates that follow the growth
  blender -b --python root2.py -- export -> root2/*.glb + root2/pos.json + root2/collision.json
Space: x = Roblox x, y = -(Roblox z - 24070), z = Roblox y - 300. Old source: env.py landmark() (not changed)."""
import sys, os, math, json, random
W=os.path.dirname(os.path.abspath(__file__)); O=W+'/root2/'; os.makedirs(O,exist_ok=True)
import numpy as np
SQ=np.array([1,1,.65]); TILE=16.0; CUT=-2.4; LIMIT=1.2; LOWTILE=float(os.environ.get('LOWTILE','12')); VOX=.75
# ---------------------------------------------------------------- old centre lines
def old_trunk():
    n=26; P=[]; R=[]
    for i in range(n+1):
        t=i/n; x=-78+156*t; z=-6+50*math.sin(math.pi*min(1,max(0,t*.96+.02)))**.62-2*t; y=9*math.sin(t*4.2)+3*math.sin(t*9); P.append((x,y,z)); R.append(13.5-6.5*t+5*max(0,.14-t)/.14+4*max(0,t-.88)/.12)
    return np.array(P),np.array(R)
def spl(P,m):
    """Catmull-Rom through P, m points per span"""
    P=np.asarray(P,float); n=len(P); out=[]
    for j in range(n-1):
        a,b,c,d=P[max(0,j-1)],P[j],P[j+1],P[min(n-1,j+2)]
        for u in np.arange(m)/m: out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    out.append(P[-1]); return np.array(out)
def resample(P,A,step):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; m=max(4,int(s[-1]/step)); t=np.linspace(0,s[-1],m+1)
    return np.stack([np.interp(t,s,P[:,i]) for i in range(3)],1),[np.interp(t,s,a) for a in A],s[-1]
# ---------------------------------------------------------------- roots: heading (deg, plan), start size, length, height, bends, child
# each root: points (distance from the foot centre, sideways, height of its core), radius at start / end
C_W=np.array([-77.,0,0]); C_E=np.array([77.,-6,0])
def root(c,ang,pts,r0,r1,side=0,z0=20,pull=0):
    """pts = [(dist, sideways, z)...]; a first stretch climbs inside the trunk so the buttress grows out of it"""
    a=math.radians(ang); d=np.array([math.cos(a),math.sin(a),0]); s=np.array([-d[1],d[0],0]); return [c+d*q[0]+s*q[1]+np.array([0,0,q[2]]) for q in pts],r0,r1
def ROOTS():
    L=[]
    def add(c,ang,pts,r0,r1,kind='main'): p,r0,r1=root(c,ang,pts,r0,r1); L.append(dict(p=p,r0=r0,r1=r1,kind=kind,foot='W' if c[0]<0 else 'E'))
    def fork(par,at,turn,length,r,wob=2.0):
        """side root out of root `par` at fraction `at`, turned by `turn` degrees"""
        P=spl(L[par]['p'],10); i=int(at*(len(P)-1)); p=P[i]; j=max(0,i-9); t=P[i]-P[j]; t[2]=0; t/=np.linalg.norm(t); a=math.atan2(t[1],t[0]); b=P[j]
        f=lambda q,tu:np.array([math.cos(a+math.radians(tu)),math.sin(a+math.radians(tu)),0])*q
        e=p+f(length*.33,turn*.75); g=e+f(length*.34,turn*1.15); h=g+f(length*.33,turn*.8); s=1 if turn>0 else -1
        L.append(dict(par=par,p=[b,p+[0,0,-.2],np.r_[e[:2],r*.25],np.r_[g[:2],-r*.1],np.r_[h[:2],-r*1.1-1]],r0=r,r1=r*.35,kind='fork',foot=L[par]['foot']))
    # Plan courses = the old roots (so benches and washing lines keep clear), only west 5 goes round the bench at (-93,-15). z = height of the core, sizes differ.
    def old(ft,first,xy,z,r0,r1):
        L.append(dict(p=[np.array(first,float)]+([np.array(q,float) for q in xy] if z is None else [np.array([x,y,h]) for (x,y),h in zip(xy,z)]),r0=r0,r1=r1,kind='main',foot=ft))
    old('W',(-54,12,22.5),[(-60,14,15.5),(-63.6,15,9.4),(-63.4,17.4,5.2),(-60.8,20.8,2.9),(-59.4,27.1,1.7),(-57.2,32,.3),(-52.8,34.4,-2.5)],None,4.3,1.4)# 0 inside north
    old('W',(-64,8,21),[(-73,9),(-75.8,16),(-74.6,24),(-73.4,30.4),(-76.6,37.7),(-78.3,44.5),(-75.5,50)],[13.4,8.2,4.8,3.6,2.4,.5,-2.6],5.7,1.6)                  # 1 north
    old('W',(-66,7,19),[(-76,6),(-80.6,10.4),(-83,15.4),(-84.8,19.5),(-89.6,21.8),(-93,25),(-93,29.6)],[12.4,7.6,4.0,2.3,1.4,.3,-2.5],4.4,1.4)                      # 2 north-west
    old('W',(-68,4,20.5),[(-79.5,3),(-87.1,5),(-94,8.2),(-99.4,10.4),(-106,9.2),(-112,9.6),(-116.5,13)],[13.8,9.0,5.4,3.6,2.7,.8,-2.6],6.2,1.8)                    # 3 left of the middle in the owner's view
    old('W',(-68,1,20.5),[(-79.5,0),(-87.4,-1.4),(-94.6,-2),(-100.4,-2.4),(-106,-6.4),(-111.4,-9.4),(-117,-8.6)],[12.4,7.4,4.2,2.6,1.9,.5,-2.5],4.9,1.5)           # 4 middle
    old('W',(-67,-1,20),[(-77.4,-3.4),(-81.6,-8.4),(-84.8,-13),(-87,-18),(-89.6,-22.8),(-93.4,-26.6),(-98.6,-28.6)],[13.2,8.8,5.4,3.6,2.2,.6,-2.6],5.7,1.6)        # 5 right, round the bench
    old('W',(-64,-3,21),[(-73,-6),(-75,-12.4),(-76.4,-20),(-76.4,-26.4),(-72.6,-33.7),(-70.8,-40.5),(-73.3,-46.6)],[13.2,8.4,5.2,3.2,2.3,.4,-2.6],5.3,1.5)          # 6 south
    old('W',(-54,-2,21.5),[(-60,-5.6,14.8),(-64.2,-9,8.9),(-64.8,-12.2,5),(-62.8,-14.9,2.7),(-57,-16,1.5),(-53,-18.4,.3),(-51.8,-23,-2.5)],None,4.1,1.3)# 7 inside south
    add(C_W,4,[(5,0,9),(12,0,4.6),(17,.6,2),(21,1.4,0),(25,1,-2.4)],3.0,1.2)                                                                                          # 8 toe under the arch
    add(C_W,201,[(2,0,11),(8,0,7),(13,-.4,3.2),(17,0,1.0),(22.5,.4,-2.0)],3.2,1.0)                                                                                    # 9 toe between middle and right
    fork(3,.62,-38,16,2.7); fork(1,.52,-40,15,2.5); fork(6,.55,-36,13,2.3)   # 10-12
    old('E',(58.5,-6.5,18),[(63.6,-8.6,12.6),(66.4,-11,7.8),(65.6,-14.4,4.4),(62,-17.8,2.7),(57.6,-22,1.6),(55.8,-28.4,.9),(53,-33.4,0),(48,-35.4,-2.2)],None,3.1,1.0)# 14
    old('E',(68,-6,15),[(74.5,-9.4),(77,-14.9),(76.8,-21.6),(76.6,-26.6),(80.2,-32.4),(82.2,-37.6),(80.2,-42.8)],[9.8,6.4,3.9,2.8,1.4,.2,-2.2],3.7,1.1)                # 15
    old('E',(69,-5,15),[(78.3,-7.4),(85,-12.2),(90.2,-17.6),(94.4,-22),(101.6,-24),(107.2,-27.2),(109.6,-32.8)],[9.6,6.0,3.4,2.2,1.4,.2,-2.2],3.4,1.1)                  # 16
    old('E',(68,-4,15.5),[(79.5,-4.6),(88.2,-4.4),(95.8,-5.2),(101.8,-5.4),(108.8,-2.6),(115,-1.4),(120.8,-4)],[10,6.6,4.2,2.9,2.0,.5,-2.2],4.0,1.2)                    # 17 outward
    old('E',(69,-3,15),[(78,-1.2),(82.4,3.2),(87,6.8),(90.8,10),(91.8,16.1),(94.2,20.6),(99.2,22)],[9.8,6.2,3.4,2.1,1.2,.2,-2.2],3.3,1.0)                                # 18
    old('E',(68,-2,15),[(74.8,1),(77,7),(78.9,13.4),(80,18.6),(77.4,25.1),(76.6,30.7),(79.8,35.2)],[10,6.5,4.0,2.9,1.5,.2,-2.2],3.7,1.1)                                 # 19
    old('E',(58.5,1.6,18),[(63.8,2.4,12.6),(67.4,4,7.8),(68.6,7.6,4.4),(67.8,11.4,2.7),(65.2,15.8,1.5),(59.6,18.6,.8),(56,22.2,0),(55.6,27.6,-2.2)],None,3.0,1.0)# 20
    add(C_E,178,[(3,0,6.5),(8,0,3.4),(12,.5,1.2),(17,.8,-2.2)],2.4,1.0)                                                                                                # 21 toe under the arch
    fork(16,.60,38,13,1.9); fork(14,.52,-38,12,1.8); fork(18,.52,-38,12,1.8)
    for a,b in((8,0),(9,5),(21,20)): L[a]['par']=b                 # toes share the bark of the root beside them
    return L
# ---------------------------------------------------------------- the body as a distance field
class Body:
    def __init__(s):
        P,R=old_trunk(); s.oldP=P; n=len(P)
        x=np.array([1.,0,0]); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; X=[]
        for t in T: x=x-t*x.dot(t); x/=np.linalg.norm(x); X.append(x)
        # go down into the ground with a soft bend at both ends
        P2=np.vstack([[-83,0,-16],[-81.5,0,-5.5],P,[80.5,-6.8,-6.5],[82,-6.8,-16]]); X=np.vstack([X[0],X[0],X,X[-1],X[-1]]); i0=np.r_[-2,-1,np.arange(n),n,n+1].astype(float)
        R=R.copy(); R[0]=15.4; R[1]=16.0; R[2]=15.4; R[-1]=7.9; R[-2]=7.8; R[-3]=7.4; R2=np.r_[13.6,14,R,7.9,7.9]
        m=8; p=spl(P2,m); r=spl(R2[:,None],m)[:,0]; X=spl(X,m); ii=spl(i0[:,None],m)[:,0]; t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; X-=t*(X*t).sum(1)[:,None]; X/=np.linalg.norm(X,axis=1)[:,None]
        s.tp,s.tr,s.tt,s.tx,s.ti=p,r,t,X,ii; s.tl=np.linalg.norm(np.gradient(p,axis=0),axis=1); s.ty=np.cross(t,X)
        at=lambda t:P[int(t*26)]+(P[int(t*26)+1]-P[int(t*26)])*(t*26-int(t*26)); s.trees=[(*at(t)[:2],r_) for t,r_ in((.2,2.4),(.42,2.7),(.63,2.1),(.82,2.0))]
        s.roots=[]
        for q in ROOTS():
            p=spl(q['p'],12); L=np.linspace(0,1,len(p)); p,(l,),ln=resample(p,[L],.5); s_=np.linspace(0,1,len(p)); r=q['r1']+(q['r0']-q['r1'])*(1-s_)**1.0; r=r*(.55+.45*np.clip(s_*5,0,1)) if q['kind']=='main' else r; r=r*(1-.42*np.clip((s_-.68)/.32,0,1)**1.3)
            t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; sd=np.cross(t,[0,0,1.]); sd/=np.maximum(np.linalg.norm(sd,axis=1),1e-6)[:,None]; g=np.clip(s_*5 if q['kind']=='main' else s_*0+1,0,1)*np.clip(1.35-np.abs(t[:,2])*1.7,0,1); g=np.convolve(np.pad(g,6,mode='edge'),np.ones(13)/13,'valid')
            s.roots.append(dict(id=q.get('par',len(s.roots)),p=p,r=r,t=t,s=sd,g=g,ln=ln,w=q['foot'],k=q['kind'],ph=len(s.roots)*1.7,s_=s_))
        from scipy.spatial import cKDTree
        s.tk=cKDTree(s.tp)
        for q in s.roots: q['k3']=cKDTree(q['p']*SQ)
    def trunk(s,X):
        j=s.tk.query(X)[1]; v=X-s.tp[j]; al=(v*s.tt[j]).sum(1); h=s.tl[j]; f=np.clip(al/h,-1,1); v=v-s.tt[j]*al[:,None]; d=np.linalg.norm(v,axis=1); lerp=lambda q:q[j]+(np.where(f>0,q[np.minimum(j+1,len(q)-1)],q[np.maximum(j-1,0)])-q[j])*abs(f); a=np.arctan2((v*s.ty[j]).sum(1),(v*s.tx[j]).sum(1)); i=lerp(s.ti); f2=np.clip(np.minimum(i,26-i)/5,.75,1)
        r=lerp(s.tr)*(1+f2*(.09*np.sin(a*5+i*.24)+.055*np.sin(a*9-i*.31)+.03*np.sin(a*14+i*.5))); r=r-2.6*np.exp(-((X[:,0]+55.8)**2+(X[:,1]-7.9)**2)/30-np.maximum(0,np.abs(X[:,2]-7)-4)**2/14);   # shallow hollow: one lantern hung half inside the bark
        for tx,ty,tr in s.trees: r=r+1.9*np.exp(-((X[:,0]-tx)**2+(X[:,1]-ty)**2)/(2*(1.45*tr)**2))*(X[:,2]>s.tp[j][:,2])   # soft foot under the young trees
        return d-r,s.tt[j]
    def rootd(s,q,X):
        # nearest point in plan (roots lie on the ground), then an arch-shaped section: round on top, straight and widening below
        j=q['k3'].query(X*SQ)[1]; v=X-q['p'][j];         end=((j==0)|(j==len(q['p'])-1)); al=np.where(end,0,np.clip((v*q['t'][j]).sum(1),-.6,.6)); v=v-q['t'][j]*al[:,None]; f=j+al/.5; J=np.arange(len(q['p'])); g=np.interp(f,J,q['g']); z=v[:,2]; low=z<0; dep=np.where(low,-z,0); z2=np.where(low,z*(1-g),z); side=(v*q['s'][j]).sum(1); al=(v*q['t'][j]).sum(1); hor=np.sqrt(side**2+np.where(end,al,0)**2)
        ph=np.arctan2(side,np.maximum(z2,-1e9)+np.interp(f,J,q['r'])*.35); L=f*.5; sm=np.clip(1.6-f/len(J),.6,1.2)
        r=np.interp(f,J,q['r'])*(1+sm*(.10*np.sin(3*ph+q['ph']+L*.05)+.075*np.sin(5*ph-q['ph']*2-L*.07)+.05*np.sin(L*.33+q['ph']))); h=np.maximum(np.interp(f,J,q['p'][:,2]),.1); rr=np.interp(f,J,q['r']); r=r-g*.24*rr*np.sin(np.pi*np.clip(dep/h,0,1)**.8)*np.clip((h-rr*.5)/rr,0,1)+g*np.clip(1.6-X[:,2],0,2.5)*.24*np.clip(1.15-f/len(J),0,1)
        return np.sqrt(hor**2+z2**2)-r,q['t'][j]*(-1 if q['w']=='W' else 1)
    def __call__(s,X,field=False,k=2.2):
        X=np.asarray(X,float); d,t=s.trunk(X); D=[d]; T=[t]
        for q in s.roots:
            lo=q['p'].min(0)-14; hi=q['p'].max(0)+14; m=((X>lo)&(X<hi)).all(1); dd=np.full(len(X),99.); tt=np.zeros_like(X)
            if m.any(): dd[m],tt[m]=s.rootd(q,X[m])
            D.append(dd); T.append(tt)
        D=np.array(D); m=D.min(0); w=np.exp(-np.clip((D-m)/k,0,40)); S=w.sum(0); d=m-k*np.log(S)*.8
        if not field: return d
        w=w/S; return d,(w[...,None]*np.array(T)).sum(0)
    def near(s,X):
        """distance to each family of roots (root + its forks and toes)"""
        ids=sorted({q['id'] for q in s.roots}); D=np.array([s.rootd(q,X)[0] for q in s.roots]); return np.array(ids),np.array([D[[k for k,q in enumerate(s.roots) if q['id']==i]].min(0) for i in ids])
    def grad(s,X,h=.25):
        G=np.stack([s(X+np.eye(3)[i]*h)-s(X-np.eye(3)[i]*h) for i in range(3)],1); return G/np.maximum(np.linalg.norm(G,axis=1),1e-9)[:,None]
    def snap(s,X,n=5,lim=.6):
        for _ in range(n): X=X-s.grad(X)*np.clip(s(X),-lim,lim)[:,None]*.9
        return X
def surface_nets(f,lo,hi,h):
    """isosurface of f on a grid (naive surface nets) -> verts, quads"""
    n=np.ceil((np.array(hi)-lo)/h).astype(int)+1; ax=[lo[i]+np.arange(n[i])*h for i in range(3)]; F=np.empty(n,np.float32)
    # coarse pass first: only cells near the surface are worked out in full
    st=4; cn=[a[::st] for a in ax]; G=np.stack(np.meshgrid(*cn,indexing='ij'),-1).reshape(-1,3); c=f(G).reshape([len(a) for a in cn]);
    from scipy.ndimage import zoom
    for i in range(3): c=np.repeat(c,st,axis=i)
    c=np.roll(c,(st//2,)*3,(0,1,2))[:n[0],:n[1],:n[2]]; pad=[(0,n[i]-c.shape[i]) for i in range(3)]; c=np.pad(c,pad,mode='edge'); F[:]=c; near=np.abs(c)<h*st*3.2; I=np.argwhere(near); print('grid',n,'near',len(I))
    for a in range(0,len(I),400000): q=I[a:a+400000]; F[q[:,0],q[:,1],q[:,2]]=f(np.array(lo)+q*h)
    S=F<0; cnt=np.zeros(n-1,np.int8); P=np.zeros((*(n-1),3),np.float32); K=np.zeros(n-1,np.float32)
    sl=lambda o,i:slice(o,n[i]-1+o)
    for o in np.ndindex(2,2,2): cnt+=S[sl(o[0],0),sl(o[1],1),sl(o[2],2)]
    act=(cnt>0)&(cnt<8)
    for axi in range(3):
        for o in np.ndindex(2,2):
            a=[0,0,0]; oth=[i for i in range(3) if i!=axi]; a[oth[0]],a[oth[1]]=o; b=list(a); b[axi]=1
            fa=F[tuple(sl(a[i],i) for i in range(3))]; fb=F[tuple(sl(b[i],i) for i in range(3))]; m=(fa<0)!=(fb<0); t=np.where(m,fa/np.where(m,fa-fb,1),0); K+=m
            for i in range(3): P[...,i]+=np.where(m,(t if i==axi else a[i]),0)
    id_=np.full(n-1,-1,np.int64); id_[act]=np.arange(act.sum()); V=np.array(lo)+(np.argwhere(act)+P[act]/K[act][:,None])*h; Q=[]
    for axi in range(3):
        o1,o2=[i for i in range(3) if i!=axi]; a=S.take(range(n[axi]-1),axi); b=S.take(range(1,n[axi]),axi); E=np.argwhere(a!=b); ok=(E[:,o1]>0)&(E[:,o2]>0)&(E[:,o1]<n[o1]-1)&(E[:,o2]<n[o2]-1); E=E[ok]; ins=a[tuple(E.T)]
        def c(d1,d2): q=E.copy(); q[:,o1]-=d1; q[:,o2]-=d2; return id_[tuple(q.T)]
        q=np.stack([c(1,1),c(0,1),c(0,0),c(1,0)],1); flip=ins if axi!=1 else ~ins; q[~flip]=q[~flip][:,::-1]; Q.append(q)
    return V,np.vstack(Q)
def cmd_field():
    B=Body(); lo=np.array([-136.,-66,CUT-1.5]); hi=np.array([136.,66,58]); V,Q=surface_nets(B,lo,hi,VOX); Q=Q[(Q>=0).all(1)]; print('raw',V.shape,Q.shape)
    V=B.snap(V,2,.3); keep=V[Q][:,:,2].mean(1)>CUT+.4; Q=Q[keep]; u,inv=np.unique(Q,return_inverse=True); V=V[u]; Q=inv.reshape(-1,4)
    # biggest piece only
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    e=np.vstack([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]]]); nc,l=connected_components(coo_matrix((np.ones(len(e)),e.T),(len(V),)*2)); print('pieces',nc,np.bincount(l)[:12]); k=np.bincount(l).argmax(); m=l==k; Q=Q[m[Q[:,0]]]; u,inv=np.unique(Q,return_inverse=True); V=V[u]; Q=inv.reshape(-1,4)
    n=B.grad(V); fn=np.cross(V[Q[:,1]]-V[Q[:,0]],V[Q[:,2]]-V[Q[:,0]]); print('outward',(np.einsum('ij,ij->i',fn,n[Q[:,0]])>0).mean()); np.savez(O+'_dense.npz',v=V,q=Q); print('dense',len(V),len(Q)*2,'tris')
# ---------------------------------------------------------------- Blender side
def cmd_thin(target):
    import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); d=np.load(O+'_dense.npz'); me=bpy.data.meshes.new('d'); me.from_pydata(d['v'].tolist(),[],d['q'].tolist()); o=bpy.data.objects.new('d',me); bpy.context.scene.collection.objects.link(o)
    v=d['v']; g=o.vertex_groups.new(name='w'); far=np.clip((v[:,2]-16)/14,0,1)                       # high on the arch may be coarser than at eye level
    for lv in range(11): idx=np.where(np.round(far*10)==lv)[0].tolist(); g.add(idx,lv/10*.8+.1,'REPLACE')
    tr=sum(len(p.vertices)-2 for p in me.polygons); m=o.modifiers.new('m','DECIMATE'); m.ratio=target/tr; m.vertex_group='w'; m.vertex_group_factor=1.0; m.use_collapse_triangulate=True
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V=np.array([x.co for x in e.vertices]); T=np.array([p.vertices[:] for p in e.polygons]); print('TRI thin',tr,'->',len(T)); np.savez(O+'_low.npz',v=V,t=T)
def cmd_bark():
    from scipy.sparse import coo_matrix; from scipy.sparse.linalg import spsolve
    B=Body(); d=np.load(O+'_low.npz'); V,T=d['v'],d['t']; V=B.snap(V,3,.4); ids,D=B.near(V); lb=D.argmin(0); cut={}; NV=[]; T2=[]; TL=[]
    def mid(a,b):
        if lb[a]==lb[b] or min(V[a,2],V[b,2])>7.5: return None
        k=(min(a,b),max(a,b))
        if k not in cut: a_,b_=k; g0=D[lb[a_],a_]-D[lb[b_],a_]; g1=D[lb[a_],b_]-D[lb[b_],b_]; t=np.clip(g0/(g0-g1) if g0!=g1 else .5,.12,.88); cut[k]=len(V)+len(NV); NV.append(V[a_]+(V[b_]-V[a_])*t)
        return cut[k]
    for a,b,c_ in T.tolist():
        m=[mid(a,b),mid(b,c_),mid(c_,a)]; n=sum(x is not None for x in m)
        if n==0: T2.append((a,b,c_)); TL.append(lb[a] if lb[a] in(lb[b],lb[c_]) else lb[b])
        elif n==1:
            while m[0] is None: a,b,c_=b,c_,a; m=m[1:]+m[:1]
            T2+=[(a,m[0],c_),(m[0],b,c_)]; TL+=[lb[a],lb[b]]
        elif n==2:
            while m[1] is not None: a,b,c_=b,c_,a; m=m[1:]+m[:1]
            T2+=[(a,m[0],m[2]),(m[0],b,c_),(m[0],c_,m[2])]; TL+=[lb[a],lb[b],lb[b]]
        else: T2+=[(a,m[0],m[2]),(m[0],b,m[1]),(m[1],c_,m[2]),(m[0],m[1],m[2])]; TL+=[lb[a],lb[b],lb[c_],lb[a]]
    T=np.array(T2); tl=np.array(TL); V=np.vstack([V,np.array(NV)]); V=np.vstack([V[:len(lb)],B.snap(V[len(lb):],2,.3)]); print('tris with fold lines',len(T))
    N=B.grad(V,.5); c=V[T].mean(1); fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); A=np.linalg.norm(fn,axis=1); fn/=np.maximum(A,1e-9)[:,None]; ok=(np.einsum('ij,ij->i',fn,B.grad(c))>0); print('flipped faces',(~ok).sum())
    G=B(c,True)[1]; G-=fn*(G*fn).sum(1)[:,None]; G/=np.maximum(np.linalg.norm(G,axis=1),1e-9)[:,None]; H=np.cross(G,fn)
    # angle round the trunk (0 = seam on top of the arch / outer side of the feet) decides on which side of the seam a corner lies
    j=B.tk.query(V)[1]; up=np.array([0,0,1.]); Zt=up-B.tt*(B.tt@up)[:,None]; Zt/=np.linalg.norm(Zt,axis=1)[:,None]; Yt=np.cross(B.tt,Zt); q=V-B.tp[j]; an=np.arctan2((q*Yt[j]).sum(1),(q*Zt[j]).sum(1))
    foot=np.where(V[:,0]<0,1,-1); C=np.where((V[:,0]<0)[:,None],C_W,C_E); pl=np.arctan2(V[:,1]-C[:,1],(V[:,0]-C[:,0])*-foot); low=np.clip((20-V[:,2])/8,0,1)*(np.abs(V[:,0])>50); mm=(V[:,2]>12)&(V[:,2]<20)&(np.abs(an)<2)&(np.abs(an)>.3); sg=np.where(V[:,0]<0,np.sign(np.median((an*pl*foot)[mm&(V[:,0]<-50)])),np.sign(np.median((an*pl*foot)[mm&(V[:,0]>50)]))); a2=np.where(low>.5,pl*foot*sg,an)
    # corners: wrap where a triangle straddles the seam (angles near 0 with different signs)
    s=a2[T]; st=(s.min(1)<0)&(s.max(1)>=0)&(np.abs(s).max(1)<1.6); side=(a2>=0); nv=len(V)
    # vertices touching the seam from the other side get a twin
    twin=-np.ones(nv,int); tw=np.unique(T[st][~side[T[st]]]); twin[tw]=nv+np.arange(len(tw)); TT=T.copy(); m=st[:,None]&~side[T]; TT[m]=twin[T[m]]; nn=nv+len(tw); print('seam corners',len(tw))
    nn0=nn; vz=np.r_[V[:,2],V[tw,2]]; key=TT*100+tl[:,None]; uq,inv=np.unique(key,return_inverse=True); FT=inv.reshape(-1,3); base=uq//100; first=np.unique(base,return_index=True)[1]; lead=np.zeros(nn0,int); lead[base[first]]=first; dup=np.where(np.arange(len(uq))!=lead[base])[0]; ta,tb=dup,lead[base[dup]]; tz=vz[base[dup]]; tie=np.clip((tz-1.5)/5,0,1)**3*300
    alive=np.zeros(nn0,bool); alive[base]=True; pr_=alive[tw]&alive[nv+np.arange(len(tw))]; tw=tw[pr_]; s1=lead[tw]; s2=lead[(nv+np.arange(len(pr_)))[pr_]]; TT=FT; nn=len(uq); print('fold corners',len(dup))
    # least squares: grad u = across/16, grad v = along/16 on every triangle
    e=[V[T[:,(i+2)%3]]-V[T[:,(i+1)%3]] for i in range(3)]; gr=[np.cross(fn,e[i])/A[:,None] for i in range(3)]; I=[];J=[];K=[];bu=np.zeros(nn);bv=np.zeros(nn); wt=A/2; tile=(TILE-LOWTILE)*(lambda q:q*q*(3-2*q))(np.clip((c[:,2]-2)/13,0,1))+LOWTILE; tile=np.where(np.abs(c[:,0])>50,tile,TILE)
    for i in range(3):
        np.add.at(bu,TT[:,i],wt*(gr[i]*H).sum(1)/tile); np.add.at(bv,TT[:,i],wt*(gr[i]*G).sum(1)/tile)
        for k in range(3): I.append(TT[:,i]);J.append(TT[:,k]);K.append(wt*(gr[i]*gr[k]).sum(1))
    I,J,K=map(np.concatenate,(I,J,K)); z=V[tw,2]; west=V[tw,0]<0; hold=np.clip((np.where(west,34,24)-z)/8,0,1)**2*300
    def solve(b,kw,ke,free=True):
        w=hold if free else hold*0+300; kk=np.where(west,kw,ke); a,t=s1,s2; tt=tie if free else tie*0+300; i=np.r_[I,a,t,a,t,ta,tb,ta,tb]; j=np.r_[J,a,t,t,a,ta,tb,tb,ta]; k=np.r_[K,w,w,-w,-w,tt,tt,-tt,-tt]; bb=b.copy(); np.add.at(bb,a,-w*kk); np.add.at(bb,t,w*kk); M=coo_matrix((np.r_[k,np.full(nn,1e-7)],(np.r_[i,np.arange(nn)],np.r_[j,np.arange(nn)])),(nn,nn)).tocsc(); return spsolve(M,bb)
    u0=solve(bu,0,0) if False else None
    best=None
    for sgn in(1,-1):
        for kw in(5,6,7,8):
            for ke in(3,4,5):
                u=solve(bu,sgn*kw,sgn*ke); gu=sum(gr[i]*u[TT[:,i]][:,None] for i in range(3))*tile[:,None]; er=((gu-H)**2).sum(1); E=(er*A)[c[:,2]<22].sum()/A[c[:,2]<22].sum()
                if best is None or E<best[0]: best=(E,sgn*kw,sgn*ke,u)
    E,kw,ke,u=best; v=solve(bv,0,0,False); gu=sum(gr[i]*u[TT[:,i]][:,None] for i in range(3))*tile[:,None]; gv=sum(gr[i]*v[TT[:,i]][:,None] for i in range(3))*tile[:,None]; lu,lv=np.linalg.norm(gu,axis=1),np.linalg.norm(gv,axis=1); an_=np.degrees(np.arccos(np.clip((gv*G).sum(1)/np.maximum(lv,1e-6),-1,1))); vis=c[:,2]>0
    pr=lambda x:np.percentile(x[vis],[2,10,50,90,98]).round(2).tolist(); print('repeats round the feet',kw,ke,'scale across',pr(1/np.maximum(lu,1e-3)),'along',pr(1/np.maximum(lv,1e-3)),'off growth (deg)',pr(an_)); print('mirrored',(((np.cross(gu,gv)*fn).sum(1))<0)[vis].sum(),'of',vis.sum())
    ao=np.ones(len(V))
    for r,w in((1.5,.35),(3.5,.4),(7,.25)): ao-=w*np.clip(1-B(V+N*r)/r,0,1)*1.15
    lowz=np.clip((V[:,2]+.6)/2.2,0,1); col=np.clip(ao,.30,1)*(.72+.28*lowz)            # soft shade in the forks and where a root meets the ground
    np.savez(O+'_skin.npz',v=V,n=N,t=T,c=col,uv=np.stack([u[TT],v[TT]],-1)); json.dump([p.tolist() for p,i in strands()],open(O+'_strands.json','w'))
def strands():
    """the 8 thin strands under the arch: now they leave the bark in a soft bend, hug it and hang down tapering (old ones were straight sticks)"""
    B=Body(); out=[]; rnd=random.Random(5); P,_=old_trunk()
    for i in range(9):
        if i==4: continue
        t=.12+.76*i/8; x=-78+156*t; sg=1 if i%2 else -1; j=int(np.argmin(np.abs(B.tp[:,0]-x))); c=B.tp[j]; r=B.tr[j]; L=rnd.uniform(6,13); pts=[]
        for a in(38,20,0,-22,-40): d=np.array([0,sg*math.cos(math.radians(a)),math.sin(math.radians(a))]); p=c+d*r+np.array([(38-a)*.03*(1 if i%3 else -1),0,0]); p=B.snap(p[None],8,2)[0]; n=B.grad(p[None])[0]; pts.append(p+n*(-.25 if a==38 else .08))
        e=pts[-1]
        for k,q in enumerate((.35,.7,1)): pts.append(e+np.array([.35*math.sin(i+k*2),-sg*.25*k,-L*q]))
        out.append((np.array(pts),i))
    return out
def build(old_too=False):
    """Blender objects: {name: object}. Bark of the young trees comes unchanged from env.py"""
    import bpy; sys.path.insert(0,W); import env; from env import Kit; M=env.mats2() if hasattr(env,'mats2') else env.materials(); env.TILE.update(rope=4,cloth=8,cloth2=8,trimcloth=8)
    for im in bpy.data.images:
        if im.filepath.replace('\\','/').split('/')[-1].startswith('bark_'): im.filepath=W+'/hd/'+im.filepath.replace('\\','/').split('/')[-1]; im.reload()
    keep=Kit.tube
    def tube(s,mat,pts,rad,seg=10,*a,**k):
        if len(pts)==31 or (len(pts)==13 and seg==10) or (mat=='bark' and len(pts)==3 and seg==5): return
        return keep(s,mat,pts,rad,seg,*a,**k)
    Kit.tube=tube; random.seed(sum(map(ord,'landmark'))); k=env.landmark(); Kit.tube=keep; rest=Kit('elder_trees'); rest.m={'bark':k.m['bark']}
    st=Kit('elder_strands')
    for p in json.load(open(O+'_strands.json')): n=len(p); st.tube('bark',[tuple(q) for q in p],[max(.05,.36*(1-j/(n-1))**.8) if j>1 else .22+.07*j for j in range(n)],5,.85,False)
    R={}
    for o in rest.build(M,None,75)+st.build(M,None,75): R[o.name.split('__')[0]]=o
    d=np.load(O+'_skin.npz'); V,N,T,uv,col=d['v'],d['n'],d['t'],d['uv'],d['c']; c=V[T].mean(1)
    for name,m in(('elder_west',c[:,0]<-50),('elder_arch',(c[:,0]>=-50)&(c[:,0]<=54)),('elder_east',c[:,0]>54)):
        t=T[m]; u,inv=np.unique(t,return_inverse=True); me=bpy.data.meshes.new(name+'__bark'); me.from_pydata(V[u].tolist(),[],inv.reshape(-1,3).tolist()); l=me.uv_layers.new(name='UV'); w=uv[m].reshape(-1,2); w=w-np.floor(w.mean(0)); l.data.foreach_set('uv',w.astype('f').ravel())
        a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); k4=np.repeat(col[t].reshape(-1,1),4,1); k4[:,3]=1; a.data.foreach_set('color',k4.astype('f').ravel()); me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.normals_split_custom_set_from_vertices(N[u].tolist()); me.materials.append(M['bark']); o=bpy.data.objects.new(me.name,me); bpy.context.scene.collection.objects.link(o); R[name]=o
    return R,M,k
def cmd_export():
    import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); R,M,_=build(); pos={}; tot=0
    for n,o in R.items():
        v=np.array([o.matrix_world@x.co for x in o.data.vertices]); lo,hi=v.min(0),v.max(0); c=(lo+hi)/2; tr=sum(len(p.vertices)-2 for p in o.data.polygons); tot+=tr
        pos[n]=dict(center=[round(float(x),3) for x in (c[0],c[2],-c[1])],size=[round(float(x),3) for x in ((hi-lo)[0],(hi-lo)[2],(hi-lo)[1])],tris=tr); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.export_scene.gltf(filepath=O+n+'.glb',use_selection=True,export_image_format='NONE',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False)
    json.dump(pos,open(O+'pos.json','w'),indent=1); print('TRI total',tot,{k:v['tris'] for k,v in pos.items()})
def cmd_collision():
    """simple invisible blocks (roots) and cylinders (trunk) that follow the new skin; Roblox space, relative to (0,300,24070)"""
    B=Body(); rb=lambda p:[round(float(p[0]),2),round(float(p[2]),2),round(float(-p[1]),2)]; out=[]
    def thin(P,tol):
        def go(a,b):
            if b-a<2: return [a]
            d=P[b]-P[a]; t=np.clip(((P[a:b+1]-P[a])@d)/max(d@d,1e-9),0,1); e=np.linalg.norm(P[a:b+1]-P[a]-t[:,None]*d,axis=1); k=int(e.argmax()); return [a] if e[k]<tol else go(a,a+k)+go(a+k,b)
        return go(0,len(P)-1)+[len(P)-1]
    def top(p):
        z=np.arange(-3,24,.25); X=np.c_[np.full(len(z),p[0]),np.full(len(z),p[1]),z]; ins=np.where(B(X)<0)[0]; j=ins[z[ins]<=p[2]+7] if len(ins) else ins; return z[j].max() if len(j) else -3
    for n,q in enumerate(B.roots):
        T,_=B.trunk(q['p']); ok_=(T>-3.5)&(q['p'][:,2]<8.4)&(q['g']>.45); a=int(np.argmax(ok_)) if ok_.any() else 0; P=q['p'][a:].copy(); r=q['r'][a:]; P[:,2]=[min(top(p),p[2]+k*1.25) for p,k in zip(P,r)]; m=P[:,2]>.45
        if m.sum()<4: continue
        e=np.where(m)[0].max()+1; P,r=P[:e],r[:e]; P[:,2]=np.convolve(np.pad(P[:,2],3,mode='edge'),np.ones(7)/7,'valid'); K=thin(P,.75)
        for u,v in zip(K[:-1],K[1:]):
            w=float(r[u:v+1].mean())*1.95; h=max(P[u,2],P[v,2])+1.5; out.append(dict(k='B',a=rb(P[u]-[0,0,.12]),b=rb(P[v]-[0,0,.12]),w=round(w,2),h=round(h,2),n=f"{q['w']}{n}"))
    m=(B.tp[:,2]>-5); P=B.tp[m]; r=B.tr[m]
    K=thin(P,.8)
    for u,v in zip(K[:-1],K[1:]): out.append(dict(k='C',a=rb(P[u]),b=rb(P[v]),r=round(float(r[u:v+1].mean())*.97,2),n='T'))
    d=np.load(O+'_skin.npz'); t3=d['t']; Vs=np.vstack([d['v'][t3].mean(1),(d['v'][t3]*np.array([.6,.2,.2])[None,:,None]).sum(1),(d['v'][t3]*np.array([.2,.6,.2])[None,:,None]).sum(1)]); Vs=Vs[(Vs[:,2]>.3)&(Vs[:,2]<6.5)]
    def dist(c,X):
        a,b=[np.array([q[0],-q[2],q[1]]) for q in (c['a'],c['b'])]; t=b-a; L=np.linalg.norm(t); t/=L; x=X-(a+b)/2
        if c['k']=='B': s_=np.cross(t,[0,0,1.]); s_/=np.linalg.norm(s_); u=np.cross(s_,t); y=x@u; Q=np.stack([np.abs(x@s_)-c['w']/2,np.abs(x@t)-L/2-.4,np.abs(y+c['h']/2)-c['h']/2],1)
        else: al=x@t; Q=np.stack([np.linalg.norm(x-al[:,None]*t,axis=1)-c['r'],np.abs(al)-L/2-.4],1)
        return np.linalg.norm(np.maximum(Q,0),axis=1)+np.minimum(Q.max(1),0)
    near=np.min([dist(c,Vs) for c in out],0); N=B.grad(Vs); skip=np.zeros(len(Vs),bool)
    for _ in range(170):
        n2=np.where(skip,-1,near); i=int(n2.argmax())
        if n2[i]<LIMIT: break
        best=None
        for dep in(.9,1.3,1.8,2.4,3.0):
            h=N[i]*[1,1,0]; l=np.linalg.norm(h)
            if l<.15: continue
            p=Vs[i]-h/l*dep; zz=np.arange(-1,9,.4); v=B(np.c_[np.full(len(zz),p[0]),np.full(len(zz),p[1]),zz])
            for lim in(-.4,-.8,-1.2):                                   # upright cylinder through this spot, as far up and down as it stays in the wood
                k=int(np.abs(zz-Vs[i,2]).argmin())
                if v[k]>lim: continue
                a=b=k
                while a>0 and v[a-1]<=lim: a-=1
                while b<len(zz)-1 and v[b+1]<=lim: b+=1
                r=min(float((-v[a:b+1]).min())+.35,3.); c=dict(k='C',a=rb([p[0],p[1],zz[a]-.4]),b=rb([p[0],p[1],zz[b]+.1]),r=round(r,2),n='F')
                if b-a<1: continue
                gain=float(np.clip(near[loc:=np.linalg.norm(Vs-Vs[i],axis=1)<4]-LIMIT,0,None).sum()-np.clip(np.minimum(near[loc],dist(c,Vs[loc]))-LIMIT,0,None).sum())
                if best is None or gain>best[0]: best=(gain,c)
        if best is None: skip[np.linalg.norm(Vs-Vs[i],axis=1)<.6]=True; continue
        c=best[1]; nn_=np.minimum(near,dist(c,Vs))
        if nn_[i]>near[i]-.1: skip[np.linalg.norm(Vs-Vs[i],axis=1)<.4]=True; continue
        out.append(c); near=nn_
    print('fold fillers',sum(c['n']=='F' for c in out),'still open',np.percentile(near,[50,95,99,100]).round(2))
    json.dump(out,open(O+'collision.json','w'))
    # compare with the skin at body height
    d=np.load(O+'_skin.npz'); V=d['v'][d['t']].mean(1); V=V[(V[:,2]>.4)&(V[:,2]<6)]; near=np.full(len(V),99.); up=np.array([0,0,1.]); G=[]
    g=np.stack(np.meshgrid(np.arange(-125,125,.8),np.arange(-56,56,.8),[1.,3.,5.],indexing='ij'),-1).reshape(-1,3); inside=np.zeros(len(g),bool)
    for c in out:
        a,b=[np.array([q[0],-q[2],q[1]]) for q in (c['a'],c['b'])]; t=b-a; L=np.linalg.norm(t); t/=L
        for X,kind in((V,0),(g,1)):
            x=X-(a+b)/2
            if c['k']=='C': al=x@t; D=np.maximum(np.linalg.norm(x-al[:,None]*t,axis=1)-c['r'],np.abs(al)-L/2-.4)
            else: s_=np.cross(t,up); s_/=np.linalg.norm(s_); u=np.cross(s_,t); y=x@u; D=np.maximum.reduce([np.abs(x@s_)-c['w']/2,np.abs(x@t)-L/2-.4,y,-y-c['h']])
            if kind:
                hit=D<0; inside|=hit; w_=B(g[hit]).max() if hit.any() else 0
                if w_>1.4: print('  sticks out',round(w_,1),c)
            else: near=np.minimum(near,D)
    o=B(g[inside]); print('parts',len(out),'blocks',sum(c['k']=='B' for c in out),'| skin to collision (studs, + = skin stands outside it): 5/50/95/99 %',np.percentile(near,[5,50,95,99]).round(2),'| collision outside the skin: 95/99/max',np.percentile(o,[95,99,100]).round(2))
    q=np.where(near>1.6)[0]; print('worst',np.c_[V[q],near[q]][::max(1,len(q)//12)].round(1).tolist())
    L=['-- Big root arch, new collision (root2.py). Parent = Workspace.KuraiRegions.Leaf.Collision; origin = (0,300,24070).','local O=Vector3.new(0,300,24070)','local D={']+['{%s},'%','.join([f'"{c["k"]}"',*map(str,c['a']),*map(str,c['b']),*(map(str,(c['w'],c['h'])) if c['k']=='B' else (str(c['r']),'0'))]) for c in out]+['}',
     'return function(parent) local m=Instance.new("Model") m.Name="ElderCol2" for _,d in D do local a,b=O+Vector3.new(d[2],d[3],d[4]),O+Vector3.new(d[5],d[6],d[7]) local L=(b-a).Magnitude+.8 local p=Instance.new("Part") p.Name="ElderCol" p.Anchored=true p.Transparency=1 p.CanCollide=true p.CanQuery=true p.CanTouch=false p.CastShadow=false local cf=CFrame.lookAt((a+b)/2,b) if d[1]=="B" then p.Size=Vector3.new(d[8],d[9],L) p.CFrame=cf*CFrame.new(0,-d[9]/2,0) else p.Shape=Enum.PartType.Cylinder p.Size=Vector3.new(L,d[8]*2,d[8]*2) p.CFrame=cf*CFrame.Angles(0,math.pi/2,0) end p.Parent=m end m.Parent=parent return m end']
    open(O+'collision.luau','w').write('\n'.join(L))
# ---------------------------------------------------------------- dispatch
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
    if a and a[0]=='field': cmd_field()
    elif a and a[0]=='thin': cmd_thin(int(a[1]) if len(a)>1 else 8400)
    elif a and a[0]=='bark': cmd_bark()
    elif a and a[0]=='export': cmd_export()
    elif a and a[0]=='collision': cmd_collision()
