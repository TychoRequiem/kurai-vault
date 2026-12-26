-- The fight rig of 26 December as it was run in a test (saving off). Blocks 1 and 2 on the SERVER, the rest in the CLIENT. Fighters in approved outfits, moved by the game's own clips on the film clock.
-- Before block 1: folder workspace.TESTING_Fight with a folder Arms holding a model "Katana", "Black Rod" and "Executioner's Blade"; give yourself the three tools (ServerStorage.JutsuTools). Copy DamageService.Stuns and .Blocks into ReplicatedStorage.DefaultAnims as Stuns1, Blocks1 and so on.
-- Block 1 measures rod and blade in the hand; for the Katana take the part in the hand the same way (it hangs at 0, -1.006 from the right arm). Then R.arm("d1"), recorder on, R.go("d2"), recorder off, grab.py shot d1.
-- Filmed: d1 to d4, w1 to w4, t1 (in progress/tiktok/bank). Ready but not filmed: t2 (one against three), p1 and p2 (parry), f1 and f2 (fists).

---------------------------------------------------------------- block 1
local S=workspace.TESTING_Fight local p=game.Players:GetPlayers()[1] local ch=p.Character local H=ch.Humanoid local o={}
for _,n in {"Black Rod","Executioner's Blade"} do H:UnequipTools() task.wait(.6) H:EquipTool(p.Backpack[n]) task.wait(2.2) local ra=ch["Right Arm"] for _,x in S.Arms[n]:GetChildren() do x:Destroy() end
 for _,j in ch:GetDescendants() do if j.Name=="GripWeld" and j:IsA("JointInstance") then local d=(j.Part0 and j.Part0.Name=="Grip") and j.Part1 or (j.Part1 and j.Part1.Name=="Grip") and j.Part0 if d and d.Size.Magnitude>3 then local q=d:Clone() for _,x in q:GetDescendants() do if x:IsA("JointInstance") or x:IsA("BaseScript") or x:IsA("WeldConstraint") or x:IsA("Sound") or x:IsA("Trail") then x:Destroy() end end q.Transparency=0 q:SetAttribute("Off",ra.CFrame:ToObjectSpace(d.CFrame)) q.Anchored=true q.CanCollide=false q.CFrame=CFrame.new(0,270,24206) q.Parent=S.Arms[n] o[#o+1]=n.." "..string.format("%.1f",d.Size.Magnitude).." "..tostring(q:GetAttribute("Off").Position) end end end end H:UnequipTools() return table.concat(o,"\n")

---------------------------------------------------------------- block 2
local V=Vector3.new local o={} local stage=workspace.TESTING_Fight
local W=require(game.ServerStorage.KuraiClothing.Wardrobe)
local Looks=game.ReplicatedStorage.KuraiNPC.Live.Looks
local worn={} for _,vil in {"Leaf","Sand"} do for _,l in W.Looks(W.Who(vil,"Genin",nil,nil,nil),true) do worn[vil..":"..l.Id]=l.Worn end end
local cast={{"F1","fusae","Leaf:grove"},{"F2","genta","Leaf:fighter"},{"F3","toma","Leaf:layers"},{"F4","morio","Leaf:autumn"},{"F5","sota","Sand:dune"},{"F6","kenta","Sand:highrobe"},{"F7","chie","Sand:duskwrap"},{"F8","kayo","Sand:wound"}}
for i,c in cast do local ok,e=pcall(function()
 local m=game.Players:CreateHumanoidModelFromDescription(Instance.new("HumanoidDescription"),Enum.HumanoidRigType.R6) m.Name=c[1] m.Humanoid.DisplayDistanceType=Enum.HumanoidDisplayDistanceType.None
 for _,x in m:GetDescendants() do if x:IsA("BaseScript") then x:Destroy() end end
 m:PivotTo(CFrame.lookAt(V(-14+i*3.2,303.4,24200),V(-14+i*3.2,303.4,24230))) m.HumanoidRootPart.Anchored=true m.Parent=stage
 local look=Looks[c[2]] local bc=m:FindFirstChildOfClass("BodyColors") if bc then bc:Destroy() end
 local skin for _,d in look:GetDescendants() do if d:IsA("BasePart") and d.Name=="Head" then skin=d.Color end end
 for _,d in look:GetDescendants() do if d:IsA("BasePart") and d:GetAttribute("Limb")=="Head" and d.Transparency<1 then local q=d:Clone() q.Name="L_"..d.Name q.Anchored=false q.CanCollide=false q.Massless=true q.CFrame=m.Head.CFrame*d:GetAttribute("Off") local w=Instance.new("WeldConstraint") w.Part0=m.Head w.Part1=q w.Parent=q q.Parent=m end end
 for _,n in {"Head","Torso","Right Arm","Left Arm","Right Leg","Left Leg"} do m[n].Color=skin or Color3.fromRGB(220,180,150) m[n].CanCollide=false end m.Head.Transparency=1 for _,d in m.Head:GetChildren() do if d:IsA("Decal") then d:Destroy() end end
 local vil=c[3]:match("^%a+") local w={} for k,v in worn[c[3]] do if k~="band" then w[k]=v end end
 W.Put(m,w,vil,false)
 end) o[#o+1]=c[1].." "..c[3].." "..tostring(ok).." "..tostring(e) end
return table.concat(o,"\n")

---------------------------------------------------------------- block 3
-- FIGHT RIG (client). Fighters F1..F8 (server) on the film clock with the game's own clips. s.f = {{ m=, weapon=, root={{t,x,z,yaw}}, clips={{t0,name,from,speed,dur}} }}, s.slow={{t0,t1,rate}}, s.fx={{t,function}}, s.push={{t,studs}}
local lp,L,V,C=game.Players.LocalPlayer,game.Lighting,Vector3.new,Color3.fromRGB
if _G.Rig and _G.Rig.conn then _G.Rig.conn:Disconnect() end if _G.Rig and _G.Rig.gui then _G.Rig.gui:Destroy() end
local R={B={},hold=3,sub=0,done=true,glows={},frames=0} _G.Rig=R local stage=workspace.TESTING_Fight
pcall(function() game:GetService("StarterGui"):SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end) pcall(function() game:GetService("StarterGui"):SetCore("TopbarEnabled",false) end)
local nc=lp.PlayerScripts:FindFirstChild("KuraiNPCClient") if nc then nc.Enabled=false end task.wait(.3) for _,f in workspace:GetChildren() do if f.Name=="KuraiPeople" then f:Destroy() end end
local gui=Instance.new("ScreenGui") gui.Name="FilmStrip" gui.IgnoreGuiInset=true gui.DisplayOrder=99999 gui.ResetOnSpawn=false gui.Parent=lp.PlayerGui R.gui=gui
local bar=Instance.new("Frame") bar.BackgroundColor3=Color3.new() bar.BorderSizePixel=0 bar.Position=UDim2.new(0,0,1,-20) bar.Size=UDim2.new(1,0,0,20) bar.Parent=gui local bits={}
for i=0,14 do local f=Instance.new("Frame") f.BorderSizePixel=0 f.Position=UDim2.fromOffset(i*24+4,2) f.Size=UDim2.fromOffset(16,16) f.BackgroundColor3=Color3.new() f.Parent=bar bits[i]=f end
local function strip(q) local par=0 for i=0,13 do local b=bit32.extract(q,i) par+=b bits[i].BackgroundColor3=b==1 and Color3.new(1,1,1) or Color3.new() end bits[14].BackgroundColor3=(q>0 and par%2==0) and Color3.new(1,1,1) or Color3.new() end
-- light
local cc=Instance.new("ColorCorrectionEffect") cc.Name="FilmCC" cc.Parent=L local A=L.Atmosphere
R.looks={night={d=.32,h=1.6,c=C(84,112,176),dec=C(50,62,120),exp=.7,amb=C(104,112,164),out=C(116,128,184),br=1.6,clock=20.5,glow=1},dusk={d=.3,h=1.8,c=C(238,196,166),dec=C(168,104,92),exp=.5,amb=C(112,100,124),out=C(146,122,136),br=3.4,clock=17.2,glow=.6},dawn={d=.3,h=1.25,c=C(255,214,176),dec=C(196,120,90),exp=.55,amb=C(112,110,132),out=C(140,130,142),br=3.2,clock=7.4,glow=0}}
for _,m in workspace.KuraiRegions.Leaf:GetDescendants() do if m:IsA("MeshPart") and m.Name=="lamp" and m.Parent.Name=="lanterns" then local h=Instance.new("Highlight") h.Adornee=m h.FillColor=C(255,84,30) h.OutlineTransparency=1 h.DepthMode=Enum.HighlightDepthMode.Occluded h.Parent=stage local g={h} local long=math.max(m.Size.X,m.Size.Y,m.Size.Z) local ax=m.Size.X==long and m.CFrame.XVector or m.Size.Y==long and m.CFrame.YVector or m.CFrame.ZVector
 for i=-1,1 do local p=Instance.new("Part") p.Anchored=true p.CanCollide=false p.CanQuery=false p.Transparency=1 p.Size=V(.2,.2,.2) p.Position=m.Position+ax*long*.33*i-V(0,3.2,0) p.Parent=stage local l=Instance.new("PointLight") l.Color=C(255,150,86) l.Range=22 l.Parent=p g[#g+1]=l end R.glows[#R.glows+1]=g end end
local function setlook(s) local k=R.looks[s.look] A.Density=k.d A.Haze=k.h A.Glare=0 A.Color=k.c A.Decay=k.dec L.ExposureCompensation=s.exp or k.exp L.Ambient=k.amb L.OutdoorAmbient=k.out L.Brightness=k.br cc.Contrast=.12 for _,g in R.glows do g[1].FillTransparency=1-.45*k.glow g[1].Enabled=k.glow>0 for i=2,4 do g[i].Brightness=.72*k.glow end end end
-- fighters
local DA=game.ReplicatedStorage.DefaultAnims R.F={}
for i=1,8 do local m=stage["F"..i] R.F["F"..i]={m=m,tracks={},an=m.Humanoid:FindFirstChildOfClass("Animator") or m.Humanoid,arms={}} for _,t in m.Humanoid:GetPlayingAnimationTracks() do t:Stop(0) end end
local function track(f,n) local t=f.tracks[n] if t then return t end local a=DA:FindFirstChild(n) if not a then warn("no clip "..n) return end t=f.an:LoadAnimation(a) t.Priority=Enum.AnimationPriority.Action4 t.Looped=false t:Play(0,.0001,0) f.tracks[n]=t return t end R.track=track
local function weapon(f,n) if f.w==n then return end f.w=n for _,p in f.arms do p[1]:Destroy() end f.arms={} if n then for _,q in stage.Arms[n]:GetChildren() do local c=q:Clone() c.Parent=stage f.arms[#f.arms+1]={c,q:GetAttribute("Off")} end end end
local function sm(k) return k*k*(3-2*k) end
local function rootAt(P,t) if t<=P[1][1] then return P[1] end for i=1,#P-1 do local a,b=P[i],P[i+1] if t<b[1] then local k=(t-a[1])/(b[1]-a[1]) k=b[5]=="out" and 1-(1-k)^2.4 or b[5]=="lin" and k or sm(k) return {t,a[2]+(b[2]-a[2])*k,a[3]+(b[3]-a[3])*k,a[4]+(b[4]-a[4])*k,nil,(a[6] or 0)+((b[6] or 0)-(a[6] or 0))*k} end end return P[#P] end
R.gy=300.35
function R.fight(s,ft) local used={} for _,e in s.f do used[e.m]=true local f=R.F[e.m] weapon(f,e.weapon) local r=rootAt(e.root,ft) f.m.HumanoidRootPart.CFrame=CFrame.new(r[2],R.gy+3+(r[6] or 0),r[3])*CFrame.Angles(0,math.rad(r[4]),0)*CFrame.Angles(math.rad(r[7] or 0),0,0)
  local cur,prev for i,c in e.clips do if ft>=c[1] then prev=cur cur=c end end cur=cur or e.clips[1] local k=prev and math.clamp((ft-cur[1])/.09,0,1) or 1 local want={}
  for _,c in {prev or cur,cur} do local t=track(f,c[2]) if t then local len=math.max(t.Length,.05) local x=(c[3] or 0)+(ft-c[1])*(c[4] or 1) if c[5]=="loop" then x=x%len end want[t]=(want[t] or 0)+(c==cur and k or 1-k) if c==cur or not (prev and prev[2]==cur[2]) then t.TimePosition=math.clamp(x,0,len-.02) end end end
  for _,t in f.tracks do if not t.IsPlaying then t:Play(0,.0001,0) end t:AdjustWeight(math.max(want[t] or 0,.0001),0) t:AdjustSpeed(0) end end
 for n,f in R.F do if not used[n] then f.m.HumanoidRootPart.CFrame=CFrame.new(0,-300,tonumber(n:sub(2))*10) weapon(f,nil) end end end
local function cr(p,k) local n=#p if n==1 then return p[1] end local x=math.clamp(k,0,1)*(n-1) local i=math.min(math.floor(x),n-2) local u=x-i local b,c=p[i+1],p[i+2] local a,d=p[i] or b*2-c,p[i+3] or c*2-b return .5*(b*2+(c-a)*u+(a*2-b*5+c*4-d)*u*u+(b*3-a-c*3+d)*u*u*u) end
function R.ftime(s,q) if not s.slow then return (s.t0 or 0)+q/30*(s.rate or 1) end local ft=s.t0 or 0 for i=1,q do local t,r=ft,s.rate or 1 for _,w in s.slow do if t>=w[1] and t<w[2] then r=w[3] end end ft+=r/30 end return ft end
function R.draw(s,q) if R.now~=s then R.now=s setlook(s) end L.ClockTime=s.clock or R.looks[s.look].clock local t=q/30 local ft=R.ftime(s,q) R.ft=ft local cf=CFrame.lookAt(cr(s.p,t/s.dur),cr(s.l,t/s.dur))
 for _,h in s.push or {} do local d=t-h[1] if d>=0 and d<.4 then local a=d<.1 and d/.1 or 1-(d-.1)/.3 cf*=CFrame.new(math.sin(d*70)*.06*a,math.cos(d*63)*.05*a,-h[2]*a) end end
 local cam=workspace.CurrentCamera cam.CameraType=Enum.CameraType.Scriptable cam.CFrame=cf cam.FieldOfView=s.fov or 50 R.fight(s,ft) for _,e in s.fx or {} do if ft>=e[1] and not e.done and R.live then e.done=true task.spawn(e[2]) end end end
function R.spark(pos,n,size) local a=game.ReplicatedStorage.KuraiCombatFX.ParryBurst:Clone() local p=Instance.new("Part") p.Anchored=true p.CanCollide=false p.CanQuery=false p.Transparency=1 p.Size=V(.2,.2,.2) p.Position=pos p.Parent=stage a.Parent=p for _,e in a:GetChildren() do if e:IsA("ParticleEmitter") then e.TimeScale=.12 e:Emit(n or e:GetAttribute("EmitCount") or 8) end end local l=Instance.new("PointLight") l.Color=C(255,210,140) l.Range=14 l.Brightness=5 l.Parent=p task.spawn(function() for i=1,10 do task.wait() task.wait() l.Brightness=5*(1-i/10) end task.wait(6) p:Destroy() end) end
R.conn=game:GetService("RunService").PreRender:Connect(function() R.frames+=1
 for _,x in lp.PlayerGui:GetChildren() do if x:IsA("LayerCollector") and x~=gui and x.Enabled then x.Enabled=false end end
 if R.frames%5==0 then for _,x in workspace.CurrentCamera:GetChildren() do if x.Name=="Wind" then x:Destroy() end end if lp.Character then for _,x in lp.Character:GetDescendants() do if x:IsA("BasePart") or x:IsA("Decal") then x.LocalTransparencyModifier=1 elseif x:IsA("BillboardGui") or x:IsA("ParticleEmitter") then x.Enabled=false end end end end
 for _,f in R.F do for _,p in f.arms do p[1].CFrame=f.m["Right Arm"].CFrame*p[2] end end
 if R.slides then local i=math.floor(R.sub/R.per)+1 if i>#R.slides then R.slides=nil R.done=true strip(0) return end local e,f=R.slides[i],R.sub%R.per R.sub+=1 if f==0 then for _,x in e.shot.fx or {} do x.done=nil end end R.draw(e.shot,math.max(0,math.floor(e.k*e.shot.dur*30))) strip(f>=R.per-3 and i or 0) return end
 local s=R.shot if not s then return end R.sub+=1 local z=R.sub%R.hold if z==0 then R.q+=1 if R.q<=math.floor(s.dur*30) then R.draw(s,R.q-1) else R.done=true end strip(0) elseif R.q>=1 and R.q<=math.floor(s.dur*30) then strip(R.q) end end)
function R.sheet(l,per) R.live=false R.shot=nil R.per=per or 14 R.sub=0 R.done=false R.slides=l while not R.done do task.wait() end task.wait(.4) end
function R.arm(n) local s=R.B[n] R.live=false R.armed=s R.shot=nil R.now=nil local far=R.last~=s.look R.last=s.look for i=1,far and 110 or 25 do task.wait() R.draw(s,0) end end
function R.go(nx) local s=R.armed for _,e in s.fx or {} do e.done=nil end R.live=true R.sub=0 R.q=0 R.done=false R.shot=s while not R.done do task.wait() end R.shot=nil strip(0) task.wait(.3) if nx then R.arm(nx) end return "ok" end
local n={} for _,a in DA:GetChildren() do if a.Name:find("^Hit%d") or a.Name:find("React") or a.Name:find("Recoil") or a.Name:find("Run") or a.Name:find("Sprint") or a.Name:find("KStaff") or a.Name:find("HeavyBlade") or a.Name:find("Counter") or a.Name:find("Idle") or a.Name:find("Stagger") or a.Name:find("Fall") or a.Name:find("Hurt") or a.Name:find("Walk") then n[#n+1]=a.Name end end table.sort(n)
local len={} for _,k in {"Hit0","Hit4","Katana0","Katana1","Katana2","Katana3","Katana4","KatanaBlock","KatanaCounter","Block","DashW"} do local t=track(R.F.F1,k) if t then for i=1,30 do if t.Length>0 then break end task.wait(.1) end len[#len+1]=k.."="..string.format("%.2f",t.Length) end end
return table.concat(n," ").."\n"..table.concat(len," ")

---------------------------------------------------------------- block 4
local R=_G.Rig local V=Vector3.new local B=R.B local gy=R.gy local Z=24206
local function P(x,y,z) return V(x,gy+y,z) end
local function hit(x,z,n) return function() R.spark(P(x,3.4,z),n or 10) end end R.hit=hit
-- side view on the street, A left (faces +x), B right
B.d1={look="night",dur=1.8,fov=50,p={P(1.5,1.5,Z+14),P(.4,1.9,Z+11)},l={P(0,3.4,Z)},slow={{1.0,1.22,.35}},push={{1.5,.9}},f={{m="F2",weapon="Katana",root={{0,-11,Z,-90},{1.0,-2.1,Z,-90,"lin"}},clips={{0,"SwordRun",0,1,"loop"},{.8,"Katana0",.05,1}}},{m="F6",weapon="Katana",root={{0,11,Z,90},{1.0,2.1,Z,90,"lin"}},clips={{0,"SwordRun",.2,1,"loop"},{.8,"Katana1",.05,1}}}},fx={{1.08,hit(0,Z,14)}}}
B.d2={look="night",dur=2.4,fov=46,p={P(-5,2.2,Z+11),P(4,2.4,Z+11)},l={P(0,3.2,Z)},push={{.28,.7},{.82,.5},{1.42,.8}},f={{m="F2",weapon="Katana",root={{0,-2,Z,-90},{.9,-1.4,Z,-90},{1.5,-1.9,Z,-90}},clips={{0,"Katana0",.02,1},{.5,"Katana1",0,1},{1.1,"KatanaBlock",.1,1},{1.38,"KatanaCounter",0,1},{1.8,"Katana2",0,1}}},{m="F6",weapon="Katana",root={{0,1.9,Z,90},{.9,2.4,Z,90},{1.5,1.9,Z,90},{2.4,2.6,Z,90}},clips={{0,"KatanaIdle",0,1,"loop"},{.27,"Stuns1",0,1.5},{.62,"KatanaBlock",.2,1},{.8,"BlocksSharp1",0,1},{1.1,"Katana2",0,1},{1.42,"Recoil",0,1},{2.1,"Stuns2",0,1.5}}}},fx={{.8,hit(.6,Z,5)},{1.4,hit(0,Z,14)}}}
B.d3={look="night",dur=2.2,fov=56,p={P(9.5,1.0,Z+4.5),P(8.5,1.2,Z+4)},l={P(0,3.4,Z)},slow={{.78,1.0,.3}},push={{.28,.4},{.9,.9}},f={{m="F2",weapon="Katana",root={{0,-2,Z,-90},{.8,-1.4,Z,-90}},clips={{0,"Katana3",.02,1},{.5,"Katana4",0,1},{1.5,"KatanaIdle",0,1,"loop"}}},{m="F6",weapon="Katana",root={{0,1.9,Z,90},{.8,2.2,Z,90},{1.25,18,Z-1,90,"out",0}},clips={{0,"KatanaIdle",0,1,"loop"},{.27,"Stuns1",0,1.5},{.8,"Stuns3",0,1}}}}}
B.d4={look="night",dur=3,fov=44,p={P(5,1.6,Z+11),P(3,2,Z+8.5)},l={P(-1,3.4,Z)},f={{m="F2",weapon="Katana",root={{0,-1,Z,-60}},clips={{0,"KatanaIdle",0,1,"loop"}}}}}
-- the four weapons, same place, other fighters
local function duo(a,b,w,c1,hitT,c2,spd) return {look="night",dur=1.8,fov=48,p={P(-4.5,1.8,Z+9.5),P(-2.5,2,Z+8.5)},l={P(.4,3.3,Z)},push={{hitT/(spd or 1),.8}},f={{m=a,weapon=w,root={{0,-2.6,Z,-90},{hitT,-1.6,Z,-90}},clips={{0,c1,0,spd or 1},{hitT+.38,c2,0,spd or 1}}},{m=b,root={{0,1.8,Z,90},{hitT,1.8,Z,90},{hitT+.2,2.6,Z,90,"out"},{hitT+.72,2.6,Z,90},{hitT+1.0,12,Z,90,"out"}},clips={{0,"Block",.1,1},{hitT,"Stuns1",0,1.5},{hitT+.7,"Stuns3",0,1}}}}} end
B.w1=duo("F3","F8",nil,"Hit0",.27,"Hit4") B.w2=duo("F1","F5","Katana","Katana1",.27,"Katana4") B.w3=duo("F4","F6","Black Rod","KStaff0",.27,"KStaff4") B.w4=duo("F7","F2","Executioner's Blade","HeavyBlade0",.3,"HeavyBlade4")
local a={} for _,e in {{"d1",.1},{"d1",.6},{"d1",.95},{"d2",.12},{"d2",.35},{"d2",.6},{"d2",.95},{"d3",.13},{"d3",.5},{"d3",.7},{"d4",1},{"w1",.16},{"w1",.45},{"w2",.16},{"w2",.45},{"w3",.16},{"w3",.45},{"w4",.18},{"w4",.45}} do a[#a+1]={shot=B[e[1]],k=e[2]} end R.pre=a return "ok"

---------------------------------------------------------------- block 5
task.wait(1.5) local R=_G.Rig local V=Vector3.new local B=R.B local gy=R.gy local Z=24206 for _,f in R.F do f.w=nil end
R.looks.night.exp=.58
local function P(x,y,z) return V(x,gy+y,z) end local hit=R.hit
local function wide(s,d,sep) s.fov+=d for i,e in s.f do for _,r in e.root do r[2]+=(i==1 and -1 or 1)*sep end end end
for _,n in {"d1","d2"} do wide(B[n],7,.8) end wide(B.d3,2,.6) for _,n in {"w1","w2","w3","w4"} do wide(B[n],9,.75) end
B.d1.f[1].root[1][2]=-9 B.d1.f[2].root[1][2]=9
-- parry in the square at dusk: hero F1 parries F5
local Q=24078 local function H(x,y,z) return V(x,gy+y,z) end
B.p1={look="dusk",dur=2.4,fov=50,rate=.45,slow={{.3,.42,.12}},p={H(-6.5,1.7,Q+10),H(-5,2,Q+8.5)},l={H(.2,3.4,Q)},push={{.95,1}},f={{m="F5",weapon="Katana",root={{0,-4.6,Q,-90},{.28,-2.7,Q,-90},{.6,-3.3,Q,-90}},clips={{0,"Katana0",0,1},{.33,"Recoil",0,1}}},{m="F1",weapon="Katana",root={{0,2.4,Q,90}},clips={{0,"KatanaBlock",.1,1},{.27,"KatanaCounter",0,1},{.72,"KatanaBlock",.2,1}}}},fx={{.3,function() R.spark(H(-.2,3.5,Q+.3),16) end}}}
B.p2={look="dusk",dur=2.4,fov=54,p={H(7.5,1.4,Q+9),H(5.5,1.8,Q+8.5)},l={H(-.6,3.2,Q)},slow={{1.32,1.5,.35}},push={{.27,.6},{.77,.6},{1.4,1}},f={{m="F1",weapon="Katana",root={{0,2.6,Q,90},{.5,1.8,Q,90},{1.3,1.2,Q,90}},clips={{0,"Katana1",0,1},{.5,"Katana2",0,1},{1.05,"Katana4",0,1}}},{m="F5",weapon="Katana",root={{0,-2.6,Q,-90},{.8,-3.2,Q,-90},{1.36,-3.4,Q,-90},{1.85,-17,Q,-90,"out"}},clips={{0,"Recoil",.2,1},{.27,"Stuns1",0,1.5},{.77,"Stuns2",0,1.5},{1.36,"Stuns3",0,1}}}}}
-- fists in the morning light on the square: F3 against F8
B.f1={look="dawn",dur=2.4,fov=55,p={H(-7,1.6,Q+9.5),H(3,2,Q+10)},l={H(0,3.3,Q)},push={{.28,.7},{.76,.7},{1.24,.7},{1.72,.7}},f={{m="F3",root={{0,-3.2,Q,-90},{.27,-2.6,Q,-90},{1.9,-1,Q,-90}},clips={{0,"Hit0",0,1},{.48,"Hit1",0,1},{.96,"Hit2",0,1},{1.44,"Hit3",0,1}}},{m="F8",root={{0,2.2,Q,90},{.3,2.2,Q,90},{2.0,4.2,Q,90}},clips={{0,"Block",.1,1},{.28,"Stuns1",0,1.5},{.76,"Stuns2",0,1.5},{1.24,"Stuns3",0,1.5},{1.72,"Stuns1",0,1.5}}}}}
B.f2={look="dawn",dur=2.2,fov=58,p={H(10.5,1.0,Q+5),H(9.5,1.3,Q+4.6)},l={H(-.4,3.4,Q)},slow={{.3,.5,.3}},push={{.55,1}},f={{m="F3",root={{0,-2.4,Q,-90},{.3,-1.6,Q,-90}},clips={{0,"Hit4",0,1},{1.3,"KickIdle",0,1,"loop"}}},{m="F8",root={{0,2.4,Q,90},{.38,2.5,Q,90},{.85,19,Q-1,90,"out"}},clips={{0,"Stuns2",.2,1},{.38,"Stuns3",0,1}}}}}
-- one against three, night, street
B.t1={look="night",dur=2.4,fov=52,p={P(0,1.8,Z+12.5),P(0,2.1,Z+9.5)},l={P(0,3.6,Z-6)},f={{m="F4",weapon="Katana",root={{0,0,Z,0}},clips={{0,"KatanaIdle",0,1,"loop"}}},{m="F5",weapon="Katana",root={{0,-1.5,Z-22,180},{2.4,-2.6,Z-9,180,"lin"}},clips={{0,"SwordRun",0,.8,"loop"}}},{m="F6",weapon="Black Rod",root={{0,2.2,Z-23,180},{2.4,2.8,Z-10,180,"lin"}},clips={{0,"SwordRun",.2,.8,"loop"}}},{m="F7",weapon="Katana",root={{0,.4,Z-27,180},{2.4,.2,Z-14,180,"lin"}},clips={{0,"SwordRun",.35,.8,"loop"}}}}}
B.t2={look="night",dur=2.4,fov=56,p={P(-7.5,1.8,Z+10),P(-6,2.2,Z+9)},l={P(.6,3.2,Z-1)},push={{.55,.8},{1.33,.8}},f={{m="F4",weapon="Katana",root={{0,-.6,Z,-90},{.8,-.2,Z,-90},{.95,-.2,Z,90},{1.7,-.2,Z,90}},clips={{0,"KatanaBlock",.1,1},{.27,"Katana4",0,1},{1.05,"Katana1",0,1},{1.7,"KatanaIdle",0,1,"loop"}}},{m="F5",weapon="Katana",root={{0,7,Z,90},{.4,4.4,Z,90,"lin"},{.56,4.4,Z,90},{1.05,17,Z-1,90,"out"}},clips={{0,"SwordRun",0,1,"loop"},{.3,"Katana0",0,1},{.56,"Stuns3",0,1}}},{m="F7",weapon="Katana",root={{0,-12,Z,-90},{1.2,-5,Z,-90,"lin"},{1.34,-5,Z,-90},{1.9,-15,Z-1,-90,"out"}},clips={{0,"SwordRun",0,1,"loop"},{1.1,"Katana2",0,1},{1.34,"Stuns3",0,1}}}}}
local a={} for _,e in {{"d1",.5},{"d1",.75},{"d2",.12},{"d2",.6},{"d3",.13},{"d3",.62},{"d4",1},{"w2",.16},{"w3",.4},{"w4",.3},{"p1",.3},{"p1",.5},{"p2",.3},{"p2",.72},{"f1",.12},{"f1",.75},{"f2",.4},{"f2",.6},{"t1",1},{"t2",.24},{"t2",.6}} do a[#a+1]={shot=B[e[1]],k=e[2]} end R.pre=a return #R.F.F2.arms.." "..#workspace.TESTING_Fight.Arms.Katana:GetChildren()
