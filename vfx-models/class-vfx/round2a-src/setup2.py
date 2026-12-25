"""once: same stage as round 2b (Helper I): copies the Leaf street and the dressed R6 characters, unchanged except for the fog distance (this kit works in metres)"""
import os
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(H)+"/round2b-src/"
s=open(B+"leafstreet.py",encoding="utf-8").read(); assert "Lt['fd']" in s; open(H+"/leafstreet.py","w",encoding="utf-8").write(s.replace("Lt['fd']","(Lt['fd']*.36)"))
s=open(B+"leafstage.py",encoding="utf-8").read(); s=s.replace(" pal=dict("," foe2=dict(shirt=\"fighter_sand_shirt.png\",pants=\"fighter_sand_pants.png\",skin=\"#d9a67e\",hair=\"slick_back\",haircol=\"#2a2322\",eyes=\"Eye_M_sharp\",parts=[(\"LapelVest\",\"#a8895a\"),(\"Sleeve\",\"#7d6b50\"),(\"Trouser\",\"#5a4a3a\"),(\"Belt\",\"#4a382c\"),(\"Headband\",\"#6a5136\")]),\n pal=dict(",1); open(H+"/actors.py","w",encoding="utf-8").write(s)
old=open(H+"/leafstage.py",encoding="utf-8").read(); tail=old[old.index("# ---------------------------------------------------------------- poses for R6"):]
open(H+"/leafstage.py","w",encoding="utf-8").write('''"""Stage of round 2 (shared with round 2b): Leaf street by day and R6 characters in the game's clothes, scaled to this kit's metres. Only for the film."""
from rkit import *
import rkit,actors
U=.36      # one stud in metres
def studio(a):
    s,cam=actors.street("day",34,a.get("pct",50),a.get("spp",12),a.get("rt","0")=="1"); s.view_settings.exposure=.30
    Z=Matrix.Translation((float(a.get("sx",0)),float(a.get("sy",0)),0))@Matrix.Scale(U,4)
    for o in list(s.objects):
        if o.parent is None and o is not cam: o.matrix_world=Z@o.matrix_world
    cam.data.sensor_width=36; cam.data.clip_end=500; bloom(s,.12,1.0); return s,cam
rkit.studio=studio
def m_solid(png=None):
    """solid pieces of the skill, lit by the same sun"""
    m=bpy.data.materials.new("solid"); m.use_nodes=True; t=m.node_tree; b=t.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.8; b.inputs["Specular IOR Level"].default_value=.35; c=t.nodes.new("ShaderNodeCombineXYZ")
    for i,q in enumerate(("cr","cg","cb")): x=t.nodes.new("ShaderNodeAttribute"); x.attribute_type="OBJECT"; x.attribute_name=q; t.links.new(x.outputs["Fac"],c.inputs[i])
    o=c.outputs[0]
    if png: x=t.nodes.new("ShaderNodeTexImage"); x.extension="REPEAT"; x.image=bpy.data.images.load(png,check_existing=True); x.image.alpha_mode="CHANNEL_PACKED"; v=t.nodes.new("ShaderNodeVectorMath"); v.operation="MULTIPLY"; t.links.new(x.outputs[0],v.inputs[0]); t.links.new(o,v.inputs[1]); o=v.outputs[0]
    t.links.new(o,b.inputs["Base Color"]); return m
rkit.m_solid=m_solid
LIMB=dict(Torso=("torso",(0,0,3.)),Head=("head",(0,0,4.5)))
for q,l in(("L","Left"),("R","Right")): x=1 if q=="L" else -1; LIMB[l+" Arm"]=("arm"+q,(1.5*x,0,3.)); LIMB[l+" Leg"]=("leg"+q,(.5*x,0,1.))
class R6(actors.Actor):
    """joints: root (whole body, round the hips), torso, head, armL, armR, legL, legR; degrees x y z; x negative = forward. Real R6 has no waist: 'torso' is the RootJoint and the legs turn back"""
    PV=dict(root=(0,0,2.),torso=(0,0,2.),head=(0,0,4.),armL=(1.2,0,3.6),armR=(-1.2,0,3.6),legL=(.5,0,2.),legR=(-.5,0,2.)); PA=dict(torso="root",head="torso",armL="torso",armR="torso",legL="root",legR="root")
    def pose(s,p,loc=(0,0,0),yaw=0.,ground=True):
        M={}
        for j in("root","torso","head","armL","armR","legL","legR"):
            R=Euler([math.radians(a) for a in p.get(j,(0,0,0))],"XYZ").to_matrix().to_4x4(); pv=Vector(s.PV[j])*U; M[j]=(Matrix.Translation(pv) if j=="root" else M[s.PA[j]]@Matrix.Translation(pv-Vector(s.PV[s.PA[j]])*U))@R
        dz=-min((M[l]@Vector((x*U,y*U,-2*U))).z for l in("legL","legR") for x in(-.5,.5) for y in(-.5,.5)) if ground else 0
        W=Matrix.Translation(Vector(loc)+Vector((0,0,dz)))@Matrix.Rotation(yaw,4,"Z"); s.M={k:W@m for k,m in M.items()}; fl=Matrix.Rotation(PI,4,"Z")@Matrix.Scale(U,4); q={l:s.M[j]@Matrix.Translation((Vector(c)-Vector(s.PV[j]))*U)@fl for l,(j,c) in LIMB.items()}
        for o,l,off in s.o: o.matrix_world=q[l]@off
        s.fist={n:s.M["arm"+n]@Vector(((.3 if n=="L" else -.3)*U,0,-1.45*U)) for n in "LR"}
    def param(s,**k): pass
    def vis(s,v): s.show(v)
def cast(): return R6("hero"),R6("foe")
'''+tail)
q=open(H+"/leaning_blade.py",encoding="utf-8").read(); q=q.replace('R6("foe2","fighter_sand","fighter_sand",(214,166,128),"Base_M5","slick_back",(.05,.045,.05))','R6("foe2")'); open(H+"/leaning_blade.py","w",encoding="utf-8").write(q)
