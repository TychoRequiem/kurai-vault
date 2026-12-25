import sys; sys.path.insert(0,r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d")
from kit import *
bpy.ops.wm.read_factory_settings(use_empty=True)
J=json.load(open(W+r"\models\vfx_shells.json")); s=load("vfx_shells")
for n in ("wave","crown"):
    o=s[n]; a=len(o.data.polygons); shell_uv(o,J[n]); me=o.data; uv=me.uv_layers["sh"].data
    print("UV",n,a,"->",len(me.polygons),"expected",2*(len(J[n])//96-1)*96)
    rows={}
    for p in me.polygons:
        v=[round(uv[l].uv[1],3) for l in p.loop_indices]; k=(min(v),max(v)); rows[k]=rows.get(k,0)+1
    print("UV rows",sorted(rows.items())[:24])
