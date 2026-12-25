"""Re-imports every exported glb into an empty Blender scene and checks it. blender -b --python check.py -- mode=check"""
import bpy,os,json,sys,glob
import numpy as np
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MINE=("second_heart","shed_skin","paper_door","chalk_dog","moth_lantern","paper_crowd","hanging_scroll_b")
for g in [x for x in sorted(glob.glob(ROOT+"/*/roblox/*/*.glb")) if os.path.basename(x)[:-4] in MINE and os.path.exists(os.path.dirname(x)+"/timeline.json")]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=g); d=os.path.dirname(g); info=json.load(open(d+"/meshes.json")); bad=[]; tot=0; mx=0; seen=set()
    for o in bpy.data.objects:
        if o.type!="MESH": continue
        k=o.name; seen.add(k); me=o.data; me.calc_loop_triangles(); n=len(me.loop_triangles); tot+=n; mx=max(mx,n); i=info.get(k)
        if i is None: bad.append(k+" not in meshes.json"); continue
        W=o.matrix_world; v=np.array([(W@x.co)[:] for x in me.vertices]); lo,hi=v.min(0),v.max(0)
        if any(abs(s-1)>1e-4 for s in o.scale) or o.location.length>1e-4: bad.append(k+" transform not applied")
        if o.modifiers: bad.append(k+" modifiers")
        if len(me.materials)>1: bad.append(k+" materials %d"%len(me.materials))
        if len(me.uv_layers)!=1: bad.append(k+" uv layers %d"%len(me.uv_layers))
        if n!=i["tris"] or n>=20000: bad.append(k+" triangles %d/%d"%(n,i["tris"]))
        sz=(hi-lo)[[0,2,1]]; mid=-(hi+lo)/2      # half turn undone
        if np.abs(sz-np.array(i["size"])).max()>.002 or abs(mid[0]-i["mid"][0])>.002 or abs(-mid[1]-i["mid"][2])>.002 or abs((hi+lo)[2]/2-i["mid"][1])>.002: bad.append(k+" size/middle differ")
        t=np.array([[me.vertices[q].co[:] for q in f.vertices] for f in me.loop_triangles]); c=t.mean((0,1)); vol=np.einsum("ij,ij->i",t[:,0]-c,np.cross(t[:,1]-c,t[:,2]-c)).sum()/6
        if i["kind"]!="shell" and min(i["size"])>.01 and vol<=0: bad.append(k+" inside out")
        ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1); z=int((ar<1e-7).sum())
        if z: bad.append(k+" %d empty triangles"%z)
        if "_c" in k: q=np.array([x.uv[:] for x in me.uv_layers[0].data]);
        if "_c" in k and (q[:,1].min()<-.001 or q[:,1].max()>1.001): bad.append(k+" uv outside its sheet")
    if set(info)-seen: bad.append("missing "+",".join(set(info)-seen))
    print("RENDERED check",os.path.basename(g),len(seen),"meshes",tot,"triangles, biggest",mx,"| problems:",bad[:12] or "none")
