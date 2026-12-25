"""Stage for the concepts: the Leaf street (world-art/src/street.py) by day and R6 characters in the game's own clothes and hair. Everything in studs.
Actor faces -y at yaw 0; pose = {joint:(x,y,z) degrees}: torso, head, armR, armL, legR, legL; x below 0 = forward for arms and legs, above 0 = lean forward for torso."""
import bpy,os,json,math,struct
import numpy as np
from mathutils import Matrix,Vector,Euler,Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); G=os.path.abspath(HERE+"/../../.."); CL=G+"/world-art/clothing"
lin=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in (1,3,5))
C=lambda v:Vector((v[0],-v[2],v[1]))
def img(p,data=False):
    i=bpy.data.images.load(p,check_existing=True); i.colorspace_settings.name="Non-Color" if data else "sRGB"; i.alpha_mode="CHANNEL_PACKED"; return i
def cmat(name,color,tint,normal=None,rough=None,metal=None,under=None,under_tint="#ffffff",skin="#e2ab84"):
    """clothing: colour x tint where the sheet is opaque (or, for hq pieces, tint mask in alpha); under = second sheet below it"""
    m=bpy.data.materials.new(name); m.use_nodes=True; n,l=m.node_tree.nodes,m.node_tree.links; b=n["Principled BSDF"]; t=n.new("ShaderNodeTexImage"); t.image=img(color)
    def mix(kind,f,x,y):
        q=n.new("ShaderNodeMix"); q.data_type="RGBA"; q.blend_type=kind
        for s,v in((q.inputs[0],f),(q.inputs[6],x),(q.inputs[7],y)):
            if hasattr(v,"links"): l.new(v,s)
            else: s.default_value=v
        return q.outputs[2]
    tn=(*lin(tint),1)
    if normal is None:
        base=(*lin(skin),1)
        if under: u=n.new("ShaderNodeTexImage"); u.image=img(under); base=mix("MIX",u.outputs["Alpha"],base,mix("MULTIPLY",1.,u.outputs["Color"],(*lin(under_tint),1)))
        c=mix("MIX",t.outputs["Alpha"],base,mix("MULTIPLY",1.,t.outputs["Color"],tn))
    else: c=mix("MULTIPLY",t.outputs["Alpha"],t.outputs["Color"],tn)
    l.new(c,b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.85; b.inputs["Specular IOR Level"].default_value=.3
    if normal: q=n.new("ShaderNodeTexImage"); q.image=img(normal,True); w=n.new("ShaderNodeNormalMap"); l.new(q.outputs[0],w.inputs["Color"]); l.new(w.outputs[0],b.inputs["Normal"])
    for p,s in((rough,"Roughness"),(metal,"Metallic")):
        if p: q=n.new("ShaderNodeTexImage"); q.image=img(p,True); l.new(q.outputs[0],b.inputs[s])
    return m
def flat(name,h,rough=.8): m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*lin(h),1); b.inputs["Roughness"].default_value=rough; return m
POS={"Torso":(0,0,0),"Head":(0,1.5,0),"Left Arm":(-1.5,0,0),"Right Arm":(1.5,0,0),"Left Leg":(-.5,-2,0),"Right Leg":(.5,-2,0)}
PIVR={"Torso":(0,-1,0),"Head":(0,1,0),"Left Arm":(-1.2,.6,0),"Right Arm":(1.2,.6,0),"Left Leg":(-.5,-1,0),"Right Leg":(.5,-1,0)}
JO=dict(torso="Torso",head="Head",armR="Right Arm",armL="Left Arm",legR="Right Leg",legL="Left Leg")
TR=dict(R=(165,74,64,128),F=(231,74,128,128),L=(361,74,64,128),B=(427,74,128,128)); RA,LA=dict(L=19,B=85,R=151,F=217),dict(F=308,L=374,B=440,R=506)
HAIR=dict(short_spiky="short_spiky",undercut="undercut",high_ponytail="high_ponytail",long_fringe="long_fringe",low_ponytail="low_ponytail",slick_back="slick_back",bob="bob")
def partinfo():
    D={}
    for f in os.listdir(CL+"/models"):
        if f.endswith("_parts.json"): D.update({k:v for k,v in json.load(open(CL+"/models/"+f)).items() if isinstance(v,dict) and "set" in v and k not in D})
    return D
INFO=partinfo()
LOOKS=dict(
 hero=dict(shirt="fighter_leaf_shirt.png",pants="fighter_leaf_pants.png",skin="#e2ab84",hair="short_spiky",haircol="#241d1c",eyes="Eye_M_sharp",parts=[("Vest","#76804e"),("Sleeve","#4c4f55"),("Trouser","#4c4f55"),("Belt","#6b4c33"),("ArmGuard","#5b4636"),("Headband","#3b4a6b")]),
 foe=dict(shirt="fighter_stone_shirt.png",pants="fighter_stone_pants.png",skin="#c98f68",hair="undercut",haircol="#5b4a3e",eyes="Eye_M_fierce",parts=[("LapelVest","#7d4038"),("Sleeve","#5d4f45"),("Trouser","#473c37"),("Belt","#3d2f28"),("Headband","#5a3030")]),
 foe2=dict(shirt="fighter_sand_shirt.png",pants="fighter_sand_pants.png",skin="#d9a67e",hair="slick_back",haircol="#2a2322",eyes="Eye_M_sharp",parts=[("LapelVest","#a8895a"),("Sleeve","#7d6b50"),("Trouser","#5a4a3a"),("Belt","#4a382c"),("Headband","#6a5136")]),
 pal=dict(shirt="medic_shirt.png",pants="fighter_leaf_pants.png",skin="#efc09c",hair="high_ponytail",haircol="#6b3f2a",eyes="Eye_F_almond",parts=[("Sleeve","#9a9484"),("Trouser","#4c4f55"),("Belt","#6b4c33"),("Headband","#3b4a6b")]))
_cache={}; HB=.56
def glb(s):
    if s not in _cache:
        old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{CL}/models/hq_{s}.glb"); D={}
        for o in [o for o in bpy.data.objects if o not in old]:
            if o.type=="MESH": D[o.name.split(".")[0]]=o.data
        for o in [o for o in bpy.data.objects if o not in old]: bpy.data.objects.remove(o)
        _cache[s]=D
    return _cache[s]
class Actor:
    def __init__(s,look="hero",name=None):
        L=LOOKS[look]; s.name=name or look; s.o=[]; T=CL+"/templates/"; col=bpy.context.scene.collection; s.sk=flat(s.name+"skin",L["skin"])
        sh=cmat(s.name+"shirt",T+L["shirt"],"#ffffff",skin=L["skin"]); pa=cmat(s.name+"pants",T+L["pants"],"#ffffff",skin=L["skin"]); to=cmat(s.name+"torso",T+L["shirt"],"#ffffff",under=T+L["pants"],skin=L["skin"])
        for limb in POS:
            if limb!="Head": s.put(s.box(limb),limb,to if limb=="Torso" else sh if "Arm" in limb else pa)
        me=bpy.data.meshes.new("head"); import bmesh; b=bmesh.new(); bmesh.ops.create_cube(b,size=1.2); bmesh.ops.bevel(b,geom=[e for e in b.edges],offset=.24,segments=4,affect="EDGES"); b.to_mesh(me); b.free(); [setattr(p,"use_smooth",True) for p in me.polygons]; s.put(me,"Head",s.sk,(0,.1,0))
        for side,x in(("Right",.24),("Left",-.24)):       # eyes from the game's face set
            f=f"{G}/faces/png/{L['eyes']}_{side}.png"
            if not os.path.exists(f): continue
            me=bpy.data.meshes.new("eye"); w,h=.21,.21; me.from_pydata([C(q) for q in((x+w,.13-h,-.612),(x-w,.13-h,-.612),(x-w,.13+h,-.612),(x+w,.13+h,-.612))],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],"uv",q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
            m=bpy.data.materials.new("eye"); m.use_nodes=True; nt=m.node_tree; bs=nt.nodes["Principled BSDF"]; t=nt.nodes.new("ShaderNodeTexImage"); t.image=img(f); t.image.alpha_mode="STRAIGHT"; nt.links.new(t.outputs[0],bs.inputs["Base Color"]); nt.links.new(t.outputs[1],bs.inputs["Alpha"]); s.put(me,"Head",m,(0,0,0))
        z=np.load(f"{G}/world-art/hair/models/{L['hair']}.npz"); me=bpy.data.meshes.new("hair"); me.from_pydata([C(v) for v in z["v"].astype(float)],[],z["f"].tolist()); u=me.uv_layers.new(); uv=z["uv"]; [setattr(u.data[l.index],"uv",(uv[l.vertex_index][0],1-uv[l.vertex_index][1])) for l in me.loops]; [setattr(p,"use_smooth",True) for p in me.polygons]
        hm=cmat(s.name+"hair",G+"/world-art/hair/hair-strands.png",L["haircol"]); b=hm.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.55; s.put(me,"Head",hm)
        for n,tint in L["parts"]:
            i=INFO[n]; f=f"{CL}/models/hq_{i['set']}_"; k="_1k" if os.path.exists(f+"color_game_1k.png") else ""; c=f+"color_game"+k+".png"; c=c if os.path.exists(c) else f+"color.png"
            g=lambda q:next((p for p in(f+q+"_1k.png",f+q+".png") if os.path.exists(p)),None); m=cmat(s.name+n,c,tint,g("normal"),g("rough"),g("metal")); me=glb(i["set"])[n]
            for limb,mir in([("Right "+i["limb"],0),("Left "+i["limb"],1)] if i["limb"] in("Arm","Leg") else [(i["limb"],0)]):
                q=me.copy(); q.transform(Matrix.Translation(C(i["center"])))
                if n=='Headband': q.transform(Matrix.Translation((0,0,HB)))
                if mir: q.transform(Matrix.Diagonal((-1,1,1,1))); q.flip_normals()
                s.put(q,limb,m)
    def put(s,me,limb,m,off=(0,0,0)):
        me.materials.clear(); me.materials.append(m); o=bpy.data.objects.new(s.name+"_"+limb,me); bpy.context.scene.collection.objects.link(o); s.o.append((o,limb,Matrix.Translation(C(off))))
    def box(s,limb):
        w,h,d=(1,1,.5) if limb=="Torso" else(.5,1,.5); V=dict(F=[(w,h,-d),(-w,h,-d),(-w,-h,-d),(w,-h,-d)],B=[(-w,h,d),(w,h,d),(w,-h,d),(-w,-h,d)],R=[(w,h,d),(w,h,-d),(w,-h,-d),(w,-h,d)],L=[(-w,h,-d),(-w,h,d),(-w,-h,d),(-w,-h,-d)],U=[(w,h,d),(-w,h,d),(-w,h,-d),(w,h,-d)],D=[(w,-h,-d),(-w,-h,-d),(-w,-h,d),(w,-h,d)])
        r=TR if limb=="Torso" else {f:(x,355,64,128) for f,x in(RA if "Right" in limb else LA).items()}; r=dict(r); r.setdefault("U",(231,8,128,64) if limb=="Torso" else(217 if "Right" in limb else 308,289,64,64)); r.setdefault("D",(231,204,128,64) if limb=="Torso" else(217 if "Right" in limb else 308,485,64,64)); vs,fs,uv=[],[],[]
        for f,c in V.items(): x,y,W_,H=r[f]; fs.append([len(vs)+i for i in range(4)]); vs+=[C(q) for q in c]; uv+=[(x/585,1-y/559),((x+W_)/585,1-y/559),((x+W_)/585,1-(y+H)/559),(x/585,1-(y+H)/559)]
        me=bpy.data.meshes.new(limb); me.from_pydata(vs,[],fs); u=me.uv_layers.new(); [setattr(u.data[i],"uv",uv[i]) for i in range(len(uv))]; me.update()
        for p in me.polygons:
            if p.normal.dot(p.center)<0: p.flip()
        return me
    def pose(s,p,loc=(0,0,0),yaw=0.,ground=True,extra=None):
        """loc = point on the ground under the character; extra = matrix put over the whole posed body"""
        fl=Matrix.Rotation(math.pi,4,"Z"); M={}
        def rot(j):      # angles are given for a character that faces -y
            r=Euler([math.radians(a) for a in p.get(j,(0,0,0))],"XYZ").to_matrix().to_4x4(); return fl@r@fl
        pv=C(PIVR["Torso"]); M["Torso"]=Matrix.Translation(pv)@rot("torso")@Matrix.Translation(-pv)
        for j,l in JO.items():
            if l=="Torso": continue
            v=C(PIVR[l]); M[l]=M["Torso"]@Matrix.Translation(v)@rot(j)@Matrix.Translation(C(POS[l])-v)
        dz=0
        low=min((M[l]@Vector((a*w,b*.5,c*h))).z for l in M for w,h in[((1 if l=="Torso" else .5),(.6 if l=="Head" else 1))] for a in(-1,1) for b in(-1,1) for c in(-1,1))
        if ground: dz=-low
        else: dz=3
        W=Matrix.Translation(Vector(loc)+Vector((0,0,dz)))@Matrix.Rotation(yaw,4,"Z")@fl; W=extra@W if extra is not None else W; s.M={k:W@m for k,m in M.items()}
        for o,l,off in s.o: o.matrix_world=s.M[l]@off
    def hand(s,side="R"): return s.M["Right Arm" if side=="R" else "Left Arm"]@Vector((0,0,-1.))
    def show(s,v):
        for o,_,_ in s.o: o.hide_render=not v
def street(tod="day",lens=30,pct=50,spp=16,rt=True):
    """builds the street, gives scene and camera back"""
    import leafstreet; sc,pbr,Lt=leafstreet.run("after_"+tod); cam=bpy.data.objects.new("c",bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera=cam; cam.data.lens=lens
    sc.render.engine="BLENDER_EEVEE"; ev=sc.eevee; ev.taa_render_samples=int(spp); ev.use_raytracing=rt; ev.shadow_pool_size="1024"; r=sc.render; r.resolution_x,r.resolution_y=1280,720; r.resolution_percentage=int(pct); r.use_persistent_data=True; r.image_settings.file_format="PNG"; r.image_settings.compression=30
    sc.view_settings.view_transform="Khronos PBR Neutral"; sc.view_settings.look="None"; sc.view_settings.exposure=.22; return sc,cam
