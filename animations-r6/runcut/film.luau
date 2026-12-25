-- KuraiRunCut 2026-12-23: films sprint > slash > sprint in Edit with a figure in the new Leaf clothing. film(M,B,from,max) ; every picture carries its number in bits (cut2.py)
local V3,CF=Vector3.new,CFrame.new
return function(M,B,from,maxs,still)
	local FPS=60 local S0=1.0 local LEN=3.1
	local function strip(m) for _,d in m:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("Sound") or d:IsA("Trail") or d:IsA("ParticleEmitter") then d:Destroy() end end end
	local f=M.stage(true) local O=V3(5000,2000,0)
	local function part(sz,c,mat,col) local p=Instance.new("Part") p.Anchored=true p.CanCollide=false p.Size=sz p.CFrame=c p.Material=mat p.Color=col p.TopSurface=0 p.BottomSurface=0 p.Parent=f return p end
	part(V3(400,4,900),CF(O+V3(0,-2.02,0)),Enum.Material.Grass,Color3.fromRGB(88,108,66)) part(V3(14,4,900),CF(O+V3(0,-2,0)),Enum.Material.Ground,Color3.fromRGB(134,112,84))
	local T0=game.ServerStorage.Jutsus["Tree Binding"].Tree for k=-9,9 do for _,sd in {-1,1} do local t=T0:Clone() strip(t) local at=CF(O+V3(sd*(38+(k*7)%9),t.Size.Y/2-1,k*26+sd*6))*CFrame.Angles(0,k*2.1+sd,0) local c0=t.CFrame
		for _,d in t:GetDescendants() do if d:IsA("BasePart") then d.Anchored=true d.CanCollide=false d.CastShadow=false d.CFrame=at*c0:ToObjectSpace(d.CFrame) end end t.Anchored=true t.CanCollide=false t.CastShadow=false t.CFrame=at t.Parent=f end end
	-- figure: body, face and hair of a licensed character, clothing = outfit fighter_leaf
	local ch=game.ServerStorage.KuraiLicensed["Characters and items"]["Mist Villager"]:Clone() strip(ch)
	local BN={"Torso","Head","Right Arm","Left Arm","Right Leg","Left Leg"} local rel={}
	for _,d in ch:GetChildren() do if d:IsA("Shirt") or d:IsA("Pants") or d:IsA("ShirtGraphic") or (d:IsA("BasePart") and d.Name=="MeshPart") then d:Destroy() end end
	for _,d in ch:GetDescendants() do if d:IsA("BasePart") and not table.find(BN,d.Name) then if d:FindFirstAncestorOfClass("Accessory") then rel[d]={ch.Head,ch.Head.CFrame:ToObjectSpace(d.CFrame)} else d.Transparency=1 end end end
	for _,x in game.ServerStorage.KuraiClothing.Outfits.fighter_leaf:GetChildren() do local y=x:Clone() y.Parent=ch local h=y:FindFirstChild("Handle") if h then local o=y:GetAttribute("Offset") rel[h]={ch[y:GetAttribute("Limb")],typeof(o)=="CFrame" and o or CF(unpack(string.split(tostring(o),",")))} end end
	for _,d in ch:GetDescendants() do if d:IsA("BasePart") then d.Anchored=true d.CanCollide=false elseif d:IsA("JointInstance") or d:IsA("WeldConstraint") then d:Destroy() end end
	for _,h in ch:GetDescendants() do if h:IsA("Humanoid") then h.DisplayDistanceType=Enum.HumanoidDisplayDistanceType.None h.HealthDisplayType=Enum.HumanoidHealthDisplayType.AlwaysOff end end ch.Parent=f
	local skin=ch.Head.Color for _,d in ch:GetChildren() do if d:IsA("BodyColors") then d:Destroy() end end for _,b in BN do ch[b].Color=skin end
	local h=M.weapon("Katana").hands["Right Arm"] local cl=h.part:Clone() local base=cl.CFrame local tool={{cl,CF()}} for _,d in cl:GetDescendants() do if d:IsA("BasePart") then tool[#tool+1]={d,base:ToObjectSpace(d.CFrame)} end end
	for _,x in {"SheatheMain","SheatheHilt"} do local d=cl:FindFirstChild(x,true) if d then d.Transparency=1 end end
	strip(cl) for _,d in cl:GetDescendants() do if d:IsA("JointInstance") or d:IsA("WeldConstraint") then d:Destroy() end end for _,e in tool do e[1].Anchored=true e[1].CanCollide=false end cl.Parent=f
	local far=CF(5000,1500,0)
	-- the same tracks as in the game: run and carry fade out in 0.1 s, slash in 0.06 s, run back under it from 0.47 s
	local s=S0 local p0=.01 local p=(p0-s)%.4
	local T=M.sim({{M.CORE.idle,"Core",0,0},{"KatanaIdle","Idle",0,0},{"Run","Movement",0,0,s,.1,pos=p},{"SwordRun","Action",0,0,s,.1,pos=p},{"RunSlashL","Action",s,.06},{"Run","Movement",s+.47,.18,pos=B.phase(p0,.47)%.4},{"SwordRun","Action",s+.66,.05}},LEN)
	local function speed(t) t-=s if t<0 then return 32 elseif t<.06 then return 32-22*t/.06 elseif t<.47 then return 10 elseif t<.55 then return 10+16*(t-.47)/.08 elseif t<.6 then return 26 end return 32 end
	local Z={0} for i=1,#T do Z[i+1]=Z[i]+speed((i-1)/FPS)/FPS end
	local cam=Instance.new("Camera") cam.Name="KuraiGripCam" cam.CameraType=Enum.CameraType.Scriptable cam.Parent=f
	local bits={} for q=1,13 do local b=part(V3(.05,.04,.01),far,Enum.Material.Neon,Color3.new(1,1,1)) b.CastShadow=false bits[q]=b end
	for _,d in f:GetDescendants() do if d:IsA("BasePart") then d.Locked=true end end
	local old=workspace.CurrentCamera local oldc=old.CFrame game.StarterGui.ShowDevelopmentGui=false workspace.CurrentCamera=cam local H=game:GetService("RunService").Heartbeat
	local function code(n) local c=cam.CFrame local fk=math.tan(math.rad(cam.FieldOfView/2))/math.tan(math.rad(15)) local hh=math.tan(math.rad(15)) for q=1,13 do local on=q==13 or bit32.band(bit32.rshift(n,q-1),1)==1 bits[q].Color=on and Color3.new(1,1,1) or Color3.new(0,0,0) bits[q].Material=on and Enum.Material.Neon or Enum.Material.SmoothPlastic bits[q].CFrame=c*CF((q-7)*.055,-hh*.97,-1/fk) end end
	-- yaw 180 = behind, 90 = right side; height, distance, field of view, aim height
	game:GetService("ContentProvider"):PreloadAsync({ch,cl}) task.wait(3)
	local V={{152,4.2,10,58,.7},{90,2.2,15,34,.1}} local n=0 local began,stop=os.clock(),nil
	local ok,err=pcall(function() for _,v in V do for i=1,#T do n+=1 if n<=from or stop then continue end if os.clock()-began>maxs then stop=n-1 continue end if still and not table.find(still,n) then continue end
		local root=CF(O+V3(0,3,-50+Z[i]))*CFrame.Angles(0,math.pi,0) local l=math.max(0,-.02-M.feet(M.fk(M.ROOT,T[i],{0,1}))) local W=M.fk(root+V3(0,l,0),T[i],{0,1})
		for _,b in BN do ch[b].CFrame=W[b] end for d,r in rel do d.CFrame=r[1].CFrame*r[2] end for _,e in tool do e[1].CFrame=W.Grip*h.base*e[2] end
		local ctr=root.Position+V3(0,v[5],0) local a=math.rad(v[1]) cam.FieldOfView=v[4] cam.CFrame=CFrame.lookAt(ctr+V3(-math.sin(a)*v[3],v[2],math.cos(a)*v[3]),ctr) cam.Focus=CF(ctr) workspace.CurrentCamera=cam code(n)
		if n%60==0 then workspace:SetAttribute("KuraiCam","anim|"..os.time()) end if still then task.wait(still.wait or 1.2) else H:Wait() H:Wait() end end end end)
	if still and still.keep then shared.KRCback=function() workspace.CurrentCamera=old old.CFrame=oldc old.CameraType=Enum.CameraType.Fixed old.FieldOfView=70 game.StarterGui.ShowDevelopmentGui=true f:Destroy() M.free() end return "kept "..tostring(ok)..tostring(err) end
	workspace.CurrentCamera=old old.CFrame=oldc old.CameraType=Enum.CameraType.Fixed old.FieldOfView=70 game.StarterGui.ShowDevelopmentGui=true f:Destroy() M.free()
	return tostring(ok).." "..tostring(err).." stopped at "..tostring(stop).." of "..n
end
