"""python luau_pose.py <skill> <frame> <asset ids json> [x y z]  -> prints Luau that puts one moment of timeline.json in Workspace.KuraiClassFx_Pose (Edit mode, own folder).
Needs the imported meshes in ServerStorage.KuraiClassFx_Test.<skill>_meshes"""
import json,sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); D=dict(tipping_stone="taijutsu-kenjutsu",hanging_cut="taijutsu-kenjutsu",folded_return="ninjutsu-medical",lifeline_stitch="ninjutsu-medical",hanging_scroll="fuinjutsu-genjutsu",upturned_lake="fuinjutsu-genjutsu")
sk,f,ids=sys.argv[1],int(sys.argv[2]),json.loads(open(sys.argv[3]).read()); o=[float(x) for x in sys.argv[4:7]] or [0,0,0]
T=json.load(open(f"{HERE}/../{D[sk]}/roblox/{sk}/timeline.json")); L=[]
for p in T["pieces"]:
    i=f-p["frame0"]
    if 0<=i<len(p["keys"]) and p["keys"][i][13]<.995: L.append("{%s}"%",".join([json.dumps(p["mesh"]+("" if p["keys"][i][14]<0 else "_c%d"%p["keys"][i][14])),json.dumps(p["kind"]),json.dumps(ids.get(p["tex"],"") if p["tex"] else ""),"0","0"]+[("%.3f"%x).rstrip("0").rstrip(".") for x in p["keys"][i]]))
print('''assert(game.PlaceId == 18519811112)
local src=game.ServerStorage.KuraiClassFx_Test["%s_meshes"]
local old=workspace:FindFirstChild("KuraiClassFx_Pose") if old then old:Destroy() end
local F=Instance.new("Folder") F.Name="KuraiClassFx_Pose"
local base=CFrame.new(%s)
for _,k in {%s} do
	local m=src:FindFirstChild(k[1],true)
	if m and not m:IsA("MeshPart") then m=m:FindFirstChildWhichIsA("MeshPart",true) end
	local p=m:Clone() p.Anchored=true p.CanCollide=false p.CanQuery=false p.CanTouch=false p.CastShadow=k[2]=="solid"
	p.CFrame=base*CFrame.new(k[6],k[7],k[8],k[9],k[10],k[11],k[12]) p.Size=Vector3.new(k[13],k[14],k[15])
	local c=Color3.new(k[16],k[17],k[18])
	if k[2]=="shell" then
		p.Transparency=math.max(.02,k[19]) p.Material=Enum.Material.SmoothPlastic
		local s=Instance.new("SurfaceAppearance") s.AlphaMode=Enum.AlphaMode.Transparency s.ColorMapContent=Content.fromUri(k[3]) s.EmissiveMaskContent=Content.fromUri(k[3]) s.EmissiveStrength=.6 s.Color=c s.Parent=p
	elseif k[2]=="neon" then p.Material=Enum.Material.Neon p.Color=c p.Transparency=k[19]
	else p.Material=Enum.Material.SmoothPlastic p.Color=c p.Transparency=k[19]
		if k[3]~="" then local s=Instance.new("SurfaceAppearance") s.ColorMapContent=Content.fromUri(k[3]) s.Color=c s.Parent=p end
	end
	p.Parent=F
end
F.Parent=workspace
return #F:GetChildren()'''%(sk,",".join(map(str,o)),",\n".join(L)))
