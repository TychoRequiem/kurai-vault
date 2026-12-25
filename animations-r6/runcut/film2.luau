-- KuraiSlices 2026-12-23: films old and new one after the other (same cameras) in Edit: the five cuts, then sprint > cut > sprint. film(M,B,from,max,still); every picture carries its number in bits (cut2.py). Frame ranges come back in the answer
local V3,CF=Vector3.new,CFrame.new
return function(M,B,from,maxs,still,set)
	local FPS=60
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
	-- another weapon (either hand): set.list entry 5 = tool name
	local arms={} local function armory(name) local L={} for hand,x in M.weapon(name).hands do if x.part then local c=x.part:Clone() local tr=M.relTree(c) for _,e in tr do e[1].Anchored=true e[1].CanCollide=false e[1].CFrame=far end strip(c) for _,d in c:GetDescendants() do if d:IsA("JointInstance") or d:IsA("WeldConstraint") then d:Destroy() end end for _,z in {"SheatheMain","SheatheHilt"} do local d=c:FindFirstChild(z,true) if d then d.Transparency=1 end end c.Parent=f for _,e in tr do L[#L+1]={e[1],hand=="Right Arm" and "Grip" or "LeftGrip",x.base*e[2]} end end end return L end
	if set and set.list then for _,x in set.list do if x[5] and not arms[x[5]] then arms[x[5]]=armory(x[5]) end end end
	local OLD={KatanaIdle="104283059867484",Katana0="114554841638320",Katana1="76134977718919",Katana2="81471332560188",Katana3="95760192508888",Katana4="124359675114685",SwordRun="117325091551449",SwordRunIn="103077986924947",SwordRunOut="138310886594864",SwordRunCut="104528538528243",Run="98961846307007"}
	local I=M.CORE.idle local TK={}
	for _,w in {"old","new"} do local function N(n) return w=="old" and OLD[n] or n end local K={{I,"Core",0,0},{N("KatanaIdle"),"Idle",0,0}}
		-- five cuts, clicked as fast as the game allows (0.47 s apart)
		local l=table.clone(K) local t=.25 for i=0,4 do local nx=t+.47 l[#l+1]={N("Katana"..i),"Action",t,.08,i<4 and nx or nil,.08} t=nx end TK[w.."combo"]={M.sim(l,t+.55),nil,false}
		-- sprint, cut, sprint: with the same tracks and fades as in the game
		local s=.8 local p0=.01 local p=(p0-s)%.4 l=table.clone(K) l[#l+1]={"Run","Movement",0,0,s,.1,pos=p} l[#l+1]={N("SwordRun"),"Action",0,0,s,.1,pos=p}
		if w=="new" then l[#l+1]={"RunSlashL","Action",s,.08} l[#l+1]={"Run","Movement",s+.47,.18,pos=B.phase(p0,.47)%.4} l[#l+1]={"SwordRun","Action",s+.6,.05}
		else local e=s+.47 l[#l+1]={N("Katana0"),"Action",s,.08,e+.12,.15,rate=.5,pos=.08,ev={{s+.16,"rate",1},{e,"rate",1.8}}} l[#l+1]={N("SwordRunCut"),"Action4",s,.03} l[#l+1]={"Run","Movement",e,.18} l[#l+1]={N("SwordRun"),"Action",e+.12,.12} l[#l+1]={N("SwordRunIn"),"Action4",e+.12,.05} end
		local function speed(t) t-=s if t<0 then return 32 elseif t<.06 then return 32-22*t/.06 elseif t<.47 then return 10 elseif t<.55 then return 10+22*(t-.47)/.08 end return 32 end
		local T=M.sim(l,2.3) local Z={0} for i=1,#T do Z[i+1]=Z[i]+speed((i-1)/FPS)/FPS end TK[w.."run"]={T,Z,true,s} end
	local cam=Instance.new("Camera") cam.Name="KuraiGripCam" cam.CameraType=Enum.CameraType.Scriptable cam.Parent=f
	local bits={} for q=1,13 do local b=part(V3(.05,.04,.01),far,Enum.Material.Neon,Color3.new(1,1,1)) b.CastShadow=false bits[q]=b end
	for _,d in f:GetDescendants() do if d:IsA("BasePart") then d.Locked=true end end
	local old=workspace.CurrentCamera local oldc=old.CFrame game.StarterGui.ShowDevelopmentGui=false workspace.CurrentCamera=cam local H=game:GetService("RunService").Heartbeat
	local function code(n) local c=cam.CFrame local fk=math.tan(math.rad(cam.FieldOfView/2))/math.tan(math.rad(15)) local hh=math.tan(math.rad(15)) for q=1,13 do local on=q==13 or bit32.band(bit32.rshift(n,q-1),1)==1 bits[q].Color=on and Color3.new(1,1,1) or Color3.new(0,0,0) bits[q].Material=on and Enum.Material.Neon or Enum.Material.SmoothPlastic bits[q].CFrame=c*CF((q-7)*.055,-hh*.97,-1/fk) end end
	-- yaw 180 = behind, 90 = right side; height, distance, field of view, aim height
	game:GetService("ContentProvider"):PreloadAsync({ch,cl}) task.wait(3)
	-- yaw 180 = behind, 90 = right side, 0 = front; yaw, height, distance, field of view, aim height
	local SH={} for _,v in {{152,4.6,12.5,60,.9},{90,1.6,19,40,.3},{-28,2.4,17,42,.5}} do for _,w in {"old","new"} do SH[#SH+1]={w.."combo",v,w} end end
	for _,v in {{160,4.2,13,58,.7},{90,1.8,19,42,.2}} do for _,w in {"old","new"} do SH[#SH+1]={w.."run",v,w} end end
	-- set = dash-ends module: sprint > dash > sprint with the katana, air dash > landing > sprint without; old = what the villages still run
	-- set.list = {{name,joint frames,height(t),{view,...}},...}: anything else (air-set.luau)
	if set and set.list then SH={} for _,x in set.list do TK[x[1]]={x[2],nil,false,99,nil,x[3],x[5]~=nil,x[5],x[6]} for _,v in x[4] do SH[#SH+1]={x[1],v,"new"} end end set=nil end
	if set then SH={} local O2={KatanaIdle="104283059867484",Run="74787707658348",SwordRun="84394743740910",DashW="127420035704041"} local C=M.CORE
		for _,w in {"old","new"} do local l
			if w=="new" then l=set.tracks(M,"W","Katana","run",{}) else l={{C.walk,"Core",0,0},{O2.KatanaIdle,"Idle",0,0},{O2.Run,"Movement",0,0,pos=-.43%.4},{O2.SwordRun,"Action",0,0,pos=-.43%.4},{O2.DashW,"Action",.5,.05}} end
			local function sp(t) return t>=.5 and t<.9 and 40 or 32 end local T=M.sim(l,1.7) local Z={0} for i=1,#T do Z[i+1]=Z[i]+sp((i-1)/FPS)/FPS end TK[w.."dash"]={T,Z,true,99}
			if w=="new" then l=set.tracks(M,"W",nil,"airrun",{}) else l={{C.jump,"Core",0,0,.3,.3},{C.fall,"Core",.3,.3,1.35,.15},{C.walk,"Core",1.35,.15},{O2.DashW,"Action",.5,.05},{O2.Run,"Movement",1.35,.18}} end
			T=M.sim(l,1.9) TK[w.."air"]={T,Z,true,99,w=="x",function(t) if t>1.35 then return 0 end local u=t/1.35 return 4*7*u*(1-u) end,true} for i=#Z,#T do Z[i+1]=Z[i]+32/FPS end end
		if shared.KSD then for _,d in {"A","D","S"} do for _,k in {false,"Katana"} do local T=M.sim((set.tracks(M,d,k or nil,"idle",{})),1.7) TK["new"..d..(k and "k" or "")]={T,nil,false,99,nil,nil,not k} SH[#SH+1]={"new"..d..(k and "k" or ""),{165,3.6,13,55,.6},"new"} end end end
		if not shared.KSD then for _,v in {{180,3.6,12.5,55,.6},{90,1.8,17,42,.2},{-25,2.2,15,42,.3}} do for _,w in {"old","new"} do SH[#SH+1]={w.."dash",v,w} end end
		for _,v in {{165,3,16,58,.6},{90,1,22,46,.2}} do for _,w in {"old","new"} do SH[#SH+1]={w.."air",v,w} end end end end
	local n=0 local began,stop=os.clock(),nil local info={}
	local ok,err=pcall(function() for _,q in SH do local T,Z,run,s0=unpack(TK[q[1]]) if not run then Z=nil end local yf,bare=TK[q[1]][6],TK[q[1]][7] local v=q[2] local n0=n for i=1,#T do n+=1 if n<=from or stop then continue end if os.clock()-began>maxs then stop=n-1 continue end if still and not table.find(still,n) then continue end
			local tilt={0,run and math.clamp(1-((i-1)/FPS-s0)/.15,q[3]=="new" and 1 or 0,1) or 0} if s0==99 then tilt={0,(run or TK[q[1]][9]) and 1 or 0} elseif run and q[3]=="old" and (i-1)/FPS>s0+.47 then tilt={0,math.clamp(((i-1)/FPS-s0-.47)/.15,0,1)} end
			local yy=yf and yf((i-1)/FPS) or 0 local root=CF(O+V3(0,3+yy,-50+(Z and Z[i] or 50)))*CFrame.Angles(0,math.pi,0) local l=yy>.01 and 0 or math.max(0,-.02-M.feet(M.fk(M.ROOT,T[i],tilt))) local W=M.fk(root+V3(0,l,0),T[i],tilt)
			for _,b in BN do ch[b].CFrame=W[b] end for d,r in rel do d.CFrame=r[1].CFrame*r[2] end for _,e in tool do e[1].CFrame=bare and far or W.Grip*h.base*e[2] end for an,L in arms do local on=an==TK[q[1]][8] for _,e in L do e[1].CFrame=on and W[e[2]]*e[3] or far end end
			local ctr=root.Position+V3(0,v[5],0) local a=math.rad(v[1]) cam.FieldOfView=v[4] cam.CFrame=CFrame.lookAt(ctr+V3(-math.sin(a)*v[3],v[2],math.cos(a)*v[3]),ctr) cam.Focus=CF(ctr) workspace.CurrentCamera=cam code(n)
			if n%60==0 then workspace:SetAttribute("KuraiCam","slices|"..os.time()) end if still then task.wait(still.wait or 1.2) else H:Wait() H:Wait() end end info[#info+1]=q[1]..v[1]..":"..n0.."-"..n end end)
	if still and still.keep then shared.KRCback=function() workspace.CurrentCamera=old old.CFrame=oldc old.CameraType=Enum.CameraType.Fixed old.FieldOfView=70 game.StarterGui.ShowDevelopmentGui=true f:Destroy() M.free() end return "kept "..tostring(ok)..tostring(err) end
	workspace.CurrentCamera=old old.CFrame=oldc old.CameraType=Enum.CameraType.Fixed old.FieldOfView=70 game.StarterGui.ShowDevelopmentGui=true f:Destroy() M.free()
	return tostring(ok).." "..tostring(err).." stopped at "..tostring(stop).." of "..n.." "..table.concat(info," ")
end
