"""8 Stone Kick-up: broken blocks of ground. Studs, z up, z 0 = ground. Writes roblox/stone_kickup/tri/*.tri (x y z nx ny nz u v) and one picture.
Each block is one convex lump: a box cut by random planes along its edges, with the flat broken faces of paving that was pushed up."""
import bpy,bmesh,math,random,os
import numpy as np
from mathutils import Vector,Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(os.path.dirname(HERE),"roblox","stone_kickup","tri"); os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def lump(name,w,d,z0,z1,cuts,seed,top=.35,edge=.16):
    r=random.Random(seed); b=bmesh.new(); bmesh.ops.create_cube(b,size=1.); h=z1-z0
    for v in b.verts: v.co=Vector((v.co.x*w,v.co.y*d,z0+(v.co.z+.5)*h)); t=(v.co.z-z0)/h; v.co.x*=1.1-.22*t; v.co.y*=1.1-.22*t
    def cut(p,n):
        q=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=p,plane_no=n,clear_outer=True); e=[x for x in q["geom_cut"] if isinstance(x,bmesh.types.BMEdge)]
        if len(e)>2: bmesh.ops.edgenet_fill(b,edges=e)
    cut(Vector((0,0,z1-top*.5)),Vector((r.uniform(-.25,.25),r.uniform(-.35,.05),1)).normalized())      # the head: a slanted break, never a point
    for k in range(cuts):
        a=r.uniform(0,2*math.pi) if k%3 else round(r.uniform(0,3))*math.pi/2+math.pi/4+r.uniform(-.2,.2); n=Vector((math.cos(a),math.sin(a),r.uniform(-.12,.5) if k%2 else r.uniform(-.05,.1))).normalized(); z=r.uniform(z0+.35*h,z1)
        far=max((v.co-Vector((0,0,z))).dot(n) for v in b.verts); cut(Vector((0,0,z))+n*(far-r.uniform(.4,1.)*edge*w),n)
    bmesh.ops.remove_doubles(b,verts=b.verts,dist=.02); bmesh.ops.recalc_face_normals(b,faces=b.faces); me=bpy.data.meshes.new(name)
    bmesh.ops.bevel(b,geom=b.edges[:],offset=.045 if w>1.5 else .03,segments=1,profile=.6,affect="EDGES",clamp_overlap=True); bmesh.ops.triangulate(b,faces=b.faces); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); return me
def join(name,parts):
    b=bmesh.new()
    for me,M in parts: t=me.copy(); t.transform(M); b.from_mesh(t)
    me=bpy.data.meshes.new(name); b.to_mesh(me); b.free(); return me
def T(x=0,y=0,z=0,rx=0,ry=0,rz=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,"Z")@Matrix.Rotation(math.radians(ry),4,"Y")@Matrix.Rotation(math.radians(rx),4,"X")
M=dict(
 ram=join("ram",[(lump("a",2.5,2.1,-2.6,7.4,15,4,1.),T()),(lump("a2",1.7,1.5,-2.4,5.6,11,9,.9),T(1.35,.25,0,0,3,14)),(lump("a3",1.5,1.4,-2.4,4.5,10,12,.8),T(-1.45,.2,0,2,-4,-9))]),
 side=join("side",[(lump("b",1.5,1.3,-1.8,3.3,10,21,.8),T()),(lump("b2",1.,.9,-1.6,2.1,8,25,.6),T(.85,-.2,0,0,9,20))]),
 plate0=lump("p0",1.7,1.25,-.22,.22,9,31,.05,.22),plate1=lump("p1",1.25,1.35,-.2,.2,8,37,.05,.25),plate2=lump("p2",.95,.8,-.2,.24,7,41,.06,.25))
tot=0; obs=[]
for i,(k,me) in enumerate(M.items()):
    rows=[]
    for p in me.polygons:
        n=p.normal; ax=max(range(3),key=lambda j:abs(n[j]))
        for v in p.vertices: c=me.vertices[v].co; u=[(c.y,c.z),(c.x,c.z),(c.x,c.y)][ax]; rows.append((*c,*n,u[0]/4,u[1]/4))
    np.savetxt(os.path.join(OUT,k+".tri"),np.array(rows),"%.5f"); tot+=len(rows)//3; o=bpy.data.objects.new(k,me); sc.collection.objects.link(o); o.location=((-3,3,7,10,13)[i],0,2.6 if i<2 else 1); obs.append(o); print("DONE",k,len(rows)//3)
m=bpy.data.materials.new("s"); m.use_nodes=True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(.32,.29,.26,1)
for o in obs: o.data.materials.append(m)
cam=bpy.data.objects.new("c",bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera=cam; cam.location=(4,-24,9); cam.rotation_euler=(math.radians(76),0,0); cam.data.lens=38
s=bpy.data.objects.new("s",bpy.data.lights.new("s","SUN")); s.data.energy=4; s.rotation_euler=(.8,.35,.5); sc.collection.objects.link(s); w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; g=w.node_tree.nodes["Background"].inputs; g[0].default_value=(.45,.5,.6,1); g[1].default_value=.7
sc.render.engine="BLENDER_EEVEE"; sc.eevee.taa_render_samples=16; sc.render.resolution_x,sc.render.resolution_y=900,460; sc.view_settings.view_transform="Standard"; sc.render.filepath=os.path.join(HERE,"out","kickup_parts.png"); bpy.ops.render.render(write_still=True); print("DONE",tot,"triangles")
