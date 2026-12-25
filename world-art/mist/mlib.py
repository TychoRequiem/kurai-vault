"""Mesh kit helpers (Blender 5.3). Units = studs, z up, building fronts face -Y."""
import bpy, math, random, os
from mathutils import Vector as V, Matrix
W=os.path.dirname(os.path.abspath(__file__))
TILE=dict(plaster=22,timber=8,trim=8,tile=9,stone=16,cliff=44,bark=16,iron=8,pane=8,leaf=1,cobble=10,dirt=16,foil=8)
random.seed(1); U=random.uniform
class Kit:
    def __init__(s,name): s.name=name; s.m={}
    def leafq(s,pts,uv,col,nor): s.m.setdefault('leaf',[]).append(([V(p) for p in pts],uv,col,[V(n).normalized() for n in nor]))
    def poly(s,mat,pts,uv,col=1.0):
        """pts: list of Vector, uv: list, col: float or list"""
        s.m.setdefault(mat,[]).append(([V(p) for p in pts],uv,col if isinstance(col,(list,tuple)) else [col]*len(pts)))
    def quad(s,mat,pts,col=1.0,grain=None,off=None):
        p=[V(q) for q in pts]; n=(p[1]-p[0]).cross(p[-1]-p[0]); n=n if n.length>1e-9 else (p[2]-p[1]).cross(p[0]-p[1]); n.normalize()
        g=V(grain) if grain else V((0,0,1)); g=g-n*g.dot(n)
        if g.length<.05: g=V((0,1,0))-n*n.y
        if g.length<.05: g=V((1,0,0))-n*n.x   # face looks along Y: avoid a zero direction (black face)
        g.normalize(); u=g.cross(n); t=TILE[mat]; o=off or (0,0)
        s.poly(mat,p,[(q.dot(u)/t+o[0],q.dot(g)/t+o[1]) for q in p],col)
    def box(s,mat,c,d,rot=None,bev=0,col=1.0,grain=None,skip=''):
        """centre c, size d, rot = Matrix 3x3 or (rx,ry,rz) degrees; grain runs along the longest side"""
        c=V(c); h=V(d)/2; R=Matrix.Identity(3) if rot is None else rot if isinstance(rot,Matrix) else (Matrix.Rotation(math.radians(rot[2]),3,'Z')@Matrix.Rotation(math.radians(rot[1]),3,'Y')@Matrix.Rotation(math.radians(rot[0]),3,'X'))
        ax=max(range(3),key=lambda i:h[i]); g=V((0,0,0)); g[ax]=1
        if grain: g=V(grain)
        off=(random.random(),random.random()) if mat in('timber','trim') else (0,0); w=lambda q:c+R@V(q); G=R@g
        names=[('x','X'),('y','Y'),('z','Z')]
        def face(pts): s.quad(mat,[w(q) for q in pts],col,G,off)
        b=min(bev,min(h)*.6)
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3
            for sg in(-1,1):
                if names[i][sg>0] in skip: continue
                P=[]
                for a,e in((-1,-1),(1,-1),(1,1),(-1,1)):
                    q=[0,0,0]; q[i]=sg*h[i]; q[j]=a*(h[j]-b); q[k]=e*(h[k]-b); P.append(q)
                face(P if sg>0 else P[::-1])
        if b>0:
            for i in range(3):
                j,k=(i+1)%3,(i+2)%3
                for a in(-1,1):
                    for e in(-1,1):
                        P=[]
                        for t,jj,kk in((-1,a*h[j],e*(h[k]-b)),(1,a*h[j],e*(h[k]-b)),(1,a*(h[j]-b),e*h[k]),(-1,a*(h[j]-b),e*h[k])):
                            q=[0,0,0]; q[i]=t*(h[i]-b); q[j]=jj; q[k]=kk; P.append(q)
                        n=(V(P[1])-V(P[0])).cross(V(P[3])-V(P[0])); o=V((0,0,0)); o[j]=a; o[k]=e
                        face(P if n.dot(o)>0 else P[::-1])
            for a in(-1,1):
                for e in(-1,1):
                    for f in(-1,1):
                        P=[(a*h[0],e*(h[1]-b),f*(h[2]-b)),(a*(h[0]-b),e*h[1],f*(h[2]-b)),(a*(h[0]-b),e*(h[1]-b),f*h[2])]
                        face(P if a*e*f>0 else P[::-1])
    def beam(s,mat,p0,p1,w,h=None,bev=.06,col=1.0):
        p0,p1=V(p0),V(p1); d=p1-p0; L=d.length; z=d/L; up=V((0,0,1)) if abs(z.z)<.95 else V((0,1,0)); x=up.cross(z).normalized(); y=z.cross(x)
        s.box(mat,(p0+p1)/2,(w,h or w,L),Matrix((x,y,z)).transposed(),bev,col)
    def tube(s,mat,pts,rad,seg=10,col=1.0,caps=True,urep=None):
        """swept tube; rad = float or list; smooth by angle later"""
        pts=[V(p) for p in pts]; n=len(pts); R=rad if isinstance(rad,(list,tuple)) else [rad]*n; C=col if isinstance(col,(list,tuple)) else [col]*n; t=TILE[mat]
        T=[(pts[min(i+1,n-1)]-pts[max(i-1,0)]).normalized() for i in range(n)]; x=V((1,0,0)) if abs(T[0].x)<.8 else V((0,1,0)); rings=[]; L=0; Ls=[]
        ur=urep or max(1,round(2*math.pi*max(r(0) if callable(r) else r for r in R)/t))
        for i in range(n):
            x=(x-T[i]*x.dot(T[i])).normalized(); y=T[i].cross(x); rings.append([pts[i]+(x*math.cos(a)+y*math.sin(a))*(R[i](a) if callable(R[i]) else R[i]) for a in[2*math.pi*k/seg for k in range(seg)]]); Ls.append(L); L+=(pts[min(i+1,n-1)]-pts[i]).length
        for i in range(n-1):
            for k in range(seg):
                k2=(k+1)%seg; s.poly(mat,[rings[i][k],rings[i][k2],rings[i+1][k2],rings[i+1][k]],[(k/seg*ur,Ls[i]/t),((k+1)/seg*ur,Ls[i]/t),((k+1)/seg*ur,Ls[i+1]/t),(k/seg*ur,Ls[i+1]/t)],[C[i],C[i],C[i+1],C[i+1]])
        if caps:
            for r,rev,ci in((rings[0],True,0),(rings[-1],False,-1)):
                q=r[::-1] if rev else r; c=sum(q,V())/seg
                for k in range(seg): a,b=q[k],q[(k+1)%seg]; s.poly(mat,[c,a,b],[(0,0),((a-c).x/t,(a-c).length/t),((b-c).x/t,(b-c).length/t)],C[ci])
    def ring(s,mat,prof,seg=24,c=(0,0),urep=None,cols=None,a0=0,a1=2*math.pi):
        """revolve profile [(r,z),...] bottom to top around c, outside visible"""
        t=TILE[mat]; mr=max(r for r,z in prof); ur=urep or max(1,round((a1-a0)*mr/t)); v=[0]
        for i in range(1,len(prof)): v.append(v[-1]+math.hypot(prof[i][0]-prof[i-1][0],prof[i][1]-prof[i-1][1]))
        cols=cols or [1]*len(prof); P=lambda i,k:V((c[0]+prof[i][0]*math.cos(a0+(a1-a0)*k/seg),c[1]+prof[i][0]*math.sin(a0+(a1-a0)*k/seg),prof[i][1]))
        for i in range(len(prof)-1):
            for k in range(seg):
                q=[P(i,k),P(i,k+1),P(i+1,k+1),P(i+1,k)]; uv=[(k/seg*ur,v[i]/t),((k+1)/seg*ur,v[i]/t),((k+1)/seg*ur,v[i+1]/t),(k/seg*ur,v[i+1]/t)]; cc=[cols[i],cols[i],cols[i+1],cols[i+1]]
                if prof[i+1][0]<1e-3: q,uv,cc=q[:3],uv[:3],cc[:3]
                if prof[i][0]<1e-3: q,uv,cc=[q[0],q[2],q[3]],[uv[0],uv[2],uv[3]],[cc[0],cc[2],cc[3]]
                s.poly(mat,q,uv,cc)
    # ---- architecture
    def wall(s,mat,p,ang,w,z0,h,holes=(),t=.7,back=True,base=1,top=1):
        """wall from p along angle ang (deg), outside = right-hand side of the direction (front wall: ang 0 -> faces -Y). holes (u0,u1,z0,z1)"""
        a=math.radians(ang); d=V((math.cos(a),math.sin(a),0)); n=V((math.sin(a),-math.cos(a),0)); p=V((p[0],p[1],0))
        us=sorted({0,w,*[x for o in holes for x in o[:2]]}); zs=sorted({z0,z0+h,*([z0+1.8] if base else []),*([z0+h-1.6] if top else []),*[x for o in holes for x in o[2:4]]})
        us=[u for i,u in enumerate(us) if i==0 or u-us[i-1]>1e-4]; T=TILE[mat]
        def shade(z): return (.72 if base and z<=z0+.01 else .70 if top and z>=z0+h-.01 else 1.0)
        for i in range(len(us)-1):
            for k in range(len(zs)-1):
                um,zm=(us[i]+us[i+1])/2,(zs[k]+zs[k+1])/2
                if any(o[0]<um<o[1] and o[2]<zm<o[3] for o in holes): continue
                c=[(us[i],zs[k]),(us[i+1],zs[k]),(us[i+1],zs[k+1]),(us[i],zs[k+1])]; uv=[((u+p.x+p.y)/T,z/T) for u,z in c]; cc=[shade(z) for u,z in c]
                s.poly(mat,[p+d*u+V((0,0,z)) for u,z in c],uv,cc)
                if back: s.poly(mat,[p+d*u-n*t+V((0,0,z)) for u,z in c][::-1],uv[::-1],[x*.8 for x in cc[::-1]])
        for o in holes:
            A=[(o[0],o[2]),(o[1],o[2]),(o[1],o[3]),(o[0],o[3])]
            for i in range(4):
                (u0,z_0),(u1,z_1)=A[i],A[(i+1)%4]
                if z_0==z_1==z0: continue
                q=[p+d*u0+V((0,0,z_0)),p+d*u0-n*t+V((0,0,z_0)),p+d*u1-n*t+V((0,0,z_1)),p+d*u1+V((0,0,z_1))]; s.quad(mat,q[::-1],.75)
        return p,d,n
    def window(s,p,d,n,u,z,w,h,pane='pane',shut=False,sill=True,bars=2,cross=1):
        """framed window centred at u, bottom z"""
        a=math.atan2(d.y,d.x); R=Matrix.Rotation(a,3,'Z'); C=lambda x,o,zz:p+d*(u+x)+n*o+V((0,0,zz)); f=.42
        for sx in(-1,1): s.box('timber',C(sx*(w/2+f/2-.05),.08,z+h/2),(f,.5,h+.1),R,.05)
        s.box('timber',C(0,.12,z+h+f/2-.02),(w+2*f+.5,.62,f),R,.06)
        if sill: s.box('timber',C(0,.22,z-.17),(w+2*f+.7,.9,.34),R,.06)
        q=[C(-w/2,-.28,z),C(w/2,-.28,z),C(w/2,-.28,z+h),C(-w/2,-.28,z+h)]; s.quad(pane,q,[.95,.95,.6,.6])
        for i in range(bars): s.box('timber',C(-w/2+w*(i+1)/(bars+1),-.13,z+h/2),(.17,.2,h),R)
        for i in range(cross): s.box('timber',C(0,-.13,z+h*(i+1)/(cross+1)),(w,.18,.17),R)
        if shut:
            for sx in(-1,1):
                x=sx*(w/2+f+w*.26); s.box('trim',C(x,.2,z+h/2),(w*.5,.18,h+.1),R,.03,grain=(0,0,1))
                for q in(.18,.82): s.box('trim',C(x,.33,z+h*q),(w*.46,.12,.32),R,.03,col=.85)
    def door(s,p,d,n,u,z,w=5,h=8,kind='slide',step=True):
        a=math.atan2(d.y,d.x); R=Matrix.Rotation(a,3,'Z'); C=lambda x,o,zz:p+d*(u+x)+n*o+V((0,0,zz))
        for sx in(-1,1): s.box('timber',C(sx*(w/2+.28),.1,z+h/2),(.6,.8,h),R,.07)
        s.box('timber',C(0,.16,z+h+.32),(w+1.9,.95,.65),R,.08)
        if kind=='slide':
            for i,sx in enumerate((-1,1)):
                x=sx*w/4; o=-.32-.16*i; s.box('pane2',C(x,o,z+h*.63),(w/2-.1,.06,h*.72),R) if False else None
                q=[C(x-w/4,o,z+h*.3),C(x+w/4,o,z+h*.3),C(x+w/4,o,z+h),C(x-w/4,o,z+h)]; s.quad('paper',q,[1,1,.65,.65])
                s.box('timber',C(x,o+.04,z+h*.15),(w/2,.16,h*.3),R,0,grain=(0,0,1))
                for k in(-1,1): s.box('timber',C(x+k*(w/4-.13),o+.1,z+h/2),(.26,.2,h),R)
                for k in range(1,3): s.box('timber',C(x-w/4+w/2*k/3,o+.07,z+h*.65),(.1,.12,h*.7),R)
                for k in range(0,5): s.box('timber',C(x,o+.07,z+h*(.3+.17*k)),(w/2,.12,.12),R)
        elif kind=='plank':
            s.box('trim',C(0,-.3,z+h/2),(w,.22,h),R,0,grain=(0,0,1))
            for q in(.17,.5,.83): s.box('timber',C(0,-.13,z+h*q),(w-.1,.16,.5),R,.03)
            s.box('iron',C(w*.34,.02,z+h*.47),(.22,.22,.7),R,.05)
        if step: s.box('stone',C(0,1.0,.28),(w+2.4,2.4,.56),R,.12)
    def slope(s,pe,pr,d,w,flare=.5,thick=.45,caps=True,over=0,cap_r=.3):
        """one roof plane: eave start pe -> ridge start pr (Vectors), running along unit d for w; tiles up-slope"""
        pe,pr,d=V(pe),V(pr),V(d); up=pr-pe; L=up.length; n=d.cross(up).normalized(); pr_=[(0,0),(.22,-flare),(.55,-flare*.8),(1,0)]; T=TILE['tile']
        P=[pe+up*t+n*f for t,f in pr_]; l=0; Ls=[0]
        for i in range(3): l+=(P[i+1]-P[i]).length; Ls.append(l)
        N=max(1,round(w/T*8)); ur=N/8; u0=random.randrange(8)/8; v0=random.random(); cs=[.95,1,1,.86]
        for i in range(3): s.poly('tile',[P[i],P[i]+d*w,P[i+1]+d*w,P[i+1]],[(u0,v0+Ls[i]/T),(u0+ur,v0+Ls[i]/T),(u0+ur,v0+Ls[i+1]/T),(u0,v0+Ls[i+1]/T)],[cs[i],cs[i],cs[i+1],cs[i+1]])
        for i in range(3): s.quad('timber',[P[i]-n*thick,P[i+1]-n*thick,P[i+1]-n*thick+d*w,P[i]-n*thick+d*w],.55,grain=up)
        e=up.normalized(); s.quad('timber',[P[0]-n*thick,P[0]-n*thick+d*w,P[0]+d*w,P[0]],.8,grain=d)
        if caps:
            for k in range(N): s.disc('tile',P[0]+d*(w*(k+.5)/N)-e*.08+n*.04,-e,cap_r*w/N/1.05,.34,6)
        # barge boards
        for q,o in((pe-d*.1,-1),(pe+d*(w+.1),1)):
            for i in range(3): a=q+up*pr_[i][0]+n*(pr_[i][1]-.2); b=q+up*pr_[i+1][0]+n*(pr_[i+1][1]-.2); s.beam('timber',a-e*.05,b+e*.05,.28,.95,.05)
    def disc(s,mat,c,ax,r,h,seg=8,col=1.0):
        c,ax=V(c),V(ax).normalized(); s.tube(mat,[c-ax*h/2,c+ax*h/2],r,seg,col,True,1)
    def ridge(s,p0,p1,r=.42):
        p0,p1=V(p0),V(p1); d=(p1-p0).normalized(); s.beam('tile',p0,p1,1.3,.5,.08,.9); s.beam('tile',p0+V((0,0,.42)),p1+V((0,0,.42)),.95,.4,.08); s.tube('tile',[p0+V((0,0,.78))-d*.2,p1+V((0,0,.78))+d*.2],r,8,1,True,1)
        for p,sg in((p0,-1),(p1,1)): q=p+d*sg*.35; x=V((0,0,1)).cross(d); s.box('tile',q+V((0,0,.55)),(.4,1.7,1.7),Matrix((d,x,V((0,0,1)))).transposed(),.18,.85); s.disc('tile',q+V((0,0,.75))+d*sg*.25,d*sg,.5,.2,10)
    def gable(s,x0,x1,y0,y1,z,rise,eave=2.6,side=1.6,capmat='plaster',mat_ridge=True):
        """gabled roof, ridge along X"""
        ym=(y0+y1)/2; hs=(y1-y0)/2; k=rise/hs; dz=eave*k; X0,X1=x0-side,x1+side; ov=.95
        s.slope((X0,y0-eave,z-dz+ov),(X0,ym,z+rise+ov),(1,0,0),X1-X0); s.slope((X1,y1+eave,z-dz+ov),(X1,ym,z+rise+ov),(-1,0,0),X1-X0)
        s.ridge((X0,ym,z+rise+ov+.1),(X1,ym,z+rise+ov+.1))
        for x,o in((x0,-1),(x1,1)):
            T=TILE['plaster']; q=[(x,y0,z),(x,y1,z),(x,ym,z+rise)] if o>0 else [(x,y1,z),(x,y0,z),(x,ym,z+rise)]; s.poly('plaster',q,[(p[1]/T,p[2]/T) for p in q],[1,1,.75])
            s.beam('timber',(x+o*.12,y0,z+.1),(x+o*.12,y1,z+.1),.5,.6); s.beam('timber',(x+o*.12,ym,z),(x+o*.12,ym,z+rise-.3),.5,.5)
        N=int((x1-x0)//2.4)
        for i in range(N+1):
            x=x0+(x1-x0)*i/N
            for y,o in((y0,-1),(y1,1)): s.beam('timber',(x,y,z-.35),(x,y+o*(eave-.5),z-.35-(eave-.5)*k),.34,.42,0,.7)
    def cone(s,c,z,R,r,rise,flare=.9,seg=20,eave=True,z_in=None):
        """conical tiled roof ring from radius R (eave) to r (top)"""
        rs=seg and max(8,round(2*math.pi*R*.75/9*8)); pf=[(R,z),(R+(r-R)*.25,z+rise*.25-flare*.35),(R+(r-R)*.6,z+rise*.6-flare*.3),(r,z+rise)]
        s.ring('tile',pf,seg*2 if R>9 else seg,c,rs/8,[.95,1,1,.8])
        s.ring('timber',[(r*.9,z-.1),(R,z-.45),(R,z)],seg*2 if R>9 else seg,c,None,[.45,.7,.85])
        if eave:
            for k in range(rs): a=2*math.pi*(k+.5)/rs; s.disc('tile',(c[0]+R*math.cos(a),c[1]+R*math.sin(a),z+.05),(math.cos(a),math.sin(a),-.15),.34*R*.78/(R*.75),.34,6)
        for k in range(8): a=2*math.pi*(k+.5)/8; q=[V((c[0]+x*math.cos(a),c[1]+x*math.sin(a),y+.16)) for x,y in pf]; s.tube('tile',q,.26,6,.9,True,1)
    def posts(s,pts,z0,z1,w=.7):
        for x,y in pts: s.beam('timber',(x,y,z0),(x,y,z1),w,w,.09)
    def rail(s,p0,p1,z,h=3,step=1.4,mat='timber'):
        p0,p1=V((*p0,z)),V((*p1,z)); L=(p1-p0).length; s.beam(mat,p0+V((0,0,h)),p1+V((0,0,h)),.34,.3); s.beam(mat,p0+V((0,0,.5)),p1+V((0,0,.5)),.24,.24,0)
        N=max(1,round(L/step))
        for i in range(N+1): q=p0+(p1-p0)*i/N; big=i%4==0 or i==N; s.beam(mat,q,q+V((0,0,h+(.35 if big else 0))),.36 if big else .16,None,.05 if big else 0)
    # ---- output
    def build(s,mats,coll=None,smooth=38):
        import bmesh; out=[]
        for mat,ps in s.m.items():
            bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UV'); cl=bm.loops.layers.float_color.new('Col')
            nn=[]
            for pts,uv,col,*nr in ps:
                try: f=bm.faces.new([bm.verts.new(p) for p in pts])
                except ValueError: continue
                if nr: nn+=nr[0]
                for l,u,c in zip(f.loops,uv,col): l[uvl].uv=u; l[cl]=(c,c,c,1)
            if not nn: bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005); bmesh.ops.dissolve_degenerate(bm,dist=1e-4,edges=bm.edges)
            me=bpy.data.meshes.new(f'{s.name}__{mat}'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[mat!='leafcore']*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(smooth))
            if nn: me.normals_split_custom_set(nn)
            me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0
            me.materials.append(mats[mat]); o=bpy.data.objects.new(me.name,me); (coll or bpy.context.scene.collection).objects.link(o); out.append(o)
        return out
def materials():
    M={}
    src=dict(timber='timber',trim='timber',tile='tile',plaster='plaster',stone='stone',cliff='cliff',crag='crag',bark='bark',cobble='cobble',dirt='dirt',leaf='leaf',patch='patch',strip='strip',AtlasA='atlasa',AtlasB='atlasb')
    for m,t in src.items():
        k=bpy.data.materials.new('M_'+m); k.use_nodes=True; nt=k.node_tree; bs=nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=.85; M[m]=k
        def tx(f,cs): n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f'{W}/tex/{t}_{f}.png',check_existing=True); n.image.colorspace_settings.name=cs; return n
        c=tx('color','sRGB'); nt.links.new(c.outputs[0],bs.inputs['Base Color'])
        if t in('leaf','patch','strip'): nt.links.new(c.outputs[1],bs.inputs['Alpha']); continue
        nt.links.new(tx('roughness','Non-Color').outputs[0],bs.inputs['Roughness']); nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tx('normal','Non-Color').outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],bs.inputs['Normal'])
    for m,c,r,mt in(('iron',(.17,.18,.20),.45,.7),('pane',(.035,.05,.07),.25,0),('paper',(.78,.62,.38),.8,0),('foil',(.45,.42,.36),.5,.4),('leafcore',(.05,.09,.03),.9,0),('bronze',(.32,.2,.08),.4,.8),('dark',(.004,.004,.006),1,0)):
        k=bpy.data.materials.new('M_'+m); k.use_nodes=True; bs=k.node_tree.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value=(*c,1); bs.inputs['Roughness'].default_value=r; bs.inputs['Metallic'].default_value=mt; M[m]=k
    TILE.update(paper=8); return M
TILE.update(patch=1,strip=1,paper=8,leafcore=8,bronze=8,dark=8)
def export(objs,path,images=True):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]
    bpy.ops.export_scene.gltf(filepath=path,use_selection=True,export_image_format='AUTO' if images else 'NONE',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False)
    print('EXPORT',path,os.path.getsize(path)//1024,'KB')
def tris(objs): return {o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in objs}
def preview(path,cam,look,lens=30,res=(1500,900),tint=None):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); c.lens=lens; c.clip_end=5000; o.location=cam; o.rotation_euler=(V(look)-V(cam)).to_track_quat('-Z','Y').to_euler(); sc.camera=o
    if not sc.world or not sc.world.get('k'):
        w=bpy.data.worlds.new('w'); w['k']=1; sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.55,.75,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
        l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); l.data.energy=3.5; l.data.angle=.02; l.data.color=(1,.93,.82); l.rotation_euler=(math.radians(50),0,math.radians(-35)); sc.collection.objects.link(l)
    sc.render.engine='BLENDER_EEVEE'; sc.render.resolution_x,sc.render.resolution_y=res; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='JPEG'; sc.render.filepath=path; bpy.ops.render.render(write_still=True)

