"""Lighter bamboo canes from the same recipe (wild.py bamboo): same places, heights, leans, colours; joints in a tiling strip, near-ground joints as real rings.
gentle_blender: bamboo_light.py <log> -- bamboo_a[,bamboo_b,bamboo_c]   -> light/<name>_L1.glb (strip only), <name>_L3.glb (3 real joints per cane)"""
import sys, os, json
D=os.path.dirname(os.path.abspath(__file__)); L_=os.path.dirname(D); sys.path.insert(0,L_)
from wild import *
import wild as WM
class Rec(Kit):
    def __init__(s,n): super().__init__(n); s.t=[]
    def tube(s,mat,pts,rad,seg=10,col=1.0,caps=True,urep=None): s.t.append((pts,rad,col))
WM.Kit=Rec; P=json.load(open(L_+'/pos_wild.json')); T=[0,1/11+.006,2/11+.006,.36,.55,.75,.92,1]; B=.875
bpy.ops.wm.read_factory_settings(use_empty=True)
mt=bpy.data.materials.new('M_cane')
def ringpts(p,x,y,r,n): return [p+(x*math.cos(2*math.pi*k/n)+y*math.sin(2*math.pi*k/n))*r for k in range(n)]
def build(name,joints):
    src=WM.ALL_[name](); k=Kit(name); RID=[]
    for pts,rad,col in src.t:
        if len(pts)==3:   # twig: one spike instead of two tubes
            p0,p1=pts[0],pts[2]; z=(p1-p0).normalized(); x=z.cross(V((0,0,1))).normalized(); y=z.cross(x); q=ringpts(p0,x,y,rad[0]*1.1,3); c=col/B
            for i in range(3): k.poly('cane',[q[i],q[(i+1)%3],p1],[(i/3,.42),((i+1)/3,.42),(i/3+.16,.58)],c)
            continue
        ts=[i/11+j*.006 for i in range(11) for j in range(3)]+[1]; tone=col[-1]
        def lerp(t,a):
            for i in range(len(ts)-1):
                if t<=ts[i+1]: f=(t-ts[i])/(ts[i+1]-ts[i]); return a[i]*(1-f)+a[i+1]*f
            return a[-1]
        plain=[rad[i] for i in range(0,33,3)]   # joint-free radius
        def R(t):
            if t>=.92: return rad[32]+(rad[33]-rad[32])*(t-.92)/.08
            f=t*11; i=min(10,int(f)); a=plain[i]; b=plain[min(10,i+1)]; return a+(b-a)*(f-i)
        C=[lerp(t,pts) for t in T]; x=V((1,0,0)); rings=[]
        for i,t in enumerate(T):
            z=(C[min(i+1,7)]-C[max(i-1,0)]).normalized(); x=(x-z*x.dot(z)).normalized(); rings.append(ringpts(C[i],x,z.cross(x),R(t),6))
        vc=[(tone*(.758 if i<2 else 1),tone) for i in range(7)]; v=lambda t:(t-.006)*11
        for i in range(7):
            for s in range(6):
                a,b=rings[i],rings[i+1]; s2=(s+1)%6
                if i==6: k.poly('cane',[a[s],a[s2],C[7]],[(s/6,v(T[6])),((s+1)/6,v(T[6])),((s+.5)/6,v(1))],[tone]*3)
                else: k.poly('cane',[a[s],a[s2],b[s2],b[s]],[(s/6,v(T[i])),((s+1)/6,v(T[i])),((s+1)/6,v(T[i+1])),(s/6,v(T[i+1]))],[vc[i][0]]*2+[vc[i][1]]*2)
        for j in range(1,joints+1):   # a real ridge round the cane, exactly where it was
            i=j*3; z=(pts[i+2]-pts[i]).normalized(); x=V((1,0,0)); x=(x-z*x.dot(z)).normalized(); y=z.cross(x)
            q=[ringpts(pts[i+o],x,y,rad[i+o],6) for o in range(3)]; c=[col[i+o]/B for o in range(3)]
            for o in range(2):
                for s in range(6): s2=(s+1)%6; k.poly('cane',[q[o][s],q[o][s2],q[o+1][s2],q[o+1][s]],[(s/6,j+(o-1)*.066),((s+1)/6,j+(o-1)*.066),((s+1)/6,j+o*.066),(s/6,j+o*.066)],[tone]*2+[tone*(.758 if j==1 and o==1 else 1)]*2); RID.append((q[o][s]+q[o][s2]+q[o+1][s2]+q[o+1][s])/4)
    c=bpy.data.collections.new(name+str(joints)); bpy.context.scene.collection.children.link(c); o=k.build({'cane':mt},c,38)[0]; o.name=o.data.name=f'{name}_L{joints or 1}'
    # ridges: normals like the plain cane side, the strip's normal map does the tilt (otherwise the slope counts twice)
    me=o.data; nn=[tuple(c.vector) for c in me.corner_normals]; kd=__import__('mathutils').kdtree.KDTree(max(1,len(RID))); [kd.insert(p,i) for i,p in enumerate(RID)]; kd.balance(); cnt=0
    for p in me.polygons:
        if RID and kd.find(p.center)[2]<.002:
            cnt+=1; i0=[me.vertices[i].co for i in p.vertices]; e=sorted(((i0[(i+1)%4]-i0[i]) for i in range(4)),key=lambda v:abs(v.normalized().z))[0].normalized(); q=p.normal; m=V((q.x,q.y,0)); m=(m-e*m.dot(e)).normalized()
            for l in p.loop_indices: nn[l]=tuple(m)
    me.normals_split_custom_set(nn); print('RIDGE',o.name,cnt,len(RID))
    # same bounding box as the old mesh, so Size, pivot and place stay the same
    ox,oy,oz,sx,sy,sz=P[name+'__cane']; tc=V((ox,-oz,oy)); ts_=V((sx,sz,sy)); vs=[w.co.copy() for w in o.data.vertices]; lo=V([min(p[i] for p in vs) for i in range(3)]); hi=V([max(p[i] for p in vs) for i in range(3)]); e=(lo+hi)/2; h=hi-lo
    print('BOX',o.name,'stretch',[round(ts_[i]/h[i],4) for i in range(3)],'shift',[round(tc[i]-e[i],3) for i in range(3)],'TRI',tris([o]))
    for w in o.data.vertices: w.co=V([tc[i]+(w.co[i]-e[i])*ts_[i]/h[i] for i in range(3)])
    export([o],f'{D}/{o.name}.glb',False)
WM.ALL_=dict(bamboo_a=bamboo_a,bamboo_b=bamboo_b,bamboo_c=bamboo_c)
for n in sys.argv[sys.argv.index('--')+1].split(','):
    build(n,3)