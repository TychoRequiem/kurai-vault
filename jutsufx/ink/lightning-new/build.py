# build.py [local] : InkLightning.luau = the installed module (../InkLightning.luau) with only Thunderbolt's part replaced by thunder.part.luau.
# local = pictures and meshes from Studio's own content folder (rbxasset), for looking before the upload; written to InkLightning.local.luau. Otherwise the ids in ids.json.
import sys,os,json
H=os.path.dirname(os.path.abspath(__file__)); rd=lambda p:open(os.path.join(H,p),encoding="utf8").read().replace("\r\n","\n")
loc="local" in sys.argv[1:]; src=rd("../InkLightning.luau"); part=rd("thunder.part.luau"); shapes=rd("../../../vfx-models/elemental-3d/lightning-new/game/shapes.luau").rstrip("\n").replace("\n","\n\t")
PIC=["p0","p1","p2","f0","f1","f2","glow"]; MESH=[f"{n}{k}" for n in ("crack0","crack1","crack2","root0","root1","root2","arc0","arc1") for k in "ch"]; ids={} if loc else json.load(open(os.path.join(H,"ids.json")))
T=next((a[4:] for a in sys.argv[1:] if a.startswith("tag=")),"")
u=lambda k,ext:f'"rbxasset://n2r/ink/{k}{T}.{ext}"' if loc else f'"rbxassetid://{ids[k]}"'
tab=lambda L,e:"{ "+", ".join(f"{k} = {u(k,e)}" for k in L)+" }"
part=part.replace("--[[PICTURES]]",tab(PIC,"png")).replace("--[[SHAPES]]",shapes).replace("--[[MESHES]]",tab(MESH,"mesh")).replace("--[[TURN]]","CFrame.identity" if loc else "CFrame.Angles(0, math.pi, 0) -- the upload turned the meshes half round"); assert "--[[" not in part.replace("--[[",'--[[',0) or part.count("--[[")==0
a=src.index("\t---------------------------------------------------------------- THUNDERBOLT"); b=src.index("\t---------------------------------------------------------------- FORKED BOLT"); out=src[:a]+part+src[b:]
o="InkLightning.local.luau" if loc else "InkLightning.luau"; open(os.path.join(H,o),"w",encoding="utf8",newline="\n").write(out); print(o,len(out))
