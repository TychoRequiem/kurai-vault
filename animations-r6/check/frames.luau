-- KuraiGrip frame checker (2026-12-22). Loaded in Studio with ./frames.ps1 + game:GetObjects("rbxasset://kurai/frames.rbxmx"); nothing of it stays in the place.
local M={}
local KP=game:GetService("KeyframeSequenceProvider")
local TS=game:GetService("TweenService")
local AS=game:GetService("AssetService")
local V3,CF,ID=Vector3.new,CFrame.new,CFrame.identity
local FPS=60
M.FPS=FPS
shared.KGF=shared.KGF or {} local cache=shared.KGF
shared.KGW=shared.KGW or {} local wcache=shared.KGW
function M.reset() table.clear(cache) end
function M.folder() local f=game.ServerStorage:FindFirstChild("KuraiGripClips") if not f then f=Instance.new("Folder") f.Name="KuraiGripClips" f.Archivable=false f.Parent=game.ServerStorage end return f end
function M.kfs(id)
	if typeof(id)=="Instance" then return id,id end
	local d=game.ServerStorage:FindFirstChild("KuraiGripClips") d=d and d:FindFirstChild(id)
	if d then return d,d end
	if not id:find("%d%d%d") then id=(game.ReplicatedStorage.DefaultAnims:FindFirstChild(id) or error("no clip "..id)).AnimationId end
	local key=id:match("%d+$") return nil,key
end
function M.load(id)
	local k,key=M.kfs(id) if cache[key] then return cache[key] end
	k=k or KP:GetKeyframeSequenceAsync("rbxassetid://"..key)
	local tr,par,len={},{},0 local fs=k:GetKeyframes() table.sort(fs,function(a,b) return a.Time<b.Time end)
	for _,f in fs do len=math.max(len,f.Time) for _,p in f:GetDescendants() do if p:IsA("Pose") and p.Name~="HumanoidRootPart" then par[p.Name]=p.Parent:IsA("Pose") and p.Parent.Name or "" end if p:IsA("Pose") and p.Weight>0 and p.Name~="HumanoidRootPart" then
		tr[p.Name]=tr[p.Name] or {} table.insert(tr[p.Name],{f.Time,p.CFrame,p.EasingStyle.Name,p.EasingDirection.Name}) end end end
	local marks={} for _,f in fs do for _,x in f:GetMarkers() do marks[#marks+1]={x.Name,f.Time,x.Value} end end
	local c={tr=tr,par=par,len=len,loop=k.Loop,pri=k.Priority.Name,marks=marks,n=#fs,kfs=k} cache[key]=c return c
end
local function ease(s,d,u)
	if s=="Linear" then return u end
	local dir=d=="InOut" and "InOut" or (d=="In" and "Out" or "In")     -- pose easing directions are named the other way round
	return TS:GetValue(u,Enum.EasingStyle[(s=="CubicV2" or s=="Cubic") and "Cubic" or s],Enum.EasingDirection[dir])
end
function M.track(l,t)
	local n=#l if t<=l[1][1] then return l[1][2] end if t>=l[n][1] then return l[n][2] end
	local i=1 while l[i+1][1]<=t+1e-7 do i+=1 if i==n then return l[n][2] end end
	local a,b=l[i],l[i+1] if a[3]=="Constant" then return a[2] end
	return a[2]:Lerp(b[2],ease(a[3],a[4],(t-a[1])/(b[1]-a[1])))
end
function M.sample(c,t) if c.loop and c.len>0 then t=t%c.len end local o={} for n,l in c.tr do o[n]=M.track(l,t) end return o end
M.TILT={0,0}
local J
local function rig()
	local r=game.StarterPlayer.StarterCharacter J={}
	local function j(m) J[#J+1]={m.Part0.Name,m.Part1.Name,m.C0,m.C1:Inverse()} end
	j(r.HumanoidRootPart.RootJoint) for _,n in {"Neck","Right Shoulder","Left Shoulder","Right Hip","Left Hip"} do j(r.Torso[n]) end j(r.Grip.Grip) j(r.LeftGrip.Joint)
end
rig() M.J=J
function M.gy(y) for _,j in J do if j[2]=="Grip" or j[2]=="LeftGrip" then j[3]=CF(0,y,0)*j[3].Rotation end end end
function M.fk(root,tf,tilt)
	tilt=tilt or M.TILT local w={HumanoidRootPart=root}
	for _,j in J do local c0=j[3] if j[2]=="Torso" then c0=c0*CFrame.Angles(math.rad(tilt[2]*14),math.rad(-tilt[1]*22),0) end w[j[2]]=w[j[1]]*c0*(tf[j[2]] or ID)*j[4] end
	return w
end
M.ROOT=CF(0,3,0)
function M.pose(layers,tilt) local tf={} for _,l in layers do for n,c in M.sample(M.load(l[1]),l[2]) do tf[n]=c end end return tf end
---------------------------------------------------------------- weapons: real surface points in Grip space
local OV={Spear={C0=CF(0,2.5,0)*CFrame.Angles(math.pi/2,0,math.pi)},SpecSpear={C0=CF(0,2.5,0)*CFrame.Angles(math.pi/2,0,math.pi)},Mizunoken={C0=CF(.75,.05,0)*CFrame.Angles(0,-math.pi/2,0)},["Nanashaku Jitte"]={C0=CF(1.1,.25,0)*CFrame.Angles(-math.pi,math.pi/2,0)},["Garian Blade"]={C0=CFrame.Angles(-math.pi,0,math.pi/2)}}
local LEFT={Katana2=true,Longsword2=true,Hammer=true}
local function relTree(part)
	local list={{part,ID}} local seen={[part]=true} local js={} local ch=true
	for _,d in part:GetDescendants() do if d:IsA("JointInstance") and d.Part0 and d.Part1 then js[#js+1]=d end end
	while ch do ch=false for _,d in js do local a,b=d.Part0,d.Part1 local r=d.C0*d.C1:Inverse() if seen[b] and not seen[a] then a,b=b,a r=r:Inverse() end
		if seen[a] and not seen[b] then for _,e in list do if e[1]==a then list[#list+1]={b,e[2]*r} seen[b]=true ch=true break end end end end end
	for _,d in part:GetDescendants() do if d:IsA("BasePart") and not seen[d] then list[#list+1]={d,part.CFrame:ToObjectSpace(d.CFrame)} end end
	return list
end
M.relTree=relTree
local function surface(p)     -- points on the part's surface, part space
	local o={} local s=p.Size
	if p:IsA("MeshPart") then
		local ok,m=pcall(function() return AS:CreateEditableMeshAsync(p.MeshContent) end)
		if ok and m then local k=s/p.MeshSize
			for _,f in m:GetFaces() do local v=m:GetFaceVertices(f) local a,b,c=m:GetPosition(v[1])*k,m:GetPosition(v[2])*k,m:GetPosition(v[3])*k
				local n=math.clamp(math.ceil(math.max((a-b).Magnitude,(b-c).Magnitude,(a-c).Magnitude)/.15),1,40) for i=0,n do for j=0,n-i do o[#o+1]=a+(b-a)*(i/n)+(c-a)*(j/n) end end end
			m:Destroy() return o,"mesh" end
		local wm=Instance.new("WorldModel") local q=p:Clone() for _,d in q:GetChildren() do d:Destroy() end q.Anchored=true q.CanQuery=true q.CanCollide=true q.CFrame=ID q.Parent=wm wm.Parent=workspace
		local ax={s.X,s.Y,s.Z} local th=ax[1]<=ax[2] and ax[1]<=ax[3] and 1 or ax[2]<=ax[3] and 2 or 3 local u,v=th%3+1,(th+1)%3+1
		local function mk(a,b,c) local t={0,0,0} t[th]=a t[u]=b t[v]=c return V3(t[1],t[2],t[3]) end
		local nu,nv=math.max(6,math.ceil(ax[u]/.12)),math.max(6,math.ceil(ax[v]/.12))
		for i=0,nu do for j=0,nv do local b,c=(i/nu-.5)*ax[u]*.995,(j/nv-.5)*ax[v]*.995 for _,sg in {-1,1} do
			local h=wm:Raycast(mk(sg*(ax[th]/2+1),b,c),mk(-sg*(ax[th]+2),0,0)) if h then o[#o+1]=h.Position end end end end
		wm:Destroy() if #o>0 then return o,"ray "..p.CollisionFidelity.Name end
	end
	local n=V3(math.ceil(s.X/.2),math.ceil(s.Y/.2),math.ceil(s.Z/.2)) for i=0,n.X do for j=0,n.Y do for k=0,n.Z do if i==0 or j==0 or k==0 or i==n.X or j==n.Y or k==n.Z then o[#o+1]=V3(i/n.X-.5,j/n.Y-.5,k/n.Z-.5)*s end end end end
	return o,"box"
end
M.GUARD={}
function M.weapon(name)
	if wcache[name] then return wcache[name] end
	local t=game.ServerStorage.JutsuTools[name] local W={name=name,hands={},how=""}
	local root=t:FindFirstChild("Equip") or t
	for _,j in root:GetDescendants() do if j:IsA("JointInstance") and j.Name=="GripWeld" and j.Parent:IsA("BasePart") and not j.Parent.Name:find("ORIGINAL") and j.Parent.Name~="Katanaa" then
		local hand=LEFT[j.Parent.Name] and "Left Arm" or "Right Arm" if W.hands[hand] then continue end
		local ov=OV[name] or {} local base=(ov.C1 or j.C1)*(ov.C0 or j.C0):Inverse() local seen,pts={},{}
		for _,e in relTree(j.Parent) do local p=e[1] if p.Transparency<.95 and p.Name~="SheatheMain" and p.Name~="SheatheHilt" then local s,how=surface(p) W.how..=p.Name..":"..how.." " local c=base*e[2]
			for _,q in s do q=c*q local k=V3(q.X//.12,q.Y//.12,q.Z//.12) if not seen[k] then seen[k]=true pts[#pts+1]=q end end end end
		W.hands[hand]={pts=pts,part=j.Parent,base=base}
	end end
	if name=="Kunai" or name=="Tanto" and false then      -- players hold the village model, welded by Equip with VillageKunais.Welds
		local vk=game.ServerStorage.Assets.VillageKunais local g=vk.Welds.GripWeld local part=vk[M.VILLAGE or "Mist"] local base=g.C1*g.C0:Inverse() local s,how=surface(part) local pts={} for _,q in s do pts[#pts+1]=base*q end W.how="village "..how W.hands={["Right Arm"]={pts=pts,part=part,base=base}} end
	if name=="Chakra Blades" then local p={} for _,q in W.hands["Right Arm"].pts do p[#p+1]=V3(-q.X,q.Y,q.Z) end W.hands["Left Arm"]={pts=p} end
	wcache[name]=W return W
end
function M.profile(name) local W=M.weapon(name) local o={name.." "..W.how} for h,d in W.hands do local b={} local lo,hi=99,-99 for _,q in d.pts do local k=math.floor(q.Z*2) lo=math.min(lo,k) hi=math.max(hi,k) local x=b[k] or {9,-9,9,-9} b[k]={math.min(x[1],q.X),math.max(x[2],q.X),math.min(x[3],q.Y),math.max(x[4],q.Y)} end
	local s=h.." n"..#d.pts for k=lo,hi do if b[k] then s..=(" %.1f:%.2f/%.2f,%.2f/%.2f"):format(k/2,b[k][1],b[k][2],b[k][3],b[k][4]) end end o[#o+1]=s end return table.concat(o,"\n") end
---------------------------------------------------------------- measuring one pose
M.GUARD={Katana=-1.05,["Executioner's Blade"]=-2.1,Samehada=-1.2,Spear=-3.4,Scythe=-2.55,["Kiba Blades"]=-1.05,["Mortal Blades"]=-1.05,Kabutowari=-.62,Kunai=-.6,Tanto=-1.05,["Chakra Blades"]=-9,Nuibari=-1.3,["Black Rod"]=-99}
local SZ={Torso=V3(2,2,1),Head=V3(1.2,1.2,1.2),["Right Arm"]=V3(1,2,1),["Left Arm"]=V3(1,2,1),["Right Leg"]=V3(1,2,1),["Left Leg"]=V3(1,2,1)}
M.SZ=SZ
local BODY={"Torso","Head","Right Arm","Left Arm","Right Leg","Left Leg"}
local SH={Torso="T",Head="H",["Right Arm"]="RA",["Left Arm"]="LA",["Right Leg"]="RL",["Left Leg"]="LL"}
-- two: the other hand is on the handle in this clip, so it may touch it
function M.hits(w,W,two,out,cut)
	out=out or {} local g0=M.GUARD[W.name] or -1.05
	for hand,d in W.hands do local g=w[hand=="Right Arm" and "Grip" or "LeftGrip"]
		for _,b in BODY do local rel=w[b]:ToObjectSpace(g) local s=SZ[b]*.5 local x,y,z=s.X,s.Y,s.Z
			local own=b==hand local other=two and (b=="Left Arm" or b=="Right Arm") local worst=0
			for _,p in d.pts do if own and p.Z>g0 then continue end
				local q=rel*p if other and p.Z>g0 and q.Y<-.3 then continue end local k=x-math.abs(q.X) if k>worst then k=math.min(k,y-math.abs(q.Y),z-math.abs(q.Z)) if k>worst then worst=k end end end
			if worst>(out[b] or 0) then out[b]=worst end end
		local low=9 for _,p in d.pts do low=math.min(low,(g*p).Y) end if low<(out.low or 9) then out.low=low end
	end
	return out
end
function M.feet(w) local l=9 for _,b in {"Right Leg","Left Leg"} do local c=w[b] local s=SZ[b]*.5 l=math.min(l,c.Y-math.abs(c.RightVector.Y)*s.X-math.abs(c.UpVector.Y)*s.Y-math.abs(c.LookVector.Y)*s.Z) end return l end
local function ang(a,b) local _,t=a.Rotation:ToObjectSpace(b.Rotation):ToAxisAngle() return math.deg(math.abs(t)) end
M.ang=ang
local JN={"Torso","Head","Right Arm","Left Arm","Right Leg","Left Leg","Grip","LeftGrip"}
M.JN=JN
-- list of local transforms per step -> worst step turn, worst step that stands out from its neighbours
function M.steps(T)
	local r={max=0,jump=0} for _,n in JN do local s={} for i=2,#T do s[i]=ang(T[i-1][n] or ID,T[i][n] or ID) if s[i]>r.max then r.max=s[i] r.maxAt=n r.maxI=i end end
		for i=2,#T do local m,c=0,0 for k=-2,2 do if k~=0 and s[i+k] then m+=s[i+k] c+=1 end end m=c>0 and m/c or 0 local j=s[i]-2.2*m if s[i]>8 and j>r.jump then r.jump=j r.jumpAt=SH[n] or n r.jumpI=i r.jumpS=s[i] end end end
	return r
end
-- scan(clip, opt): opt.w weapon name(s), opt.under layers {{clip},...}, opt.over, opt.tilt, opt.air (no floor), opt.two, opt.phases (all phase pairs of the under clip)
function M.run(name,opt)
	local c=M.load(name) local n=math.max(1,math.floor(c.len*FPS+.5)) local F={}
	for i=0,n do local t=math.min(c.len,i/FPS) local L={} for _,u in opt.under or {} do L[#L+1]={u,t} end L[#L+1]={name,(c.loop and i==n) and c.len-1e-6 or t} for _,u in opt.over or {} do L[#L+1]={u,t} end F[#F+1]={t=t,tf=M.pose(L,opt.tilt)} end
	return F,c
end
local function list(x) return type(x)=="table" and x or {x} end
function M.scan(name,opt)
	local F,c=M.run(name,opt) local worst,own={},{} local low,feet,off={9,0},{9,0},0 local T={}
	for i,f in F do local w=M.fk(M.ROOT,f.tf,opt.tilt) T[i]=f.tf
		for _,wn in list(opt.w) do local h=M.hits(w,M.weapon(wn),opt.two) for b,v in h do if b=="low" then if v<low[1] then low={v,f.t} end elseif v>(worst[b] and worst[b][1] or .02) then worst[b]={v,f.t} end end end
		local fl=M.feet(w) if fl<feet[1] then feet={fl,f.t} end
		for _,g in {"Grip","LeftGrip"} do local x=f.tf[g] if x then local v=x.LookVector off=math.max(off,(x.Position-v*x.Position:Dot(v)).Magnitude) end end end
	local st=M.steps(T) local s="" local bad=0
	for b,v in worst do s..=("%s%.2f@%.2f "):format(SH[b],v[1],v[2]) bad=math.max(bad,v[1]) end
	if not opt.air and low[1]<-.02 then s..=("tip%.2f@%.2f "):format(low[1],low[2]) bad=math.max(bad,-low[1]) end
	if not opt.air and feet[1]<-.02 then s..=("feet%.2f@%.2f "):format(feet[1],feet[2]) bad=math.max(bad,-feet[1]) end
	if off>.02 then s..=("grip off %.2f "):format(off) end
	if st.jump>3 then s..=("JUMP %s %.0fdeg@%.2f "):format(st.jumpAt,st.jumpS,(st.jumpI-1)/FPS) end
	if c.loop then local a,b=M.sample(c,0),M.sample(c,c.len-1e-6) local g=0 for n,x in a do g=math.max(g,ang(x,b[n]),(x.Position-b[n].Position).Magnitude*30) end if g>1 then s..=("LOOP %.1f "):format(g) end end
	return ("%s %.2fs st%.0f %s"):format(name,c.len,st.max,s=="" and "ok" or s),bad,F
end
---------------------------------------------------------------- editing: a clip as 60 fps samples
local function smooth(u) u=math.clamp(u,0,1) return u*u*(3-2*u) end
function M.edit(name)
	local c=M.load(name) local n=math.max(1,math.floor(c.len*FPS+.5)) local E={name=name,c=c,n=n,t={},tr={}}
	for i=0,n do E.t[i]=math.min(c.len,i/FPS) end E.t[n]=c.len
	for j,l in c.tr do local a={} for i=0,n do a[i]=M.track(l,E.t[i]) end E.tr[j]=a end
	return E
end
-- a burst that covers too much in one frame starts a few frames earlier; every pose on and after the contact frame keeps its time
local BJ={"Torso","Head","Right Arm","Left Arm","Right Leg","Left Leg"}
local function warp(E,set,opt)
	local early,cap=opt.early or 5,opt.cap or 30 local mine={} for _,j in set do mine[j]=true end
	local c=E.c local sub=16 local N=E.n*sub local A={[0]=0} local prev=M.sample(c,0)
	for i=1,N do local x=M.sample(c,math.min(c.len-1e-6,i/sub/FPS)) local m=0 for _,j in set do if x[j] then m=math.max(m,ang(prev[j],x[j])) end end A[i]=A[i-1]+m prev=x end
	local a={} local top=0 for i=0,E.n do a[i]=A[i*sub] if i>0 then top=math.max(top,a[i]-a[i-1]) end end
	if top<=cap then return false end
	local function inv(v) local p=0 while p<N and A[p]<v do p+=1 end local lo,hi=A[math.max(0,p-1)],A[p] return (p-1+(hi>lo and (v-lo)/(hi-lo) or 1))/sub end
	local b
	for cc=cap,top,2 do
		b={[E.n]=a[E.n]} for i=E.n-1,0,-1 do b[i]=math.max(a[i],b[i+1]-cc) end
		local m=0 for i=0,E.n do if b[i]>a[i]+.01 then m=math.max(m,inv(b[i])-i) end end
		if m<=early then break end b=nil
	end
	if not b then return false end
	local lag={} for i=-3,E.n+3 do lag[i]=b[i]~=nil and b[i]>a[i]+.01 end
	for _=1,3 do local q={} for i=1,E.n-1 do if lag[i] or ((lag[i+1] or lag[i+2] or lag[i+3]) and not lag[i-1] and not lag[i-2]) then q[i]=math.max(a[i],(b[i-1]+2*b[i]+b[i+1])/4) end end for i,v in q do b[i]=v end end
	for i=0,E.n-1 do if b[i]>a[i]+.01 then local t=inv(b[i])/FPS for j,l in c.tr do if mine[j] or (set==BJ and j~="Grip" and j~="LeftGrip") then E.tr[j][i]=M.track(l,t) end end end end
	return true
end
function M.warp(E,opt)     -- the wrist turns keep their own, longer timing
	opt=opt or {} local r=warp(E,BJ,opt) for _,g in {"Grip","LeftGrip"} do if E.c.tr[g] then r=warp(E,{g},{cap=opt.gcap or 36}) or r end end
	for _,j in opt.smooth or {} do local a=E.tr[j] if a then for _=1,opt.sm or 3 do local q={} for i=1,E.n-1 do q[i]=a[i]:Lerp(a[i-1]:Lerp(a[i+1],.5),.5) end for i,v in q do a[i]=v end end end end
	return r
end
local function comp(E,opt,under,over,i)     -- composite pose of frame i
	local t=E.t[i] local tf={} for _,u in under do for n,c in M.sample(M.load(u),t) do tf[n]=c end end
	for j,a in E.tr do tf[j]=a[i] end for _,u in over do for n,c in M.sample(M.load(u),t) do tf[n]=c end end return tf
end
M.comp=comp
-- cases = list of {w=,under=,over=,tilt=,two=,air=}
function M.lift(E,cases,mode)      -- feet: slide the leg (or the whole body when the clip has no legs) up out of the floor
	local legs=mode=="legs" or (mode==nil and E.tr["Right Leg"]~=nil) local LG={"Right Leg","Left Leg"} local need={} for _,b in LG do need[b]={} for i=0,E.n do need[b][i]=0 end end local any=0
	for _,o in cases do if o.air then continue end for i=0,E.n do local tf=comp(E,o,o.under or {},o.over or {},i) local w=M.fk(M.ROOT,tf,o.tilt)
		for _,b in LG do local c=w[b] local s=SZ[b]*.5 local y=c.Y-math.abs(c.RightVector.Y)*s.X-math.abs(c.UpVector.Y)*s.Y-math.abs(c.LookVector.Y)*s.Z if y<-.005 then need[b][i]=math.max(need[b][i],-y+.004) any=math.max(any,-y) end end end end
	if any==0 then return 0 end
	if not legs then for i=0,E.n do need["Right Leg"][i]=math.max(need["Right Leg"][i],need["Left Leg"][i]) end end
	for _,b in legs and LG or {"Right Leg"} do local a=need[b] local k={} local n=E.n
		local function at(q,i) if E.c.loop then return q[i%n] end return q[math.clamp(i,0,n)] end
		for i=0,n do local m=0 for z=-3,3 do m=math.max(m,at(a,i+z)) end k[i]=m end
		local s={} for i=0,n do local m=0 for z=-3,3 do m+=at(k,i+z) end s[i]=m/7 end
		if E.c.loop then s[n]=s[0] end
		local o=cases[1]
		for i=0,n do if s[i]>0 then
			if legs then local tf=comp(E,o,o.under or {},o.over or {},i) local w=M.fk(M.ROOT,tf,o.tilt) local j for _,x in J do if x[2]==b then j=x end end
				if not E.tr[b] then E.tr[b]={} for q=0,n do E.tr[b][q]=comp(E,o,o.under or {},o.over or {},q)[b] or ID end end
				local base=w.Torso*j[3] E.tr[b][i]=CF(base:VectorToObjectSpace(V3(0,s[i],0)))*E.tr[b][i]
			else local base=M.ROOT*J[1][3] E.tr.Torso[i]=CF(base:VectorToObjectSpace(V3(0,s[i],0)))*E.tr.Torso[i] end end end
	end
	return any
end
-- the handle has to run through the fist: drop the part of the grip offset that is not along the handle
function M.fist(E) local m=0 for _,g in {"Grip","LeftGrip"} do local a=E.tr[g] if a then for i=0,E.n do local x=a[i] local v=x.LookVector local al=x.Position:Dot(v) m=math.max(m,(x.Position-v*al).Magnitude) a[i]=CF(v*al)*x.Rotation end end end return m end
local DIR={} for x=-1,1 do for y=-1,1 do for z=-1,1 do if x~=0 or y~=0 or z~=0 then DIR[#DIR+1]=V3(x,y,z).Unit end end end end
local function bad(E,o,i,tf0)
	local tf=tf0 or comp(E,o,o.under or {},o.over or {},i) local w=M.fk(M.ROOT,tf,o.tilt) local m,wh=0,nil
	for _,wn in list(o.w) do local h=M.hits(w,M.weapon(wn),o.two) for b,v in h do if b=="low" then if not o.air and -v>m then m=-v wh="floor" end elseif v>m then m=v wh=b end end end
	return m,wh
end
M.bad=bad
-- contacts: one small constant turn per contact, eased in and out over a few frames
local function rot(j,cur,dR) local r=dR*cur.Rotation if j=="Grip" or j=="LeftGrip" then return CF(r.LookVector*cur.Position:Dot(cur.LookVector))*r end return CF(cur.Position)*r end
function M.clear(E,cases,opt)
	opt=opt or {} local lim=.01 local log={} local n=E.n local R=opt.ramp or 6 local skip={}
	for pass=1,opt.passes or 8 do
		local v,who,peak,pw={},{},0,nil
		for i=0,n do v[i]=0 for ci,o in cases do local m,wh=bad(E,o,i) if m>v[i] then v[i]=m who[i]=wh end end if v[i]>peak and not skip[i] then peak=v[i] pw=i end end
		task.wait()
		if peak<=.012 then break end
		local a,b=pw,pw while a>0 and (v[a-1]>lim or (a>1 and v[a-2]>lim) or (a>2 and v[a-3]>lim)) do a-=1 end while b<n and (v[b+1]>lim or (b<n-1 and v[b+2]>lim) or (b<n-2 and v[b+3]>lim)) do b+=1 end
		if E.c.loop then a,b=0,n end
		local function wt(i) if i>=a and i<=b then return 1 end return i<a and smooth(1-(a-i)/R) or smooth(1-(i-b)/R) end
		local lo,hi=math.max(0,a-R),math.min(n,b+R)
		local best local js=opt.joints or {"Grip","LeftGrip","Left Arm","Right Arm","Head"}
		local order={pw} for i=a,b do if i~=pw then order[#order+1]=i end end for i=lo,hi do if i<a or i>b then order[#order+1]=i end end
		local pre={} for i=lo,hi do pre[i]=math.max(lim,(i<a or i>b) and v[i] or 0) end
		local base={} for ci,o in cases do base[ci]={} for i=lo,hi do base[ci][i]=comp(E,o,o.under or {},o.over or {},i) end end
		for mag=2,opt.max or 70,2 do
			for _,j in js do for _,dv in DIR do
				local ok=true
				for _,i in order do local w=wt(i) if w>0 then local dR=CFrame.fromAxisAngle(dv,math.rad(mag*w))
					for ci,o in cases do local tf=table.clone(base[ci][i]) local cur=tf[j] or ID tf[j]=rot(j,cur,dR)
						if bad(E,o,i,tf)>pre[i]+.001 then ok=false break end end end if not ok then break end end
				if ok then best={j,dv,mag} break end end if best then break end end
			if best then break end if mag%6==0 then task.wait() end end
		if not best then      -- no single turn clears it all: take the one that helps most and go on from there
			local cb=peak*.7 for mag=6,opt.max or 60,6 do task.wait() for _,j in js do for _,dv in DIR do local cost=0
				for _,i in order do local w=wt(i) if w>0 then local dR=CFrame.fromAxisAngle(dv,math.rad(mag*w)) for ci,o in cases do local tf=table.clone(base[ci][i]) local cur=tf[j] or ID tf[j]=rot(j,cur,dR) cost=math.max(cost,(bad(E,o,i,tf))) end if cost>=cb then break end end end
				if cost<cb then cb=cost best={j,dv,mag} end end end end
		end
		if not best and opt.pairs then      -- both arms or both wrists at once
			local cb=peak*.6 for _,pr in opt.pairs do for mag=10,60,10 do task.wait() for _,d1 in DIR do for _,d2 in DIR do local cost=0
				for _,i in order do local w=wt(i) if w>0 then for ci,o in cases do local tf=table.clone(base[ci][i]) for q=1,2 do local cur=tf[pr[q]] or ID tf[pr[q]]=rot(pr[q],cur,CFrame.fromAxisAngle(q==1 and d1 or d2,math.rad(mag*w))) end cost=math.max(cost,(bad(E,o,i,tf))) end if cost>=cb then break end end end
				if cost<cb-.01 then cb=cost best={pr[1],d1,mag,pr[2],d2} end end end if cb<=.011 then break end end if cb<=.011 then break end end
		end
		if not best then log[#log+1]=("NOFIX %.2f %s@%.2f"):format(peak,tostring(who[pw]),pw/FPS) for i=a,b do skip[i]=true end continue end
		local j,mag=best[1],best[3]
		for q=1,best[4] and 2 or 1 do local j,dv=best[q==1 and 1 or 4],best[q==1 and 2 or 5]
			if not E.tr[j] then local x={} for i=0,n do x[i]=comp(E,cases[1],cases[1].under or {},cases[1].over or {},i)[j] or ID end E.tr[j]=x end
			for i=lo,hi do local w=wt(i) local cur=E.tr[j][i] E.tr[j][i]=rot(j,cur,CFrame.fromAxisAngle(dv,math.rad(mag*w))) end end
		log[#log+1]=("%s %ddeg@%.2f(%s%.2f)"):format(j,mag,pw/FPS,tostring(who[pw]),peak)
	end
	return table.concat(log,", ")
end
-- samples -> KeyframeSequence in ServerStorage.KuraiGripClips, thinned to the fewest linear keys
local STD={Torso="HumanoidRootPart",Head="Torso",["Right Arm"]="Torso",["Left Arm"]="Torso",["Right Leg"]="Torso",["Left Leg"]="Torso",Grip="Right Arm",LeftGrip="Left Arm"}
function M.save(E,name,prio)
	local c=E.c local n=E.n if c.loop then for _,a in E.tr do a[n]=a[0] end end
	local keep={[0]=true,[n]=true} for _,m in c.marks do keep[math.clamp(math.floor(m[2]*FPS+.5),0,n)]=true end
	local function split(a,b) if b-a<2 then return end local wi,wv=nil,1 for i=a+1,b-1 do local u=(E.t[i]-E.t[a])/(E.t[b]-E.t[a]) for _,q in E.tr do local x=q[a]:Lerp(q[b],u) local e=math.max(ang(x,q[i])/.3,(x.Position-q[i].Position).Magnitude/.005) if e>wv then wv=e wi=i end end end if wi then keep[wi]=true split(a,wi) split(wi,b) end end
	local ks={} for i in keep do ks[#ks+1]=i end table.sort(ks) for x=1,#ks-1 do split(ks[x],ks[x+1]) end ks={} for i in keep do ks[#ks+1]=i end table.sort(ks)
	local k=Instance.new("KeyframeSequence") k.Name=name k.Loop=c.loop k.Priority=prio or Enum.AnimationPriority[c.pri]
	for _,i in ks do local f=Instance.new("Keyframe") f.Time=E.t[i] local made={}
		local function pose(j) if made[j] then return made[j] end local p=Instance.new("Pose") p.Name=j made[j]=p
			if E.tr[j] then p.CFrame=E.tr[j][i] p.Weight=1 p.EasingStyle=Enum.PoseEasingStyle.Linear else p.Weight=0 end
			if j=="HumanoidRootPart" or (not STD[j] and (c.par[j] or "")=="") then p.Parent=f else p.Parent=pose(STD[j] or c.par[j]) end return p end
		pose("HumanoidRootPart") for j in E.tr do pose(j) end
		for _,m in c.marks do if math.clamp(math.floor(m[2]*FPS+.5),0,n)==i then local x=Instance.new("KeyframeMarker") x.Name=m[1] x.Value=m[3] or "" x.Parent=f end end
		f.Parent=k end
	local fo=M.folder() local old=fo:FindFirstChild(name) if old then cache[old]=nil old:Destroy() end k.Parent=fo return k,#ks
end
-- one frame that stands out: spread it over its neighbours
function M.dejump(E)
	for r=1,14 do local T={} for i=0,E.n do T[i+1]={} for j,a in E.tr do T[i+1][j]=a[i] end end local st=M.steps(T) if st.jump<=2.5 then return r-1 end
		local j for _,x in JN do if (SH[x] or x)==st.jumpAt then j=x end end local a=E.tr[j] local k=st.jumpI-1 local q={}
		for i=math.max(0,k-3),math.min(E.n,k+2) do q[i]=i==0 and a[0]:Lerp(a[1],.5) or i==E.n and a[i] or a[i]:Lerp(a[i-1]:Lerp(a[i+1],.5),.5) end for i,v in q do a[i]=v end end
	return 14
end
-- the whole repair of one clip, always from the live asset; result in ServerStorage.KuraiGripClips under the same name
function M.fix(name,cases,op)
	op=op or {} local fo=M.folder() local E=op.keep and M.edit(name) if fo:FindFirstChild(name) then cache[fo[name]]=nil fo[name]:Destroy() end
	E=E or M.edit(op.from or name) local s="" if op.warp then s=M.warp(E,op) and "warp " or "" end if op.tail then M.tail(E,table.unpack(op.tail)) end if op.head then M.head(E,table.unpack(op.head)) end local f=M.fist(E) if f>.01 then s..=("fist%.2f "):format(f) end
	local l=M.lift(E,cases,op.lift) if l>0 then s..=("lift%.2f "):format(l) end if cases[1].w then s..=M.clear(E,cases,op) end M.lift(E,cases,op.lift)
	if op.warp then local d=M.dejump(E) if d>0 then s..=" dejump"..d.." " s..=M.clear(E,cases,op) end end
	M.fist(E) local _,n=M.save(E,name,op.prio) local r="" for i,c in cases do if c.w then local x=M.scan(name,c) if not x:find("ok$") then r..=" !c"..i.." "..x:sub(#name+1) end end end
	return ("%s k%d %s%s"):format(name,n,s,r=="" and " OK" or r)
end
---------------------------------------------------------------- transitions: several tracks with fades and priorities, stepped at 60 fps
-- track = {clip, priority, start, fadeIn, stop, fadeOut, pos=start position, rate=, ev={{time,"rate"/"pos",value or function(all tracks)}}}
local PR={Core=0,Idle=1,Movement=2,Action=3,Action2=4,Action3=5,Action4=6}
function M.sim(tracks,dur,tilt)
	local S={} for k,d in tracks do S[k]={d=d,c=M.load(d[1]),w=0,pos=d.pos or 0,rate=d.rate or 1,on=false} end
	local T={} local dt=1/FPS
	for f=0,math.floor(dur*FPS+.5) do local t=f*dt
		for _,s in S do local d=s.d
			if not s.on and not s.done and t>=d[3]-1e-6 then s.on=true s.w=(d[4] or 0)<=0 and 1 or 0 s.t0=t
			elseif s.on then
				s.pos+=s.rate*dt if s.c.loop then s.pos%=math.max(s.c.len,1e-6) elseif s.pos>=s.c.len then s.pos=s.c.len if not s.out then s.out=.1 end end
				if d[5] and t>=d[5]-1e-6 and not s.out then s.out=d[6] or .1 if d.freeze then s.rate=0 end end
				if s.out then if s.outw==nil then s.outw=math.max(s.w,1e-3) end s.w-=s.outw*dt/math.max(s.out,dt) if s.w<=0 then s.w=0 s.on=false s.done=true end
				elseif s.w<1 then s.w=math.min(1,s.w+dt/math.max(d[4],dt)) end
			end
			for _,e in d.ev or {} do if s.on and not e.d and t>=e[1]-1e-6 then e.d=true local v=e[3] if type(v)=="function" then v=v(S) end s[e[2]=="pos" and "pos" or "rate"]=v end end
		end
		local tf={} local left={} local P={} for _,s in S do if s.on and s.w>0 then P[#P+1]={PR[s.d[2]],s.w,M.sample(s.c,s.c.loop and s.pos or math.min(s.pos,s.c.len))} end end
		local acc={}
		for pr=6,0,-1 do for _,j in JN do local W=0 local pose for _,x in P do if x[1]==pr and x[3][j] then W+=x[2] pose=pose and pose:Lerp(x[3][j],x[2]/W) or x[3][j] end end
			if pose then local l=left[j] or 1 if l>0 then local a=math.min(1,W)*l acc[j]=acc[j] or {} table.insert(acc[j],{pose,a}) left[j]=l-a end end end end
		for j,l in acc do local r=left[j] if r>1e-4 then l[#l+1]={ID,r} end local W,pose=0,nil for _,x in l do W+=x[2] pose=pose and pose:Lerp(x[1],x[2]/W) or x[1] end tf[j]=pose end
		T[#T+1]=tf end
	return T,S
end
-- judge a blended stretch: worst contact per step, worst step turn, steps that stand out
function M.judge(T,opt)
	local st=M.steps(T) local worst,own={},"" local low,feet={9,0},{9,0}
	for i,tf in T do local tl=type(opt.tilt)=="function" and opt.tilt((i-1)/FPS) or opt.tilt local w=M.fk(M.ROOT,tf,tl) local air=opt.air==true or type(opt.air)=="function" and opt.air((i-1)/FPS)
		for _,wn in list(opt.w) do for b,v in M.hits(w,M.weapon(wn),opt.two) do if b=="low" then if not air and v<low[1] then low={v,(i-1)/FPS} end elseif v>(worst[b] and worst[b][1] or .02) then worst[b]={v,(i-1)/FPS} end end end
		if not air then local fl=M.feet(w) if fl<feet[1] then feet={fl,(i-1)/FPS} end end end
	local s,m="",0 for b,v in worst do s..=("%s%.2f@%.2f "):format(SH[b],v[1],v[2]) m=math.max(m,v[1]) end if low[1]<-.02 then s..=("tip%.2f@%.2f "):format(low[1],low[2]) m=math.max(m,-low[1]) end if feet[1]<-.02 then s..=("feet%.2f@%.2f "):format(feet[1],feet[2]) end
	if st.jump>3 then s..=("JUMP %s %.0f@%.2f "):format(st.jumpAt,st.jumpS,(st.jumpI-1)/FPS) end
	return m,st,("st%.0f(%s@%.2f) %s"):format(st.max,SH[st.maxAt] or tostring(st.maxAt),((st.maxI or 1)-1)/FPS,s=="" and "ok" or s),feet[1]
end
-- carry variants: roll the weapon about its own length (phi) and swing it outwards (psi); same trailing direction, another way for the wrist to get there
function M.turn(E,phi,psi,under,tilt,elv)
	for i=0,E.n do local tf=M.comp(E,nil,under,{},i) local w=M.fk(M.ROOT,tf,tilt)
		for k,g in {"Grip","LeftGrip"} do if E.tr[g] then local sg=k==1 and 1 or -1 local arm=w[k==1 and "Right Arm" or "Left Arm"].Rotation*(g=="Grip" and J[7] or J[8])[3].Rotation local cur=E.tr[g][i]
			local wr=arm*cur.Rotation local side=wr.LookVector:Cross(Vector3.yAxis).Unit wr=CFrame.Angles(0,math.rad(sg*psi),0)*CFrame.fromAxisAngle(side,math.rad(elv or 0))*wr*CFrame.Angles(0,0,math.rad(sg*phi))
			E.tr[g][i]=CF(cur.Position)*(arm:Inverse()*wr) end end end
end
function M.strip(E,js) for _,j in js do E.tr[j]=nil end end
-- hold variants: hands moved in torso space (side out, up, forward)
function M.shift(E,out,up,fwd,which) for k,b in {"Right Arm","Left Arm"} do if E.tr[b] and (not which or which==b) then local base for _,x in J do if x[2]==b then base=x[3] end end local sg=k==1 and 1 or -1 for i=0,E.n do E.tr[b][i]=CF(base:VectorToObjectSpace(V3(sg*out,up,-fwd)))*E.tr[b][i] end end end end
-- the four times a weapon goes between hold and carry
M.CORE={idle="139911171538678",walk="110264018267877",jump="70369139763525",fall="106494178352219"}
function M.ways(hold,carry,w,two)
	local C=M.CORE local function with(l) local x=hold and {{hold,"Idle",0,0}} or {} for _,v in l do x[#x+1]=v end return x end
	local m,sum,det,js=0,0,"",0 local function put(n,T,op) op.w=w op.two=two local a,st,s=M.judge(T,op) m=math.max(m,a) sum+=a js=math.max(js,st.jump) det..=("%s%.2f "):format(n,a) end
	for _,p in {0,.2} do
	put("hr",M.sim(with{{C.idle,"Core",0,0,.1,.15},{C.walk,"Core",.1,.15},{"Run","Movement",.12,.18,pos=p},{carry,"Action",.12,.12,pos=p}},.5),{tilt={0,.5}})
	put("rj",M.sim(with{{C.jump,"Core",.1,.1},{"Run","Movement",0,0,.1,.2,pos=p},{carry,"Action",0,0,.1,.3,pos=p}},.6),{tilt={0,1},air=true})
	put("rs",M.sim(with{{C.idle,"Core",.1,.2},{"Run","Movement",0,0,.1,.2,pos=p},{carry,"Action",0,0,.1,.3,pos=p}},.6),{tilt={0,.4}}) end
	put("di",M.sim(with{{C.idle,"Core",0,0},{"DashW","Action2",.1,.1,.5,.22},{carry,"Action3",.1,M.IN or .05,.5,.3}},.95),{tilt={0,.6}})
	return m,sum,det,js
end
-- the full list: every clip with every weapon that plays it, on its own hold. visit(clip,weapon,opt) per check
local kw={"Katana","Uchiha Sword","Bone Sword","Masamune","Omoi Blade"} local bk={"Samehada","Hashirama's Long Sword","Gunbai","Cloud Cutter","Nanashaku Jitte","World Blade","Mizunoken","Sword Of Kusanagi","Hiramekarei","Cleaver","Durendal"} local rod={"Black Rod","Mercury Rod"} local ex={"Executioner's Blade"}
M.HOLDS={{"KatanaIdle","SwordRun",{"Katana","Uchiha Sword","Bone Sword","Masamune","Omoi Blade","Black Rod","Mercury Rod"},true,.12},{"BigSwordIdle","BigSwordRun",{"Executioner's Blade","Samehada","Spear","Nuibari","Dragonslayer","Garian Blade","World Blade","Mizunoken","Sword Of Kusanagi","Nanashaku Jitte","Hashirama's Long Sword","Gunbai","Cleaver","Cloud Cutter","Hiramekarei","Greatsword","Ragnarok"},true,.05},
	{"BroadIdle","BroadRun",{"Honey Dipper","Crystal Keyblade"},true,.05},{"ScytheIdle","ScytheRun",{"Scythe","Durendal"},true,.12},{"YoneIdle","KibaBladesRun",{"Kiba Blades","Mortal Blades","Chakra Longswords","Snowflake Chakrams"},false,.12},{"KabutowariIdle","KabutowariRun",{"Kabutowari"},false,.05},{nil,"KunaiRun",{"Kunai","Tanto"},false,.12},{nil,"ChakraBladesRun",{"Chakra Blades"},false,.12}}
function M.each(visit)
	local I="139911171538678" local K,B,Y,S,Kb={I,"KatanaIdle"},{I,"BigSwordIdle"},{I,"YoneIdle"},{I,"ScytheIdle"},{I,"KabutowariIdle"}
	local n=0 local function chk(nm,w,u,x) for _,ww in type(w)=="table" and w or {w} do n+=1 local op={w=ww,under=u} for k,v in x or {} do op[k]=v end visit(nm,ww,op) if n%4==0 then task.wait() end end end
	local T={two=true} local TA={two=true,air=true} local A={air=true}
	local hv={"Executioner's Blade","Spear","Garian Blade","Nuibari"}
	for i=0,4 do chk("Katana"..i,kw,K,T) chk("KatanaAir"..i,kw,K,TA) chk("KatanaAir"..i,rod,K,TA) chk("HeavyBlade"..i,ex,B,T) for _,w in bk do chk("HeavyBlade"..i,w,w=="Durendal" and S or B,T) chk("HeavyAir"..i,w,w=="Durendal" and S or B,TA) end chk("HeavyAir"..i,hv,B,TA) chk("HeavyAir"..i,"Scythe",S,TA)
		chk("HimRelease"..i,"Kiba Blades",Y) chk("Longsword"..i,"Chakra Longswords",Y) chk("DualAir"..i,{"Kiba Blades","Chakra Longswords"},Y,A) chk("Kabutowari"..i,"Kabutowari",Kb) chk("KabutowariAir"..i,"Kabutowari",Kb,A)
		chk("Kunai"..i,{"Kunai","Tanto"},{I}) chk("KunaiAir"..i,{"Kunai","Tanto","Chakra Blades"},{I},A) chk("KunaiAir"..i,"Snowflake Chakrams",Y,A) chk("ChakraBlades"..i,"Chakra Blades",{I}) chk("ChakraBlades"..i,"Snowflake Chakrams",Y) chk("Nuibari"..i,"Nuibari",B,T) chk("Scythe"..i,"Scythe",S,T) chk("Scythe"..i,{"Spear","Garian Blade"},B,T) chk("KStaff"..i,rod,K,T) end
	for _,c in {"KatanaHeavy","KDrawCut","KSpinSlash"} do chk(c,kw,K,T) end chk("KAirStrike",kw,K,TA) for _,c in {"KatanaBlock","KatanaBlockee","KatanaCounter","77702260920448","126540497695814","Recoil"} do chk(c,kw,K,T) chk(c,bk,B,T) chk(c,rod,K,T) end
	chk("KStaffHeavy",rod,K,T) chk("HeavyBladeHeavy",ex,B,T) chk("SameCounter",{"Executioner's Blade","Samehada"},B,T) chk("Block",{"Kunai","Tanto","Chakra Blades"},{I}) chk("Block","Kabutowari",Kb) chk("KunaiCounter",{"Kunai","Tanto"},{I})
	for _,h in M.HOLDS do if h[1] then for _,u in {M.CORE.jump,M.CORE.fall} do chk(h[1],h[3],{u},{two=h[4],air=true}) end chk(h[1],h[3],{I},{two=h[4]}) for _,w in {{"110264018267877",{0,1}},{"91129937599374",{0,-1}},{"78114744259314",{-1,0}},{"86474377771318",{1,0}}} do chk(h[1],h[3],{w[1]},{two=h[4],tilt=w[2]}) end end
		chk("Run",h[3],{M.CORE.walk},{over={h[2]},two=h[4],tilt={0,1}}) for _,d in {{"DashW",{0,1}},{"DashWL",{0,1}},{"DashA",{-1,0}},{"DashD",{1,0}}} do chk(d[1],h[3],{I},{over={h[2]},two=h[4],tilt=d[2]}) end chk("DashSArmed",h[3],h[1] and {I,h[1]} or {I},{two=h[4],tilt={0,-1}}) end
	return n
end
function M.full() local o={} local n=M.each(function(nm,ww,op) local ok,s=pcall(M.scan,nm,op) if not ok or not s:find("ok%s*$") then o[#o+1]=ww.." "..tostring(s) end end) return n.." checks, "..#o.." fail\n"..table.concat(o,"\n") end
function M.allways() local o={} for _,t in M.HOLDS do for _,w in t[3] do M.IN=t[5] local m,_,det,js=M.ways(t[1],t[2],{w},t[4]) o[#o+1]=("%s %s j%.0f"):format(w,m<=.02 and "ok" or det,js) task.wait() end end return table.concat(o," | ") end
-- cut chains. set={light prefix,heavy or nil,air?}; fades as in CombatCore / the Light scripts
M.SWAP=.15
M.SETS={{"Katana","KatanaHeavy","KatanaBlock","KatanaIdle","SwordRun",{"Katana","Uchiha Sword","Masamune","Omoi Blade","Bone Sword"},true,.45},{"HeavyBlade","HeavyBladeHeavy","KatanaBlock","BigSwordIdle","BigSwordRun",ex,true,.6},{"HeavyBlade",nil,"KatanaBlock","BigSwordIdle","BigSwordRun",{"Samehada","Gunbai","Nanashaku Jitte","World Blade","Sword Of Kusanagi"},true,.45,1.33},
	{"Nuibari",nil,"KatanaBlock","BigSwordIdle","BigSwordRun",{"Nuibari"},true,.45},{"KStaff","KStaffHeavy","KatanaBlock","KatanaIdle","SwordRun",rod,true,.45},{"Scythe",nil,"KatanaBlock","ScytheIdle","ScytheRun",{"Scythe"},true,.45},{"HimRelease",nil,"KatanaBlock","YoneIdle","KibaBladesRun",{"Kiba Blades"},false,.45},{"Longsword",nil,"KatanaBlock","YoneIdle","KibaBladesRun",{"Chakra Longswords"},false,.45},
	{"Kabutowari",nil,"Block","KabutowariIdle","KabutowariRun",{"Kabutowari"},false,.45},{"Kunai",nil,"Block",nil,"KunaiRun",{"Kunai","Tanto"},false,.45},{"ChakraBlades",nil,"Block",nil,"ChakraBladesRun",{"Chakra Blades"},false,.45}}
function M.chains(only) local o={} for _,s in M.SETS do if only and not only[s[1]] then continue end
	local pre,hv,bl,h,r,ws,two,rc,sp=table.unpack(s,1,9) local C=M.CORE local agg,ord={},{}
	local function with(l) local x=h and {{h,"Idle",0,0}} or {} for _,v in l do x[#x+1]=v end return x end
	local function put(k,T,op) op.w=ws op.two=two local m,st,t=M.judge(T,op) local a=agg[k] if not a then a={m=0,j=0,mx=0,s=""} agg[k]=a ord[#ord+1]=k end a.mx=math.max(a.mx,st.max) if m>.02 and m>a.m+.005 or st.jump>3 and st.jump>a.j+1 then a.s=t end a.m=math.max(a.m,m) a.j=math.max(a.j,st.jump) end
	local T1=.12 local q=sp or 1
	for _,p in {0,.1,.2,.3} do local function run(RF) return {{C.walk,"Core",0,0,.1,.2},{C.idle,"Core",.1,.2},{"Run","Movement",0,0,.1,RF,pos=p},{r,"Action",0,0,.1,RF,pos=p}} end local tl=function(t) return {0,math.clamp((.25-t)/.15,0,1)} end
		local x=run(.1) x[5]={pre.."0","Action",.1,.08,rate=sp or .5,pos=.08,ev={{.26,"rate",sp or 1}}} put("run>cut1",M.sim(with(x),1.2),{tilt=tl}) if bl then x=run(M.RUNOUT or .05) x[5]={bl,"Action",.1,M.BIN or .1} if r=="SwordRun" then x[4][5]=.16 x[4][6]=.1 x[6]={"SwordRunOut","Action4",.1,.03,rate=1.6} elseif r=="KunaiRun" then x[6]={"RunBlock","Action4",.1,.03} end put("run>block",M.sim(with(x),.5),{tilt=tl}) end end
	for i=0,4 do local len=M.load(pre..i).len/q local g0=i<4 and rc or 1
		if i<4 then for _,g in {rc,rc+.05,rc+.15} do put("cut>cut",M.sim(with{{C.idle,"Core",0,0},{pre..i,"Action",.05,M.CIN or .08,.05+g,.08,rate=sp},{pre..(i+1),"Action",.05+g,.08,rate=sp}},.05+g+.5),{}) end end
		put("cut>hold",M.sim(with{{C.idle,"Core",0,0},{pre..i,"Action",.05,.08,rate=sp}},1.3),{})
		for _,g in i<4 and {rc,rc+.08} or {} do local rem=(len-g)*q if rem<=.02 then continue end local e=.05+g
			put("cut>run",M.sim(with{{C.idle,"Core",0,0,e,.15},{pre..i,"Action",.05,.08,e+T1,.15,rate=sp,ev={{e,"rate",rem/(T1+.01)},{e+T1,"rate",0}}},{C.walk,"Core",e,.15},{"Run","Movement",e,.18},{r,"Action",e+T1,.12},{r=="SwordRun" and "SwordRunIn" or "Run",r=="SwordRun" and "Action4" or "Movement",e+(r=="SwordRun" and T1 or 0),r=="SwordRun" and .05 or .18}},e+.5),{tilt=function(t) return {0,math.clamp((t-e)/.15,0,1)} end}) end task.wait() end
	if hv then for i=0,3 do put("cut>heavy",M.sim(with{{C.idle,"Core",0,0},{pre..i,"Action",.05,.08,rc+.05,.08},{hv,"Action",rc+.05,.1}},2),{}) end end
	if bl then put("hold>block>hold",M.sim(with{{C.idle,"Core",0,0},{bl,"Action",.05,.1,.5,.1}},.8),{}) end
	if h then for p=0,2,.5 do local S=M.sim({{C.idle,"Core",0,0,pos=p},{h,"Idle",0,h=="BigSwordIdle" and .05 or M.SWAP}},.5) for _=1,3 do table.remove(S,1) end put("swap>hold",S,{}) end end
	for _,k in ord do local a=agg[k] o[#o+1]=("%s/%s %s %s j%.0f max%.0f %s"):format(pre,ws[1],k,a.m<=.02 and "ok" or ("%.2f"):format(a.m),a.j,a.mx,a.s) end end
	return table.concat(o,"\n") end
-- the recovery inside the clip: from second a to second b every joint goes over into the hold pose, one unbroken turn, no flip; head>0: the first frames leave from the hold
local function route(A,H,prev)      -- turn A -> H as axis*angle, on the same side as the frame before
	local ax,an=(A.Rotation:Inverse()*H.Rotation):ToAxisAngle() local v=ax*an
	if prev then local two=ax*(an-2*math.pi) if (two-prev).Magnitude<(v-prev).Magnitude then v=two end end return v
end
function M.head(E,from,t,n,hold) local H=M.sample(M.load(from),t) local G=M.pose({{M.CORE.idle,0},hold and {hold,0} or {M.CORE.idle,0}}) for j,l in E.tr do local h=H[j] or ID
		local v0=route(G[j] or ID,h) if v0.Magnitude>math.rad(M.FAR or 40) then h=CF(h.Position)*(G[j] or ID).Rotation*CFrame.fromAxisAngle(v0.Unit,math.rad(M.FAR or 40)) end local pv for i=n,0,-1 do local u=smooth(1-i/n) local v=route(l[i],h,pv) pv=v local an=v.Magnitude local r=an>1e-4 and CFrame.fromAxisAngle(v/an,an*u) or ID l[i]=CF(l[i].Position:Lerp(h.Position,u))*l[i].Rotation*r end end end
function M.tail(E,hold,a,b,head)
	local c=E.c local n0=E.n local n1=math.max(n0,math.floor(b*FPS+.5)) if n1>n0 then for _,l in E.tr do for i=n0+1,n1 do l[i]=l[n0] end end for i=n0,n1 do E.t[i]=i/FPS end E.n=n1 local c2=table.clone(c) c2.len=n1/FPS E.c=c2 end
	local under={M.CORE.idle,hold} local H=M.pose({{M.CORE.idle,0},hold and {hold,0} or {M.CORE.idle,0}})
	local ia=math.floor(a*FPS+.5) local ib=math.floor(b*FPS+.5)
	for j,l in E.tr do local h=H[j] or ID
		local pv for i=ia,E.n do local u=smooth((i-ia)/(ib-ia)) local v=route(l[i],h,pv) pv=v local an=v.Magnitude local r=an>1e-4 and CFrame.fromAxisAngle(v/an,an*u) or ID l[i]=CF(l[i].Position:Lerp(h.Position,u))*l[i].Rotation*r end
		if head and head>0 then pv=nil for i=head,0,-1 do local u=smooth(1-i/head) local v=route(l[i],h,pv) pv=v local an=v.Magnitude local r=an>1e-4 and CFrame.fromAxisAngle(v/an,an*u) or ID l[i]=CF(l[i].Position:Lerp(h.Position,u))*l[i].Rotation*r end end
	end
end
-- every cut with its warp, its recovery into its own hold and the contact repair
function M.cuts(only) local o={} local I=M.CORE.idle local K,B,Y,S,Kb={I,"KatanaIdle"},{I,"BigSwordIdle"},{I,"YoneIdle"},{I,"ScytheIdle"},{I,"KabutowariIdle"} local DA=game.ReplicatedStorage.DefaultAnims
	local P={{"Right Arm","Left Arm"},{"Grip","LeftGrip"}}
	local function src(n) return DA[n]:GetAttribute("OldIdFrames") or DA[n].AnimationId end
	local L={Katana={"Katana",{{kw,K}},"KatanaIdle",{.36,.7,.52,.9},true},HeavyBlade={"HeavyBlade",{{ex,B},{bk,B}},nil,nil,true,nil,.6,"BigSwordIdle"},Nuibari={"Nuibari",{{"Nuibari",B}},"BigSwordIdle",{.38,.74,.38,.74},true},KStaff={"KStaff",{{rod,K}},"KatanaIdle",{.36,.72,.52,.9},true},Scythe={"Scythe",{{"Scythe",S},{{"Spear","Garian Blade"},B}},"ScytheIdle",{.4,.74,.4,.74},true},
		HimRelease={"HimRelease",{{"Kiba Blades",Y}},"YoneIdle",{.4,.74,.4,.74}},Longsword={"Longsword",{{"Chakra Longswords",Y}},"YoneIdle",{.38,.72,.38,.72}},Kabutowari={"Kabutowari",{{"Kabutowari",Kb}},"KabutowariIdle",{.42,.76,.42,.76}},Kunai={"Kunai",{{{"Kunai","Tanto"},{I}}},nil,{.4,.72,.4,.72}},ChakraBlades={"ChakraBlades",{{"Chakra Blades",{I}},{"Snowflake Chakrams",Y}},nil,{.4,.74,.4,.74}},
		KatanaAir={"KatanaAir",{{kw,K},{rod,K}},"KatanaIdle",{.38,.72,.38,.72},true,true},HeavyAir={"KatanaAir",{{{"Executioner's Blade","Spear","Garian Blade","Nuibari"},B},{bk,B},{"Scythe",S}},"BigSwordIdle",{.38,.72,.38,.72},true,true},DualAir={"KatanaAir",{{{"Kiba Blades","Chakra Longswords"},Y}},"YoneIdle",{.38,.72,.38,.72},false,true},KabutowariAir={"KunaiAir",{{"Kabutowari",Kb}},"KabutowariIdle",{.38,.72,.38,.72},false,true},KunaiAir={"KunaiAir",{{{"Kunai","Tanto","Chakra Blades"},{I}},{"Snowflake Chakrams",Y}},nil,{.38,.72,.38,.72},false,true}}
	for n,d in L do if only and not only[n] then continue end for i=0,4 do local cs={} for _,w in d[2] do cs[#cs+1]={w=w[1],under=w[2],two=d[5] or nil,air=d[6]} end local a,b if d[4] then a,b=d[4][i<4 and 1 or 3],d[4][i<4 and 2 or 4] end
		local ok,e=pcall(M.fix,n..i,cs,{from=n=="Scythe" and i==0 and "ScytheSlid" or src(d[1]..i),warp=true,passes=16,pairs=P,tail=a and {d[3],a,b,i==0 and 5 or nil} or nil,head=not d[6] and i>0 and {n..(i-1),(d[7] or .45)+.03,7,d[8] or d[3]} or nil}) o[#o+1]=e task.wait() end end
	return table.concat(o,"\n") end
---------------------------------------------------------------- looking at it: rigs in workspace.KuraiGripStage, far above the map (delete it afterwards)
local COL={Torso=Color3.fromRGB(110,30,30),Head=Color3.fromRGB(230,190,160),["Right Arm"]=Color3.fromRGB(230,190,160),["Left Arm"]=Color3.fromRGB(185,140,110),["Right Leg"]=Color3.fromRGB(70,70,90),["Left Leg"]=Color3.fromRGB(40,40,52)}
function M.stage(clear) local f=workspace:FindFirstChild("KuraiGripStage") if f and clear then f:Destroy() f=nil end if not f then f=Instance.new("Folder") f.Name="KuraiGripStage" f.Archivable=false f.Parent=workspace end return f end
function M.show(at,tf,weapon,tilt,floor) local g=Instance.new("Model") g.Name="Pose" local w=M.fk(at,tf,tilt)
	local function box(n,sz,c,col) local p=Instance.new("Part") p.Name=n p.Anchored=true p.CanCollide=false p.Size=sz p.CFrame=c p.Color=col p.Material=Enum.Material.SmoothPlastic p.TopSurface=0 p.BottomSurface=0 p.Parent=g end
	for n,c in w do if SZ[n] and COL[n] then box(n,SZ[n],c,COL[n]) end end box("Face",V3(.7,.15,.1),w.Head*CF(0,.1,-.6),Color3.new(0,0,0))
	if floor~=false then box("Floor",V3(5.6,.1,5.6),CF(at.Position-V3(0,3.05,0))*at.Rotation,Color3.fromRGB(125,130,125)) end
	for hand,h in M.weapon(weapon).hands do if not h.part then continue end local cl=h.part:Clone() local src={} for _,e in relTree(cl) do e[1].Anchored=true e[1].CanCollide=false e[1].CFrame=w[hand=="Right Arm" and "Grip" or "LeftGrip"]*h.base*e[2] end
		for _,x in {"SheatheMain","SheatheHilt"} do local d=cl:FindFirstChild(x,true) if d then d:Destroy() end end
		for _,d in cl:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("JointInstance") or d:IsA("Trail") or d:IsA("WeldConstraint") or d:IsA("Sound") or d:IsA("ParticleEmitter") then d:Destroy() end end cl.Parent=g end
	g.Parent=M.stage() return w
end
-- rows of {tf,tilt,weapon,height}; yaw 0 front, 90 side
function M.grid(rows,yaw,sx,sy) M.stage(true) for r,row in rows do for i,c in row do M.show(CF((i-(#row+1)/2)*(sx or 6),2003+(#rows-r)*(sy or 7)+(c[4] or 0),0)*CFrame.Angles(0,math.rad(yaw),0),c[1],c[3],c[2]) end end workspace.CurrentCamera.FieldOfView=25 end
-- roll an arm about its own length (a box looks the same), the weapon in that hand stays where it is
function M.roll(E,arm,deg) local g=arm=="Right Arm" and "Grip" or "LeftGrip" local jg,ja for _,x in J do if x[2]==g then jg=x elseif x[2]==arm then ja=x end end
	local R=CFrame.Angles(0,math.rad(deg),0) local a=E.tr[arm] local l=E.tr[g] or {} for i=0,E.n do a[i]=a[i]*(ja[4]*R*ja[4]:Inverse()) l[i]=jg[3]:Inverse()*R:Inverse()*jg[3]*(l[i] or ID) end E.tr[g]=l end
M.SWAP=.08
-- one window, several agents: take a turn (WORKBOARD, "Camera in the main place")
function M.take(wait) local t=os.clock() while true do local who,at=(workspace:GetAttribute("KuraiCam") or ""):match("^(.-)|(%d+)$") if not who or who=="anim" or os.time()-tonumber(at)>=240 then workspace:SetAttribute("KuraiCam","anim|"..os.time()) return true end if os.clock()-t>(wait or 0) then return false,who end task.wait(1) end end
function M.free() workspace:SetAttribute("KuraiCam",nil) end
---------------------------------------------------------------- clips: a dressed character on a strip of ground, played in Edit for a screen recorder
function M.film(names,WK) local f=M.stage(true) local O=V3(5000,2000,0)
	local function part(sz,c,mat,col) local p=Instance.new("Part") p.Anchored=true p.Size=sz p.CFrame=c p.Material=mat p.Color=col p.TopSurface=0 p.BottomSurface=0 p.CastShadow=true p.Parent=f return p end
	part(V3(300,4,900),CF(O+V3(0,-2.02,0)),Enum.Material.Grass,Color3.fromRGB(88,108,66)) part(V3(12,4,900),CF(O+V3(0,-2,0)),Enum.Material.Ground,Color3.fromRGB(134,112,84))
	local T=game.ServerStorage.Jutsus["Tree Binding"].Tree for k=-9,9 do for _,sd in {-1,1} do local t=T:Clone() for _,d in t:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("Sound") then d:Destroy() end end t.Anchored=true t.CanCollide=false for _,d in t:GetDescendants() do if d:IsA("BasePart") then d.Anchored=true d.CFrame=CF(O+V3(sd*(34+(k*7)%9),t.Size.Y/2-1,k*26+sd*6))*CFrame.Angles(0,k*2.1+sd,0)*t.CFrame:ToObjectSpace(d.CFrame) end end t.CFrame=CF(O+V3(sd*(34+(k*7)%9),t.Size.Y/2-1,k*26+sd*6))*CFrame.Angles(0,k*2.1+sd,0) t.Parent=f end end
	local src=game.ServerStorage.KuraiLicensed["Characters and items"]["Mist Villager"] local ch=src:Clone() for _,d in ch:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("Sound") then d:Destroy() end end
	local rel={} local BN={"Torso","Head","Right Arm","Left Arm","Right Leg","Left Leg"} for _,d in ch:GetDescendants() do if d:IsA("BasePart") and not table.find(BN,d.Name) then if d:FindFirstAncestorOfClass("Accessory") or d.Name=="MeshPart" then rel[d]={ch.Head,ch.Head.CFrame:ToObjectSpace(d.CFrame)} if d.Name=="MeshPart" then rel[d]={ch.Torso,ch.Torso.CFrame:ToObjectSpace(d.CFrame)} end else d.Transparency=1 end end end
	for _,d in ch:GetDescendants() do if d:IsA("BasePart") then d.Anchored=true d.CanCollide=false elseif d:IsA("JointInstance") or d:IsA("WeldConstraint") then d:Destroy() end end ch.Parent=f
	local tools={} for _,wn in {"Katana","Kunai"} do local h=M.weapon(wn).hands["Right Arm"] local cl=h.part:Clone() local l={} for _,e in relTree(cl) do l[#l+1]={e[1],e[2]} e[1].Anchored=true e[1].CanCollide=false end for _,x in {"SheatheMain","SheatheHilt"} do local d=cl:FindFirstChild(x,true) if d then d.Transparency=1 end end
		for _,d in cl:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("JointInstance") or d:IsA("Trail") or d:IsA("WeldConstraint") or d:IsA("Sound") or d:IsA("ParticleEmitter") then d:Destroy() end end cl.Parent=f tools[wn]={l,h.base} end
	local star=game.ServerStorage.Assets.Throw.Shuriken:Clone() for _,d in star:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("Sound") or d:IsA("Trail") or d:IsA("ParticleEmitter") or d:IsA("JointInstance") then d:Destroy() end end star.Anchored=true star.CanCollide=false star.Parent=f
	local kun=tools.Kunai[1][1][1]:Clone() kun.Parent=f local fly=kun
	local far=CF(5000,1500,0) local function pose(tf,root,tilt,w,fl) local W=M.fk(root,tf,tilt) if root.Y<O.Y+3.001 then local l=-.02-M.feet(M.fk(M.ROOT,tf,tilt)) if l>0 then W=M.fk(root+V3(0,l,0),tf,tilt) end end for _,n in BN do ch[n].CFrame=W[n] end for d,r in rel do d.CFrame=r[1].CFrame*r[2] end for n,t in tools do for _,e in t[1] do e[1].CFrame=n==w and W.Grip*t[2]*e[2] or far end end kun.CFrame=far star.CFrame=far if fl then fly.CFrame=CF(root*(root.Y>O.Y+3.001 and V3(.7,0,-2.1) or V3(.5,.1,-4)))*CF(0,0,fl) end return W end
	local C=M.CORE C.walk=WK or C.walk local I=C.idle
	-- build one move: tracks, seconds, z(t) speed, y(t), tilt(t)
	local function mv(kind,w) local h=w=="Katana" and {{"KatanaIdle","Idle",0,0}} or {} local car=w=="Katana" and "SwordRun" or w=="Kunai" and "KunaiRun" or nil local pre=w=="Katana" and "Katana" or "Kunai"
		local function L(l) local x=h for _,v in l do if v[1] then x[#x+1]=v end end return x end local sp,y,ti
		local function ramp(a,b,v) return function(t) return t<a and 0 or t>b and 0 or v end end
		if kind=="idle" then return M.sim(L{{I,"Core",0,0}},2.2),nil,nil,nil
		elseif kind=="walk" then return M.sim(L{{C.walk,"Core",0,0}},2.4),function() return 16 end,nil,function() return {0,.5} end
		elseif kind=="run" then local T=M.sim(L{{I,"Core",0,0,.4,.15},{C.walk,"Core",.4,.15,2.4,.2},{I,"Core",2.4,.2},{"Run","Movement",.42,.18,2.4,.2},{car or false,"Action",.42,.12,w=="Katana" and 2.46 or 2.4,.1},{w=="Katana" and "SwordRunIn","Action4",.42,0},{w=="Katana" and "SwordRunOut","Action4",2.4,.03},{w=="Kunai" and "KunaiRunIn","Action4",.42,.05}},3) return T,ramp(.4,2.4,32),nil,function(t) return {0,math.clamp(math.min((t-.4)/.15,(2.55-t)/.15),0,1)} end
		elseif kind=="runcut" then local s=1 local k=w=="Katana" return M.sim(L{{I,"Core",0,0},{"Run","Movement",0,0,s,.1},{car or false,"Action",0,0,s,.1},{pre.."0","Action",s,.08,nil,nil,pos=k and .08 or 0,rate=k and .5 or 1,ev={{s+.16,"rate",1}}},{k and "SwordRunCut","Action4",s,.03}},2.1),function(t) return 32*math.clamp((s+.2-t)/.2,0,1) end,nil,function(t) return {0,math.clamp((s+.15-t)/.15,0,1)} end
		elseif kind=="grounddash" then local t0=.9 local e=t0+.4 local dc,ph="DashW",.245 local st=.07 local p0=(st-t0)%.4 local function pos(S) for _,s in S do if s.d[1]==dc then return (ph+s.pos-.4)%.4 end end end
			return M.sim(L{{C.walk,"Core",0,0},{"Run","Movement",0,0,pos=p0,ev={{e,"pos",pos}}},{car or false,"Action3",0,0,pos=p0,ev={{e,"pos",pos}}},{dc,"Action2",t0,.1,e,.13}},2.2),function(t) return t>=t0 and t<e and 40 or 32 end,nil,function() return {0,1} end
		elseif kind=="airdash" then local tj=.6 local td=.95 local e=td+.4 local tl=1.75
			return M.sim(L{{C.walk,"Core",0,0,tj,.1},{C.jump,"Core",tj,.1,tj+.3,.3},{C.fall,"Core",tj+.3,.3,tl,.15},{C.walk,"Core",tl,.15},{"Run","Movement",0,0,tj,.2},{car or false,"Action",0,0,w=="Katana" and tj+.06 or tj,w=="Katana" and .1 or .3},{car or false,"Action3",td,.12,w=="Katana" and e+.06 or e,w=="Katana" and .1 or .3},{"DashW","Action2",td,.1,e,.3,ev={{td+.12,"rate",.55},{e,"rate",1}}},{"Run","Movement",tl,.18},{car or false,"Action",tl+.017,.12},{w=="Katana" and "SwordRunOut","Action4",tj,.03},{w=="Katana" and "SwordRunIn","Action4",td,0},{w=="Katana" and "SwordRunOut","Action4",e,.03},{w=="Katana" and "SwordRunIn","Action4",tl+.017,.05}},2.7),function(t) return t>=td and t<e and 40 or 32 end,function(t) if t<tj or t>tl then return 0 end local u=(t-tj)/(tl-tj) return 4*6.5*u*(1-u) end,function() return {0,1} end
		elseif kind=="combo" then local l={{I,"Core",0,0}} local t=.4 for i=0,4 do local nx=t+(w=="Katana" and .47 or .42) l[#l+1]={pre..i,"Action",t,.08,i<4 and nx or nil,.08} t=nx end return M.sim(L(l),t+.9),nil,nil,nil
		elseif kind=="block" then return M.sim(L{{I,"Core",0,0},{w=="Katana" and "KatanaBlock" or "Block","Action",.4,.1,1.3,.1}},1.9),nil,nil,nil
		elseif kind=="throw" then return M.sim(L{{I,"Core",0,0},{"ThrowQuick","Action",.5,.067,rate=.5,ev={{.5+4/60,"rate",1}}}},1.4),nil,nil,nil,.5+4/60
		elseif kind=="airthrow" then return M.sim(L{{I,"Core",0,0,.3,.1},{C.jump,"Core",.3,.1,.6,.3},{C.fall,"Core",.6,.3,1.25,.15},{I,"Core",1.25,.15},{"ThrowQuickAir","Action",.75,.067,rate=.5,ev={{.75+4/60,"rate",1}}}},1.7),nil,function(t) local u=math.clamp((t-.3)/.95,0,1) return 24*u*(1-u) end,nil,.75+4/60 end end
	local cam=Instance.new("Camera") cam.Name="KuraiGripCam" cam.CameraType=Enum.CameraType.Scriptable cam.FieldOfView=30 cam.Parent=f
	local black=part(V3(8,8,.05),far,Enum.Material.SmoothPlastic,Color3.new(0,0,0)) black.CastShadow=false
	for _,h in ch:GetDescendants() do if h:IsA("Humanoid") then h.DisplayDistanceType=Enum.HumanoidDisplayDistanceType.None h.HealthDisplayType=Enum.HumanoidHealthDisplayType.AlwaysOff end end
	local B={} for _,n in names do local w,k=n:match("(%a+)_(%a+)") local st=w=="shuriken" w=w=="katana" and "Katana" or w=="kunai" and "Kunai" or nil local T,sp,y,ti,th=mv(k,w) B[#B+1]={n,T,sp,y,ti,(not k:find("throw")) and w or nil,th,st,M.VW[k]} end
	-- 12 bits under the picture: number of the frame, so a slow recorder still gives every frame once
	local bits={} for q=1,13 do local p=part(V3(.05,.04,.01),far,Enum.Material.Neon,Color3.new(1,1,1)) p.CastShadow=false bits[q]=p end
	for _,d in f:GetDescendants() do if d:IsA("BasePart") then d.Locked=true end end      -- no hover box of the Studio tools in the picture
	local old=workspace.CurrentCamera local dev=game.StarterGui.ShowDevelopmentGui game.StarterGui.ShowDevelopmentGui=false workspace.CurrentCamera=cam local H=game:GetService("RunService").Heartbeat local frames=0 local info={} local began,stop=os.clock(),nil
	local ok,err=pcall(function()
		local function code(n) local c=cam.CFrame local fk=math.tan(math.rad(cam.FieldOfView/2))/math.tan(math.rad(15)) local hh=math.tan(math.rad(15)) for q=1,13 do local on=q==13 or bit32.band(bit32.rshift(n,q-1),1)==1 bits[q].Color=on and Color3.new(1,1,1) or Color3.new(0,0,0) bits[q].Material=on and Enum.Material.Neon or Enum.Material.SmoothPlastic bits[q].CFrame=c*CF((q-7)*.055,-hh*.97,-1/fk) end end
		for _,b in B do local T=b[2] local len=(#T-1)/FPS info[#info+1]=b[1]..":"..frames
			fly=b[8] and star or kun for _,v in b[9] or M.VIEWS do local t0,t1=v[6] or 0,math.min(len,v[7] or len) for fr=0,math.floor((t1-t0)/v[1]*60+.5) do if frames<(M.F0 or 0) or stop then frames+=1 continue end if os.clock()-began>(M.MAX or 50) then stop=frames frames+=1 continue end local t=math.min(t1,t0+fr/60*v[1]) local i=t*FPS local a=math.min(#T-1,math.floor(i)+1) local tf={} local u=i-(a-1) for _,j in JN do local x,z=T[a][j],T[a+1][j] tf[j]=(x or ID):Lerp(z or ID,u) end
				local z=0 if b[3] then local q=0 while q<t do local d=math.min(1/FPS,t-q) z+=b[3](q)*d q+=d end end local yy=b[4] and b[4](t) or 0
				local root=CF(O+V3(0,3+yy,-60+z))*CFrame.Angles(0,math.pi,0)
				pose(tf,root,b[5] and b[5](t),b[6],b[7] and t>=b[7] and (t-b[7])*360 or nil)
				local ctr=root.Position+V3(0,.1,0) local an=math.rad(v[2]) if v[3] then ctr=root.Position+V3(0,1.5,0) end if v[8] then ctr+=V3(0,0,v[8]) end cam.CFrame=CFrame.lookAt(ctr+V3(-math.sin(an)*(v[4] or 15),v[3] or 2.2,math.cos(an)*(v[4] or 15)),ctr) cam.Focus=CF(ctr) cam.FieldOfView=v[5] or 30 if os.time()-(M.T0 or 0)>150 then M.T0=os.time() workspace:SetAttribute("KuraiCam","anim|"..M.T0) end if cam.ViewportSize.X>1 and cam.ViewportSize.X<1900 then error("picture size "..tostring(cam.ViewportSize)) end workspace.CurrentCamera=cam game.StarterGui.ShowDevelopmentGui=false frames+=1 code(frames) for _=1,M.HOLD or 2 do H:Wait() end end info[#info+1]=tostring(frames) end end end)
	workspace.CurrentCamera=old old.CameraType=Enum.CameraType.Fixed old.FieldOfView=70 game.StarterGui.ShowDevelopmentGui=true f:Destroy() M.free() return tostring(ok).." "..tostring(err).." next "..tostring(stop).." "..table.concat(info," ")
end
---------------------------------------------------------------- weapon run: the arm is the one of the empty-handed run, only the wrist turns
function M.wrist(name,from,th,yaw,phi,prio) local W0=M.fk(CF(),{}) local N=W0["Right Arm"]:ToObjectSpace(W0.Grip).Rotation local E=M.edit(from) for j in E.tr do E.tr[j]=nil end E.tr.Grip={}
	local d=CFrame.Angles(0,0,math.rad(yaw)):VectorToWorldSpace(V3(0,-math.cos(math.rad(th)),-math.sin(math.rad(th)))) local g=N:Inverse()*CFrame.lookAt(Vector3.zero,d,V3(0,0,1))*CFrame.Angles(0,0,math.rad(phi or 0))
	for i=0,E.n do E.tr.Grip[i]=g end M.save(E,name,prio) return g end
-- one-shot between hold and run: right arm and wrist in torso space over one waypoint. mid={arm direction,blade direction}
function M.swing(name,hold,carry,T,mid,rev,rt) local I=M.CORE.idle local ja,jg for _,x in J do if x[2]=="Right Arm" then ja=x elseif x[2]=="Grip" then jg=x end end
	local function at(tf,tl) local w=M.fk(M.ROOT,tf,tl) return tf["Right Arm"] or ID,w.Torso:ToObjectSpace(w.Grip).Rotation,(tf.Grip or ID).Position end
	local a1,g1,p1=at(M.pose({{I,0},{hold,0}})) local a3,g3,p3=at(M.pose({{I,0},{"Run",rt or T},{carry,0}},{0,1}),{0,1})
	local function arm(d) local t=ja[3] local z=t.Rotation local cur=(a1:Lerp(a3,.5)) local w=(z*cur*ja[4]).Rotation local v=-w.UpVector local ax=v:Cross(d.Unit) local an=math.asin(math.clamp(ax.Magnitude,-1,1)) if v:Dot(d)<0 then an=math.pi-an end local R=ax.Magnitude>1e-4 and CFrame.fromAxisAngle(ax.Unit,an) or ID local nw=R*w return CF(cur.Position)*(z:Inverse()*nw*ja[4].Rotation:Inverse()).Rotation end
	local a2=arm(mid[1]) local function to(g,d) local v=g.LookVector local ax=v:Cross(d.Unit) local an=math.acos(math.clamp(v:Dot(d.Unit),-1,1)) return ax.Magnitude>1e-4 and CFrame.fromAxisAngle(ax.Unit,an)*g or g end
	local g2=to(g1,mid[2]):Lerp(to(g3,mid[2]),.5)
	local E={name=name,n=math.floor(T*FPS+.5),t={},tr={["Right Arm"]={},Grip={}},c={loop=false,len=T,marks={},par={},pri="Action4"}}
	for i=0,E.n do E.t[i]=i/FPS local u=i/E.n if rev then u=1-u end u=u*u*(3-2*u)*.6+u*.4
		local a=a1:Lerp(a2,u):Lerp(a2:Lerp(a3,u),u) local g=g1:Lerp(g2,u):Lerp(g2:Lerp(g3,u),u) E.tr["Right Arm"][i]=a
		local wa=(ja[3]*a*ja[4]).Rotation local r=(wa*jg[3].Rotation):Inverse()*g*jg[4].Rotation:Inverse() local al=p1:Dot(V3(0,0,1))
		E.tr.Grip[i]=CF(r.LookVector*(p1.Magnitude*(p1:Dot(M.sample(M.load(hold),0).Grip.LookVector)<0 and -1 or 1)*(1-u)))*r end
	M.save(E,name) return E end
-- one-shot over a moving end: from a fixed pose A (local transforms) over a waypoint into B(i), the pose of the clip that runs under it. T = seconds on the way, N = seconds in all
-- via = {["Right Arm"]=dir,["Left Arm"]=dir,Grip=dir} in torso space
function M.over(name,T,N,A,B,via,joints,keep) local n=math.floor(N*FPS+.5) local E={name=name,n=n,t={},tr={},c={loop=false,len=N,marks={},par={},pri="Action4"}} for i=0,n do E.t[i]=i/FPS end
	local jt={} for _,x in J do jt[x[2]]=x end local function to(g,v,d) local ax=v:Cross(d.Unit) local an=math.acos(math.clamp(v:Dot(d.Unit),-1,1)) return ax.Magnitude>1e-4 and CFrame.fromAxisAngle(ax.Unit,an)*g or g end
	local function bez(r1,r3,ax,d,u) local a2 if d then a2=to(r1,ax(r1),d):Lerp(to(r3,ax(r3),d),.5) else a2=r1:Lerp(r3,.5) end return r1:Lerp(a2,u):Lerp(a2:Lerp(r3,u),u) end
	for i=0,n do local u=math.min(1,i/(T*FPS)) u=u*u*(3-2*u)*.6+u*.4 local b=B(i) local arm={}
		for _,j in {"Right Arm","Left Arm"} do local x=jt[j] local z=x[3].Rotation local r1,r3=(z*(A[j] or ID)*x[4]).Rotation,(z*(b[j] or ID)*x[4]).Rotation
			if table.find(joints,j) then local r=bez(r1,r3,function(q) return -q.UpVector end,via[j],u) arm[j]=r E.tr[j]=E.tr[j] or {} E.tr[j][i]=CF((A[j] or ID).Position:Lerp((b[j] or ID).Position,u))*(z:Inverse()*r*x[4].Rotation:Inverse()) end end
		if table.find(joints,"Grip") then local x=jt.Grip local ra=jt["Right Arm"] local function rot(tf) return (ra[3].Rotation*(tf["Right Arm"] or ID)*ra[4]).Rotation end local zg=x[3].Rotation
			local ga,gb=(A.Grip or ID),(b.Grip or ID) local r1,r3=(rot(A)*zg*ga*x[4]).Rotation,(rot(b)*zg*gb*x[4]).Rotation local r
			if via.local_ then r1,r3=(zg*ga*x[4]).Rotation,(zg*gb*x[4]).Rotation r=bez(r1,r3,function(q) return q.LookVector end,via.Grip,u) r=zg:Inverse()*r*x[4].Rotation:Inverse() else r=bez(r1,r3,function(q) return q.LookVector end,via.Grip,u) r=((arm["Right Arm"] or rot(b))*zg):Inverse()*r*x[4].Rotation:Inverse() end
			local d=ga.Position:Dot(ga.LookVector)*(1-u)+gb.Position:Dot(gb.LookVector)*u E.tr.Grip=E.tr.Grip or {} E.tr.Grip[i]=CF(r.LookVector*d)*r end end
	if keep~=false then M.save(E,name) end return E end
-- all M.each/M.fix work can run while others use Studio: M.bg(key,function) keeps its answer in shared.KGR[key]
function M.bg(k,f) shared.KGR=shared.KGR or {} shared.KGR[k]="running" task.spawn(function() local ok,e=pcall(f) shared.KGR[k]=(ok and "" or "ERR ")..tostring(e) end) end
-- views: {speed, yaw (180 behind, 90 right side, 0 front), camera height, distance, field of view}
M.VIEWS={{1,180,4.2,11.8,70},{1,160,12,10.5,50},{1,0},{1,90},{.7,180,5,10,60}}
-- own views per move; 6,7 = part of the move (seconds), 8 = aim this far in front of the figure
M.VW={throw={{1,180,4.2,11.8,70},{1,90,nil,24,nil,nil,nil,4},{.333,90,nil,17,nil,.4,.9,4},{.333,150,2.5,10,55,.4,.9,2}},airthrow={{1,180,4.2,11.8,70},{1,90,nil,24,nil,nil,nil,4},{.333,90,nil,17,nil,.65,1.15,4},{.333,150,2.5,10,55,.65,1.15,2}},runcut={{1,180,4.2,11.8,70},{1,90},{1,0},{.25,90,nil,nil,nil,.95,1.5},{.25,20,nil,nil,nil,.95,1.5}}}
---------------------------------------------------------------- every angle: T = list of local transforms, idx = steps to show
M.ANG={front={0,0},back={180,0},right={90,0},left={-90,0},three={35,8},above={90,80},game={180,20},low={140,-12}}
function M.angles(T,w,tilt,idx,views,close) M.stage(true) local n=#idx local dx,dy=close and 4.2 or 10.5,close and 3.4 or 7 local O=V3(5000,2030,0)
	for r,vn in views do local a=M.ANG[vn] for k,i in idx do local at=CF(O+V3((( n+1)/2-k)*dx,(#views-r)*dy,0))*CFrame.Angles(math.rad(-a[2]),0,0)*CFrame.Angles(0,math.rad(a[1]),0)
		local tl=type(tilt)=="function" and tilt((i-1)/FPS) or tilt if close then local w0=M.fk(CF(),T[i],tl) at=at*CF(-w0.Grip.Position) end M.show(at,T[i],w or "Kunai",tl,not close and vn~="above") end end
	local f=M.stage() for _,g in f:GetChildren() do if g.Name=="Pose" then for _,p in g:GetDescendants() do if p:IsA("BasePart") then p.CastShadow=false if not w and p.Name~="Floor" and p.Name~="Face" and not SZ[p.Name] then p.Transparency=1 end if close and (p.Name=="Head" or p.Name=="Face" or p.Name=="Torso" or p.Name=="Left Arm" or p.Name=="Left Leg" or p.Name=="Right Leg") then p.Transparency=1 end end end end end
	local W,Hh=n*dx,#views*dy local fov=12 local dist=math.max(Hh/2,W/2/1.78)/math.tan(math.rad(fov/2))*1.02 local ctr=O+V3(0,(#views-1)*dy/2+(close and 0 or .3),0)
	local c=Instance.new("Camera") c.Name="KuraiGripCam" c.FieldOfView=fov c.CameraType=Enum.CameraType.Scriptable c.CFrame=CFrame.lookAt(ctr-V3(0,0,dist),ctr) c.Parent=f
	shared.KGold=workspace.CurrentCamera shared.KGdev=game.StarterGui.ShowDevelopmentGui game.StarterGui.ShowDevelopmentGui=false workspace.CurrentCamera=c end
function M.back() if shared.KGold then workspace.CurrentCamera=shared.KGold shared.KGold.CameraType=Enum.CameraType.Fixed game.StarterGui.ShowDevelopmentGui=true end workspace.CurrentCamera.FieldOfView=70 local f=M.stage() f:Destroy() M.free() end
-- one-shot from pose A to pose B ({layers,tilt}); via = {["Right Arm"]=direction,["Left Arm"]=direction,Grip=blade direction}, all in torso space
function M.path(name,T,A,B,via,joints) local ta,tb=M.pose(A[1],A[2]),M.pose(B[1],B[2]) local wa,wb=M.fk(M.ROOT,ta,A[2]),M.fk(M.ROOT,tb,B[2]) local n=math.floor(T*FPS+.5)
	local E={name=name,n=n,t={},tr={},c={loop=false,len=T,marks={},par={},pri="Action4"}} for i=0,n do E.t[i]=i/FPS end
	local function U(i) local u=i/n return u*u*(3-2*u)*.6+u*.4 end
	local function to(g,v,d) local ax=v:Cross(d.Unit) local an=math.acos(math.clamp(v:Dot(d.Unit),-1,1)) return ax.Magnitude>1e-4 and CFrame.fromAxisAngle(ax.Unit,an)*g or g end
	local arm={} for _,b in {"Right Arm","Left Arm"} do if table.find(joints,b) then local j for _,x in J do if x[2]==b then j=x end end local z=j[3].Rotation local a1,a3=ta[b] or ID,tb[b] or ID local l={} arm[b]=l E.tr[b]=l
		local a2 if via[b] then local w=(z*a1:Lerp(a3,.5)*j[4]).Rotation local r1,r3=(z*a1*j[4]).Rotation,(z*a3*j[4]).Rotation local w2=to(r1,-r1.UpVector,via[b]):Lerp(to(r3,-r3.UpVector,via[b]),.5) a2=CF(a1.Position:Lerp(a3.Position,.5))*(z:Inverse()*w2*j[4].Rotation:Inverse()).Rotation end
		for i=0,n do local u=U(i) l[i]=a2 and a1:Lerp(a2,u):Lerp(a2:Lerp(a3,u),u) or a1:Lerp(a3,u) end end end
	if table.find(joints,"Grip") then local jg,ja for _,x in J do if x[2]=="Grip" then jg=x elseif x[2]=="Right Arm" then ja=x end end local g1,g3=wa.Torso:ToObjectSpace(wa.Grip).Rotation,wb.Torso:ToObjectSpace(wb.Grip).Rotation local g2=via.Grip and to(g1,g1.LookVector,via.Grip):Lerp(to(g3,g3.LookVector,via.Grip),.5)
		local function al(tf) local c=tf.Grip or ID return c.Position:Dot(c.LookVector) end local s1,s3=al(ta),al(tb) E.tr.Grip={} for i=0,n do local u=U(i) local g=g2 and g1:Lerp(g2,u):Lerp(g2:Lerp(g3,u),u) or g1:Lerp(g3,u) local a=arm["Right Arm"] and arm["Right Arm"][i] or (ta["Right Arm"] or ID):Lerp(tb["Right Arm"] or ID,u) local w=(ja[3]*a*ja[4]).Rotation local r=(w*jg[3].Rotation):Inverse()*g*jg[4].Rotation:Inverse() E.tr.Grip[i]=CF(r.LookVector*(s1+(s3-s1)*u))*r.Rotation end end
	M.save(E,name) return E end
---------------------------------------------------------------- KuraiSlices 2026-12-23: the blade in the fist and the direction of the cut
-- per step: ang = blade against the forearm (90 = straight across the fist), roll = handle turned about its own length (0 = edge along the knuckles),
-- along = part of the tip's movement that goes along the blade (stab), edge = part that goes the way the edge faces (slice), sp = tip speed in studs/s, tip = where it is
M.TIP=5.2
function M.blade(T,vel,tilt) local o={} local P,W={},{} for i,tf in T do W[i]=M.fk(CF(0,3,0),tf,tilt) P[i]=W[i].Grip*V3(0,0,-M.TIP) end
	for i=1,#T do local g=W[i].Grip local b,e=g.LookVector,-g.UpVector local a=-W[i]["Right Arm"].UpVector local ap=a-b*a:Dot(b) local roll=ap.Magnitude>1e-3 and math.deg(math.atan2(ap.Unit:Cross(e):Dot(b),ap.Unit:Dot(e))) or 0
		local i0,i1=math.max(1,i-1),math.min(#T,i+1) local v=(P[i1]-P[i0])*FPS/math.max(1,i1-i0)+V3(0,0,-(vel or 0)) local s=v.Magnitude local u=s>1e-3 and v/s or Vector3.zero
		o[i]={ang=math.deg(math.acos(math.clamp(a:Dot(b),-1,1))),roll=roll,along=u:Dot(b),edge=u:Dot(e),sp=s,tip=P[i],b=b,v=v,off=(g.Position-W[i]["Right Arm"]*V3(0,-.7,0)).Magnitude} end return o end
-- one line per clip: range of the angle and the roll in the fist, the worst stab share while the blade is fast (over 40% of its top speed), the contact frame
function M.slice(T,hit,vel,tilt,every) local B=M.blade(T,vel,tilt) local a0,a1,r0,r1,off,top=999,-999,999,-999,0,0 for _,x in B do a0=math.min(a0,x.ang) a1=math.max(a1,x.ang) r0=math.min(r0,x.roll) r1=math.max(r1,x.roll) off=math.max(off,x.off) top=math.max(top,x.sp) end
	local w,wi,sum,n=0,0,0,0 local h=math.floor((hit or .2)*FPS+.5)+1 for i=math.max(1,h-3),math.min(#B,h+3) do local x=B[i] if x.sp>.4*top then local k=math.abs(x.along) sum+=k n+=1 if k>w then w=k wi=i end end end
	local x=B[h] local s=("fist %.0f..%.0f roll %.0f..%.0f off %.2f | hit: along %.2f edge %.2f speed %.0f tip %.1f,%.1f,%.1f blade %.2f,%.2f,%.2f | around: worst along %.2f@%.3f mean %.2f"):format(a0,a1,r0,r1,off,x.along,x.edge,x.sp,x.tip.X,x.tip.Y,x.tip.Z,x.b.X,x.b.Y,x.b.Z,w,(wi-1)/FPS,n>0 and sum/n or 0)
	if every then for i,x in B do s..=("\n%.3f ang %.0f roll %.0f along %.2f edge %.2f sp %.0f tip %.1f,%.1f,%.1f"):format((i-1)/FPS,x.ang,x.roll,x.along,x.edge,x.sp,x.tip.X,x.tip.Y,x.tip.Z) end end return s,B end
-- clip on its own (under = what plays below it)
function M.frames(name,under) local c=M.load(name) local T={} for i=0,math.floor(c.len*FPS+.5) do local L={} for _,u in under or {{M.CORE.idle,0},{"KatanaIdle",0}} do L[#L+1]=u end L[#L+1]={name,math.min(c.len-(c.loop and 1e-6 or 0),i/FPS)} T[#T+1]=M.pose(L) end return T end
return M