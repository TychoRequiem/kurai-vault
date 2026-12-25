"""Pieces of 1 Skipping Stone (pebble) and 3 Wire Snap (weight, coil round an R6 arm). Studs, z up. Writes roblox/<move>/tri/*.tri and one picture. 7 Thunder Step uses the game's own bolt and arc meshes."""
import bpy,bmesh,math,random,os
import numpy as np
from mathutils import Vector,Matrix,noise
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(os.path.dirname(HERE),"roblox")
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; TAU=2*math.pi
def mesh(b,name,smooth=None):
    bmesh.ops.triangulate(b,faces=b.faces); bmesh.ops.recalc_face_normals(b,faces=b.faces); me=bpy.data.meshes.new(name); b.to_mesh(me); b.free()
    if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(smooth))
    return me
def pebble():
    # river stone: flat, worn round, one chipped side
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=3,radius=1.)
    for v in b.verts: n=noise.noise(v.co*1.3+Vector((3,1,7))); p=v.co.normalized(); s=1+.16*n; v.co=Vector((p.x*.62*s,p.y*.50*s,math.copysign(abs(p.z)**1.25,p.z)*.155*s))
    q=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(.44,.16,0),plane_no=(.86,.42,.28),clear_outer=True); bmesh.ops.edgenet_fill(b,edges=[e for e in q["geom_cut"] if isinstance(e,bmesh.types.BMEdge)]); return mesh(b,"pebble",38)
def lathe(P,m,b,M=Matrix()):
    rows=[[b.verts.new(M@Vector((r*math.cos(TAU*k/m),r*math.sin(TAU*k/m),z))) for k in range(m)] if r>1e-4 else [b.verts.new(M@Vector((0,0,z)))] for r,z in P]
    for A,B in zip(rows[:-1],rows[1:]):
        for k in range(m):
            f=[A[k%len(A)],A[(k+1)%len(A)],B[(k+1)%len(B)],B[k%len(B)]]; f=list(dict.fromkeys(f)); b.faces.new(f)
def tube(P,r,m,b):
    rows=[]
    for i,p in enumerate(P):
        d=(P[min(len(P)-1,i+1)]-P[max(0,i-1)]).normalized(); u=d.orthogonal().normalized() if i==0 else (rows_u-d*rows_u.dot(d)).normalized(); rows_u=u; v=d.cross(u); rows.append([b.verts.new(p+u*r*math.cos(TAU*k/m)+v*r*math.sin(TAU*k/m)) for k in range(m)])
    for A,B in zip(rows[:-1],rows[1:]):
        for k in range(m): b.faces.new((A[k],A[(k+1)%m],B[(k+1)%m],B[k]))
    b.faces.new(rows[0][::-1]); b.faces.new(rows[-1])
def weight():
    # iron plumb: eight-sided, waisted, blunt nose, an eye for the wire
    b=bmesh.new(); lathe([(0,-.62),(.10,-.60),(.235,-.30),(.25,-.12),(.20,-.05),(.20,.02),(.235,.08),(.21,.24),(.10,.34),(.07,.36),(0,.36)],8,b)
    ring=[Vector((.0,.13*math.cos(a),.46+.13*math.sin(a))) for a in [TAU*k/14 for k in range(15)]]; tube(ring,.04,5,b); return mesh(b,"weight",32)
def coil():
    # wire three and a half times round an R6 arm (1 x 1, rounded corners), tight, each turn a little different
    b=bmesh.new(); P=[]; n=84; r=random.Random(4); w=[r.uniform(-.02,.02) for _ in range(12)]
    for i in range(n+1):
        t=i/n; a=TAU*3.6*t; c,s=math.cos(a),math.sin(a); k=.60/max(abs(c),abs(s))**.72; P.append(Vector((c*k,s*k,-.34+.62*t+.035*math.sin(a*2.3+1)+w[int(t*11)])))
    tube(P,.034,4,b); return mesh(b,"coil",60)
M=dict(skipping_stone=dict(pebble=pebble()),wire_snap=dict(weight=weight(),coil=coil())); obs=[]
for mv,D in M.items():
    out=os.path.join(ROOT,mv,"tri"); os.makedirs(out,exist_ok=True)
    for k,me in D.items():
        rows=[]; me.calc_loop_triangles(); N=me.corner_normals
        for t in me.loop_triangles:
            ax=max(range(3),key=lambda j:abs(t.normal[j]))
            for li,vi in zip(t.loops,t.vertices): c=me.vertices[vi].co; u=[(c.y,c.z),(c.x,c.z),(c.x,c.y)][ax]; rows.append((*c,*N[li].vector,u[0],u[1]))
        np.savetxt(os.path.join(out,k+".tri"),np.array(rows),"%.5f"); o=bpy.data.objects.new(k,me); sc.collection.objects.link(o); obs.append(o); print("DONE",mv,k,len(rows)//3)
for o,x in zip(obs,(-1.7,0,1.7)): o.location.x=x
obs[0].rotation_euler=(.5,0,.3)
m=bpy.data.materials.new("s"); m.use_nodes=True; q=m.node_tree.nodes["Principled BSDF"]; q.inputs["Base Color"].default_value=(.30,.29,.28,1); q.inputs["Roughness"].default_value=.55
for o in obs: o.data.materials.append(m)
cam=bpy.data.objects.new("c",bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera=cam; cam.location=(0,-6,2); cam.rotation_euler=(math.radians(72),0,0); cam.data.lens=42
s=bpy.data.objects.new("s",bpy.data.lights.new("s","SUN")); s.data.energy=4; s.rotation_euler=(.8,.35,.5); sc.collection.objects.link(s); w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; g=w.node_tree.nodes["Background"].inputs; g[0].default_value=(.5,.55,.62,1); g[1].default_value=.8
sc.render.engine="BLENDER_EEVEE"; sc.eevee.taa_render_samples=16; sc.render.resolution_x,sc.render.resolution_y=800,330; sc.view_settings.view_transform="Standard"; sc.render.filepath=os.path.join(HERE,"out","pieces_a.png"); bpy.ops.render.render(write_still=True); print("DONE picture")
