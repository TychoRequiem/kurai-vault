-- The film rig of 26 December, step by step as it was run in the CLIENT of a running test of Leaf (paste the blocks one after another; they share _G.Rig). Later blocks correct numbers of earlier ones.
-- How to use it, and what to do before and after: vault-inbox/2026-12-26-helper-tiktok.md. The recorder is Studio's own (video_capture), at most 30 seconds a take; grab.py and many.py turn takes into the bank.

---------------------------------------------------------------- block 1
-- FILM RIG v2 (client, only inside a running test): every drawn frame moves the world exactly 1/30 s
local lp=game.Players.LocalPlayer
local L=game.Lighting
local CS=game:GetService("CollectionService")
if _G.Rig and _G.Rig.conn then _G.Rig.conn:Disconnect() end
if _G.Rig and _G.Rig.gui then _G.Rig.gui:Destroy() end
if _G.Rig and _G.Rig.crowd then _G.Rig.crowd:Destroy() end
local R={frames=0} _G.Rig=R
-- the game's own drawing of people and cloth pauses; the same modules are stepped by the rig
for _,n in {"KuraiNPCClient","KuraiVillageLife"} do local s=lp.PlayerScripts:FindFirstChild(n) if s then s.Enabled=false end end
task.wait(.3)
for _,f in workspace:GetChildren() do if f.Name=="KuraiPeople" then f:Destroy() end end
local K=game.ReplicatedStorage.KuraiNPC
local Routine,Config=require(K.Routine),require(K.Config)
local Crowd=require(lp.PlayerScripts.KuraiNPCClient.Crowd)
local live=K.Live
R.data=Routine.Load(live.Public.Value) R.Routine=Routine
local folder=Instance.new("Folder") folder.Name="KuraiPeople" folder.Parent=workspace
R.crowd=Crowd.new(Routine,Config,R.data,live,folder)
R.cloth={} for _,p in CS:GetTagged("KuraiSway") do if p:IsA("BasePart") then R.cloth[#R.cloth+1]={p,p.CFrame,math.random()*6.28,p:GetAttribute("Sway") or 4} end end
R.lamps=CS:GetTagged("NightLantern")
local g=Instance.new("ScreenGui") g.Name="FilmStrip" g.IgnoreGuiInset=true g.DisplayOrder=99999 g.ResetOnSpawn=false g.Parent=lp.PlayerGui R.gui=g
local bar=Instance.new("Frame") bar.BackgroundColor3=Color3.new() bar.BorderSizePixel=0 bar.Position=UDim2.new(0,0,1,-20) bar.Size=UDim2.new(1,0,0,20) bar.Parent=g
R.bits={} for i=0,14 do local f=Instance.new("Frame") f.BorderSizePixel=0 f.Position=UDim2.fromOffset(i*24+4,2) f.Size=UDim2.fromOffset(16,16) f.BackgroundColor3=Color3.new() f.Parent=bar R.bits[i]=f end
local function strip(q) local par=0 for i=0,13 do local b=bit32.extract(q,i) par+=b R.bits[i].BackgroundColor3=b==1 and Color3.new(1,1,1) or Color3.new() end R.bits[14].BackgroundColor3=(q>0 and par%2==0) and Color3.new(1,1,1) or Color3.new() end
local function cr(p,k) local n=#p if n==1 then return p[1] end
 local x=math.clamp(k,0,1)*(n-1) local i=math.min(math.floor(x),n-2) local u=x-i
 local b,c=p[i+1],p[i+2] local a=p[i] or b*2-c local d=p[i+3] or c*2-b
 return 0.5*((b*2)+(c-a)*u+(a*2-b*5+c*4-d)*u*u+(b*3-a-c*3+d)*u*u*u) end
local function soft(k,e) return k+(k*k*(3-2*k)-k)*e end
R.done=true
-- shot: p,l = points of camera and look; dur; clock; day = second of the village day at the start; fov; ease; pre = frames to settle
function R.draw(s,q)
 local cam=workspace.CurrentCamera local t=q/30 local k=soft(math.clamp(t/s.dur,0,1),s.ease or 0)
 L.ClockTime=s.clock2 and s.clock+(s.clock2-s.clock)*k or s.clock
 local cf=CFrame.lookAt(cr(s.p,k),cr(s.l,k))
 if s.hand then local h=s.hand cf*=CFrame.Angles(math.rad(h*(math.sin(t*1.1)+.5*math.sin(t*2.3+1))),math.rad(h*(math.sin(t*.9+2)+.5*math.sin(t*1.9))),math.rad(h*.5*math.sin(t*.7))) end
 cam.CameraType=Enum.CameraType.Scriptable cam.CFrame=cf cam.FieldOfView=s.fov2 and s.fov+(s.fov2-s.fov)*k or s.fov or 45
 R.crowd:Step(((s.day or 700)+t)%1500,cf.Position,nil,1/30)
 local parts,frames={},{}
 for _,e in R.cloth do local part,rest=e[1],e[2] if part.Parent and (rest.Position-cf.Position).Magnitude<130 then
  local h=part.Size.Y/2 local gust=.6+.4*math.sin(t*.37+rest.X*.02)
  parts[#parts+1]=part frames[#frames+1]=rest*CFrame.new(0,h,0)*CFrame.Angles(math.rad(e[4])*gust*math.sin(t*1.5+e[3]),0,math.rad(e[4]*.4)*gust*math.sin(t*2.3+e[3]*2))*CFrame.new(0,-h,0) end end
 if #parts>0 then workspace:BulkMoveTo(parts,frames,Enum.BulkMoveMode.FireCFrameChanged) end
end
R.conn=game:GetService("RunService").PreRender:Connect(function(dt)
 R.frames+=1
 for _,x in lp.PlayerGui:GetChildren() do if x:IsA("LayerCollector") and x~=g and x.Enabled then x.Enabled=false end end
 if lp.Character then for _,x in lp.Character:GetDescendants() do if x:IsA("BasePart") or x:IsA("Decal") then x.LocalTransparencyModifier=1 elseif x:IsA("BillboardGui") or x:IsA("ParticleEmitter") then x.Enabled=false end end end
 local s=R.shot if not s then return end
 R.q+=1
 local n=math.floor(s.dur*30)
 if R.q<=0 then R.draw(s,0) strip(0) elseif R.q<=n then R.draw(s,R.q-1) strip(R.q) else R.draw(s,n-1) strip(0) R.done=true end
end)
function R.play(s) local dark=(s.clock<6 or s.clock>=17.7) if R.dark~=dark then R.dark=dark for _,p in R.lamps do p.MaterialVariant=dark and "KR_LanternPaper" or "KR_Linen" end end
 for _,x in workspace:GetDescendants() do if x:IsA("ParticleEmitter") then x.TimeScale=.33 end end
 R.shot=s R.q=-(s.pre or 12) R.done=false end
R.play{p={Vector3.new(0,304,24215)},l={Vector3.new(0,308,24100)},dur=1,clock=18.2,fov=50}
local f0=R.frames task.wait(3)
return "fps "..(R.frames-f0)/3 .." cloth "..#R.cloth.." lamps "..#R.lamps.." people "..#R.data.People.." rad "..workspace.StreamingTargetRadius.." min "..workspace.StreamingMinRadius.." water "..tostring(workspace.Terrain.WaterWaveSpeed).." fov mode "..tostring(workspace.CurrentCamera.FieldOfViewMode)

---------------------------------------------------------------- block 2
-- FILM RIG part 2: hold = drawn frames per film frame (the recorder misses some), look = extra picture settings, slides = many stills for a contact sheet
local R=_G.Rig local lp=game.Players.LocalPlayer
R.hold=2 R.sub=0
R.conn:Disconnect()
local function strip(q) local par=0 for i=0,13 do local b=bit32.extract(q,i) par+=b R.bits[i].BackgroundColor3=b==1 and Color3.new(1,1,1) or Color3.new() end R.bits[14].BackgroundColor3=(q>0 and par%2==0) and Color3.new(1,1,1) or Color3.new() end
R.conn=game:GetService("RunService").PreRender:Connect(function()
 R.frames+=1
 for _,x in lp.PlayerGui:GetChildren() do if x:IsA("LayerCollector") and x~=R.gui and x.Enabled then x.Enabled=false end end
 if R.frames%5==0 and lp.Character then for _,x in lp.Character:GetDescendants() do if x:IsA("BasePart") or x:IsA("Decal") then x.LocalTransparencyModifier=1 elseif x:IsA("BillboardGui") or x:IsA("ParticleEmitter") then x.Enabled=false end end end
 if R.slides then local n=#R.slides local i=math.floor(R.sub/R.per)+1 if i>n then R.slides=nil R.done=true strip(0) return end
  local s=R.slides[i] s.dur=1 local f=R.sub%R.per R.sub+=1 R.draw(s,f) strip(f>=R.per-3 and i or 0) return end
 local s=R.shot if not s then return end
 R.sub+=1 if R.sub%R.hold~=0 then return end
 R.q+=1 local n=math.floor(s.dur*30)
 if R.q<=0 then R.draw(s,0) strip(0) elseif R.q<=n then R.draw(s,R.q-1) strip(R.q) if s.each then s.each(R.q/30) end else R.draw(s,n-1) strip(0) R.done=true end
end)
function R.sheet(list,per) R.shot=nil R.per=per or 9 R.sub=0 R.done=false R.slides=list end
return "ok"

---------------------------------------------------------------- block 3
local R=_G.Rig local V=Vector3.new
local function s(px,py,pz,lx,ly,lz,clock,fov,day) return {p={V(px,py,pz)},l={V(lx,ly,lz)},clock=clock,fov=fov or 45,day=day or 700} end
R.sheet({
 s(0,304,24330, 0,312,24230, 6.6), s(0,301,24262, 0,309,24150, 17.4), s(14,303,24222, -4,308,24120, 6.4), s(-6,336,24250, 0,322,24000, 17.6),
 s(60,352,24230, -20,322,23950, 6.3), s(0,303,24120, 0,330,24060, 17.2,60), s(30,303,24060, -30,306,24010, 19.5,45,790), s(-30,303,24110, 40,306,24050, 17.5,45,790),
 s(-167,304,23970, -160,303,23900, 6.5), s(0,303,23960, 0,322,23840, 19), s(90,330,24100, -60,330,23850, 18.6), s(-120,304,23850, -140,304,23830, 9,60),
 s(-540,345,24560, -540,345,24640, 6.5), s(-500,330,24620, -560,345,24590, 18), s(500,306,24160, 440,305,24180, 19.5), s(60,303,24430, 0,312,24340, 18.3),
 s(0,306,24470, 0,315,24340, 6.4), s(-104,304,24560, 0,304,24480, 17.5), s(200,340,24200, 0,330,23950, 17.4), s(22,302,24190, 10,304,24150, 18.5),
 s(0,420,24330, 0,300,23950, 6.4)},9)
while not R.done do task.wait() end task.wait(.4) return R.frames

---------------------------------------------------------------- block 4
-- FILM RIG part 3: light. s.sun = wanted direction to the sun (finds clock and latitude), s.look = {atmosphere, colour}, s.glow = lanterns lit 0..1
local R=_G.Rig local L=game.Lighting local V=Vector3.new
for _,x in workspace.CurrentCamera:GetChildren() do if x.Name=="Wind" then x:Destroy() end end
R.shot=nil
local lat0,cl0=41.733,L.ClockTime
R.grid={} for lat=-85,85,5 do L.GeographicLatitude=lat for c=5.5,18.5,.125 do L.ClockTime=c R.grid[#R.grid+1]={lat,c,L:GetSunDirection()} end end
L.GeographicLatitude=lat0
function R.sunfor(d) d=d.Unit local b,bd for _,g in R.grid do local x=g[3]:Dot(d) if not bd or x>bd then b,bd=g,x end end return b[2],b[1],bd end
R.leaf=workspace.KuraiRegions.Leaf
R.lampsRed,R.lampsYel={}, {}
for _,m in R.leaf:GetDescendants() do if m:IsA("MeshPart") then if m.Name=="lamp" and m.Parent.Name=="lanterns" then table.insert(R.lampsRed,m) elseif m.Name=="AtlasBG" and m.Parent.Name=="p_lantern" then table.insert(R.lampsYel,m) end end end
if R.glowF then R.glowF:Destroy() end
R.glowF=Instance.new("Folder") R.glowF.Name="FilmGlow" R.glowF.Parent=workspace
R.glows={}
for _,m in R.lampsRed do
 local h=Instance.new("Highlight") h.Adornee=m h.FillColor=Color3.fromRGB(255,84,30) h.OutlineTransparency=1 h.FillTransparency=1 h.DepthMode=Enum.HighlightDepthMode.Occluded h.Parent=R.glowF
 R.glows[#R.glows+1]={h,m}
 -- light under every lantern of the string (they hang evenly along the longest side)
 local long=math.max(m.Size.X,m.Size.Y,m.Size.Z) local ax=(m.Size.X==long and m.CFrame.XVector) or (m.Size.Y==long and m.CFrame.YVector) or m.CFrame.ZVector
 for i=-1,1 do local p=Instance.new("Part") p.Anchored=true p.CanCollide=false p.CanQuery=false p.CanTouch=false p.Transparency=1 p.Size=V(.2,.2,.2) p.Position=m.Position+ax*long*.33*i-V(0,3.2,0) p.Parent=R.glowF
  local l=Instance.new("PointLight") l.Color=Color3.fromRGB(255,140,70) l.Range=22 l.Brightness=0 l.Shadows=false l.Parent=p R.glows[#R.glows][2+i+2]=l end
end
for _,m in R.lampsYel do local l=Instance.new("PointLight") l.Color=Color3.fromRGB(255,178,96) l.Range=14 l.Brightness=0 local a=Instance.new("Attachment") a.Position=V(0,-1.5,0) a.Parent=m l.Parent=a R.glows[#R.glows+1]={false,m,l} end
function R.glow(k) for _,g in R.glows do if g[1] then g[1].FillTransparency=1-.5*k g[1].Enabled=k>0 end for i=(g[1] and 3 or 3),5 do if g[i] then g[i].Brightness=k*(g[1] and 1.1 or 1.6) end end end end
local cc=L:FindFirstChild("FilmCC") or Instance.new("ColorCorrectionEffect") cc.Name="FilmCC" cc.Parent=L
local sr=L:FindFirstChild("FilmRays") or Instance.new("SunRaysEffect") sr.Name="FilmRays" sr.Parent=L sr.Intensity=0 sr.Spread=.8
local A=L.Atmosphere
R.base={d=A.Density,h=A.Haze,g=A.Glare,c=A.Color,dec=A.Decay,exp=L.ExposureCompensation,amb=L.Ambient,out=L.OutdoorAmbient,br=L.Brightness}
R.looks={
 plain={},
 dawn={d=.33,h=1.6,g=.6,c=Color3.fromRGB(255,214,176),dec=Color3.fromRGB(196,120,90),exp=.55,out=Color3.fromRGB(118,112,128),br=3.2,rays=.18,tint=Color3.fromRGB(255,244,230),con=.12,sat=.02},
 gold={d=.3,h=1.8,g=1,c=Color3.fromRGB(255,190,130),dec=Color3.fromRGB(190,96,60),exp=.5,out=Color3.fromRGB(112,98,118),br=3.6,rays=.22,tint=Color3.fromRGB(255,238,220),con=.15,sat=.04},
 dusk={d=.3,h=1.2,g=.2,c=Color3.fromRGB(150,130,170),dec=Color3.fromRGB(120,70,80),exp=.35,amb=Color3.fromRGB(70,64,96),out=Color3.fromRGB(78,76,112),br=1.4,rays=0,tint=Color3.fromRGB(255,246,240),con=.16,sat=.05},
 night={d=.26,h=.6,g=0,c=Color3.fromRGB(92,110,160),dec=Color3.fromRGB(40,48,90),exp=.35,amb=Color3.fromRGB(44,46,76),out=Color3.fromRGB(56,62,100),br=1.2,rays=0,tint=Color3.fromRGB(246,246,255),con=.18,sat=.04},
}
function R.setlook(n,s) local k,b=R.looks[n or "plain"],R.base A.Density=(s and s.dens) or k.d or b.d A.Haze=k.h or b.h A.Glare=k.g or b.g A.Color=k.c or b.c A.Decay=k.dec or b.dec L.ExposureCompensation=(s and s.exp) or k.exp or b.exp L.Ambient=k.amb or b.amb L.OutdoorAmbient=k.out or b.out L.Brightness=k.br or b.br sr.Intensity=k.rays or 0 cc.TintColor=k.tint or Color3.new(1,1,1) cc.Contrast=k.con or 0 cc.Saturation=k.sat or 0 end
local draw0=R.draw0 or R.draw R.draw0=draw0
function R.draw(s,q)
 if R.set~=s then R.set=s if s.sun then s.clock,s.lat=R.sunfor(s.sun) end L.GeographicLatitude=s.lat or lat0 R.setlook(s.look,s) R.glow(type(s.glow)=="number" and s.glow or 0) end
 draw0(s,q) if type(s.glow)=="function" then s.glow(q/30) end end
local c,la,dd=R.sunfor(V(.1,.4,-1)) local c2,l2,d2=R.sunfor(V(-.3,.35,1))
return string.format("red %d yellow %d ; hall sun clock %.2f lat %d fit %.3f ; gate sun %.2f %d %.3f",#R.lampsRed,#R.lampsYel,c,la,dd,c2,l2,d2)

---------------------------------------------------------------- block 5
local R=_G.Rig local V=Vector3.new
local function st(t) t.p={V(0,302.5,24236)} t.l={V(0,309,24120)} t.fov=48 t.day=700 return t end
local function sq(t) t.p={V(-4,303,24122)} t.l={V(0,326,24030)} t.fov=62 t.day=790 return t end
local function top(t) t.p={V(30,350,24262)} t.l={V(-6,322,24050)} t.fov=44 t.day=790 return t end
local a={}
for _,f in {st,sq,top} do
 a[#a+1]=f{look="dawn",sun=V(.5,.45,-1)} a[#a+1]=f{look="gold",sun=V(-.7,.4,-.7)} a[#a+1]=f{look="gold",sun=V(-1,.5,.35)} a[#a+1]=f{look="dawn",sun=V(1,.6,.2)}
 a[#a+1]=f{look="dusk",clock=18.15,glow=1} a[#a+1]=f{look="night",clock=20.5,glow=1} a[#a+1]=f{look="night",clock=23,glow=.6}
end
R.sheet(a,10) while not R.done do task.wait() end task.wait(.4) return "ok"

---------------------------------------------------------------- block 6
-- FILM RIG part 4: actors. The village's own people (Looks) and walking code, sent along a line of our choice
-- s.cast = { {id, path={Vector3...}, speed=, start= seconds late (may be negative), act="walk"} ... } ; s.only=true hides the ordinary crowd
local R=_G.Rig local V=Vector3.new
local K=game.ReplicatedStorage.KuraiNPC
local Config=require(K.Config) local Crowd=require(game.Players.LocalPlayer.PlayerScripts.KuraiNPCClient.Crowd)
local At={Day=1e6}
function At.At(_,person,t,out)
 local c=person.C local d=math.max(0,(t-1000-(c.start or 0)))*(c.speed or 7)
 local P=c.path out.Act=c.act or "walk" out.Time=t-1000 out.Inside=false out.Place=nil
 local n,far=1,0 while n<#P-1 and d>far+(P[n+1]-P[n]).Magnitude do far+=(P[n+1]-P[n]).Magnitude n+=1 end
 if #P==1 then out.Pos=P[1] out.Yaw=c.yaw or 0 out.Walking=false out.Dist=0 return out end
 local a,b=P[n],P[n+1] local len=(b-a).Magnitude local u=math.min(1,(d-far)/len)
 out.Pos=a:Lerp(b,u) out.Yaw=math.atan2(a.X-b.X,a.Z-b.Z) out.Walking=u<1 and t-1000>=(c.start or 0) out.Dist=d if not out.Walking then out.Act=c.stand or "stand" if u>=1 and c.yaw then out.Yaw=c.yaw end end
 return out end
local f2=workspace:FindFirstChild("FilmCast") or Instance.new("Folder") f2.Name="FilmCast" f2.Parent=workspace
local cfg=setmetatable({MaxShown=60,MaxClose=60},{__index=Config})
local draw1=R.draw1 or R.draw R.draw1=draw1
function R.draw(s,q)
 if R.cset~=s then R.cset=s if R.cast then R.cast:Destroy() R.cast=nil end
  if s.cast then local ppl={} for i,c in s.cast do ppl[i]={Id=c[1],C=c} end R.cast=Crowd.new(At,cfg,{People=ppl},K.Live,f2) for i=1,30 do R.cast:Step(1000,s.p[1],nil,.05) end end end
 draw1(s,q)
 if s.only then for _,w in R.crowd.People do if w.Shown then R.crowd:Show(w,false) end end end
 if R.cast then R.cast:Step(1000+q/30,workspace.CurrentCamera.CFrame.Position,nil,1/30) end
end
local ids={} for _,l in K.Live.Looks:GetChildren() do ids[#ids+1]=l.Name..(l:GetAttribute("Fighter") and "*" or "") end table.sort(ids)
R.ids=ids
local a={}
for g=0,math.ceil(#ids/7)-1 do local cast={} for i=1,7 do local id=ids[g*7+i] if id then cast[i]={(id:gsub("%*","")),path={V(-12+i*3.4-1.6,299.6,24200)},yaw=math.pi} end end
 a[#a+1]={p={V(0,303.5,24229)},l={V(0,302.6,24200)},fov=48,look="plain",clock=9.5,cast=cast,only=true} end
R.sheet(a,12) while not R.done do task.wait() end task.wait(.4) return #ids.." "..table.concat(ids," ")

---------------------------------------------------------------- block 7
-- FILM RIG part 5: the bank of shots (R.B), preview of begin and end of each (R.preview)
local R=_G.Rig local V=Vector3.new local lp=game.Players.LocalPlayer local L=game.Lighting
R.conn:Disconnect()
local function strip(q) local par=0 for i=0,13 do local b=bit32.extract(q,i) par+=b R.bits[i].BackgroundColor3=b==1 and Color3.new(1,1,1) or Color3.new() end R.bits[14].BackgroundColor3=(q>0 and par%2==0) and Color3.new(1,1,1) or Color3.new() end
R.conn=game:GetService("RunService").PreRender:Connect(function()
 R.frames+=1
 for _,x in lp.PlayerGui:GetChildren() do if x:IsA("LayerCollector") and x~=R.gui and x.Enabled then x.Enabled=false end end
 if R.frames%5==0 then for _,x in workspace.CurrentCamera:GetChildren() do if x.Name=="Wind" then x:Destroy() end end if lp.Character then for _,x in lp.Character:GetDescendants() do if x:IsA("BasePart") or x:IsA("Decal") then x.LocalTransparencyModifier=1 elseif x:IsA("BillboardGui") or x:IsA("ParticleEmitter") then x.Enabled=false end end end end
 if R.slides then local n=#R.slides local i=math.floor(R.sub/R.per)+1 if i>n then R.slides=nil R.done=true strip(0) return end
  local e=R.slides[i] local s,k=e,0 if e.shot then s,k=e.shot,e.k end s.dur=s.dur or 1 local f=R.sub%R.per R.sub+=1
  R.draw(s,math.max(0,math.floor(k*s.dur*30)-R.per+f)) strip(f>=R.per-3 and i or 0) return end
 local s=R.shot if not s then return end
 R.sub+=1 if R.sub%R.hold~=0 then return end
 R.q+=1 local n=math.floor(s.dur*30)
 if R.q<=0 then R.draw(s,0) strip(0) elseif R.q<=n then R.draw(s,R.q-1) strip(R.q) else R.draw(s,n-1) strip(0) R.done=true end
end)
function R.preview(names,per) local a={} for _,n in names do a[#a+1]={shot=R.B[n],k=.02} a[#a+1]={shot=R.B[n],k=1} end R.sheet(a,per or 14) while not R.done do task.wait() end task.wait(.4) end
local function g(x,z,y) local rp=RaycastParams.new() rp.FilterDescendantsInstances={workspace.FilmCast,lp.Character} rp.RespectCanCollide=true local h=workspace:Raycast(V(x,(y or 304)+4,z),V(0,-40,0),rp) return h and h.Position or V(x,y or 300,z) end R.ground=g
local dawn,gold,side=V(.5,.45,-1),V(-1,.5,.35),V(1,.6,.2)
local B={} R.B=B
B.A_street_night={p={V(1.5,301.6,24240),V(0,303.4,24206)},l={V(0,309,24130)},fov=44,dur=5,look="night",clock=20.5,glow=1,day=700}
B.B_street_dawn={p={V(-15.5,303.6,24243),V(-6,303.4,24232)},l={V(2,307,24150)},fov=46,dur=4.5,look="dawn",sun=dawn,day=525}
B.C_root_dawn={p={V(-3,302.5,24136),V(-1,303.5,24100)},l={V(0,326,24030),V(0,318,24000)},fov=60,dur=5,look="dawn",sun=dawn,day=790}
B.D_roofs_gold={p={V(30,338,24264),V(26,353,24258)},l={V(-4,326,24060),V(-4,322,24060)},fov=42,dur=5,look="gold",sun=gold,day=790}
B.E_follow={p={V(2.5,304.6,24247),V(1.5,304.2,24212)},l={V(0,304,24230),V(0,304.5,24190)},fov=46,dur=5,look="gold",sun=gold,day=700,cast={{"fusae",path={V(0,299.6,24238),V(0,299.6,24170)},speed=7}}}
B.F_gate_dusk={p={V(4,302.2,24318),V(0,303,24282)},l={V(0,306,24200)},fov=46,dur=5,look="night",clock=20.5,glow=1,day=1150}
B.G_lantern_close={p={V(-9,312.6,24228),V(-4,313.6,24225)},l={V(3,314.6,24200)},fov=40,dur=4,look="night",clock=20.5,glow=1,day=700}
B.H_shrine={p={V(-478,309,24524),V(-497,321,24542)},l={V(-560,348,24604)},fov=55,dur=5,look="dawn",sun=V(-.6,.5,.7)}
B.I_forest_night={p={V(380,309,24254),V(398,309,24245)},l={V(455,310,24222)},fov=48,dur=5,look="night",clock=20.5,glow=0,cast={{"toma",path={g(396,24243),g(425,24232),g(450,24220)},speed=6,act="lantern"}}}
B.J_class={p={V(-141,306,23884),V(-137,306,23872)},l={V(-120,304,23820)},fov=58,dur=4,look="gold",sun=gold,day=700}
B.K_canal={p={V(-112,301.5,23940),V(-126,302,23940)},l={V(-167,303,23940)},fov=48,dur=4.5,look="dawn",sun=side,day=700}
B.L_hall_night={p={V(-42,303,23985),V(-30,304,23965)},l={V(16,320,23850)},fov=56,dur=5,look="night",clock=20.5,glow=1,day=1200}
B.M_overview={p={V(-36,425,24350),V(8,404,24318)},l={V(0,310,23980)},fov=42,dur=5,look="dawn",sun=dawn,day=790}
B.N_road_squad={p={V(4,304,24482),V(2,306,24452)},l={V(0,312,24340)},fov=46,dur=5,look="gold",sun=gold,day=700}
B.O_stall={p={V(14,303.5,24072),V(20,303.6,24066)},l={V(45,304,24045)},fov=44,dur=4,look="night",clock=20.5,glow=1,day=790}
local five={"fusae","dosan","shiori","morio","masaki"} local xs={0,-4.2,4.2,-8.4,8.4} local zs={0,1.6,2,4.6,5}
local function squad(z0,z1,dir,extra) local c={} for i,n in five do c[i]={n,path={V(xs[i],299.6,z0+zs[i]*dir),V(xs[i],299.6,z1+zs[i]*dir)},speed=6.6} end for _,e in extra or {} do c[#c+1]=e end return c end R.squad=squad
B.P_squad_front={p={V(0,301.6,24204),V(0,301.6,24236)},l={V(0,304.6,24180),V(0,304.6,24208)},fov=52,dur=5,look="night",clock=20.5,glow=1,only=true,cast=squad(24186,24236,-1)}
B.Q_alone={p={V(-3,302,24242),V(-1.5,302.4,24232)},l={V(0,305,24180)},fov=44,dur=5,look="night",clock=20.5,glow=0,only=true,cast={{"toma",path={V(0,299.6,24226),V(0,299.6,24150)},speed=5.5}}}
B.R_squad_back={p={V(0,302.2,24150),V(0,303.4,24122)},l={V(0,315,24060),V(0,313,24040)},fov=58,dur=5,look="dawn",sun=dawn,only=true,cast=squad(24136,24060,1)}
local names={} for n in B do names[#names+1]=n end table.sort(names) R.names=names return table.concat(names," ")

---------------------------------------------------------------- block 8
local R=_G.Rig local V=Vector3.new local C=Color3.fromRGB
-- nights: more light in the shadows, lanterns less yellow
local n=R.looks.night n.amb=C(74,78,118) n.out=C(84,92,138) n.exp=.55 n.br=1.8 n.con=.12 n.sat=-.04
R.looks.dusk={d=.3,h=1.0,g=.2,c=C(120,128,176),dec=C(70,60,100),exp=.6,amb=C(96,92,124),out=C(112,112,150),br=2,rays=0,tint=C(255,248,242),con=.12,sat=0}
R.looks.gold.amb=C(104,96,120) R.looks.gold.out=C(140,122,134) R.looks.dawn.amb=C(104,104,130) R.looks.dawn.out=C(134,128,142)
for _,g in R.glows do for i=3,5 do if g[i] then g[i].Color=g[1] and C(255,150,86) or C(255,190,120) end end end
function R.glow(k) for _,g in R.glows do if g[1] then g[1].FillTransparency=1-.45*k g[1].Enabled=k>0 end for i=3,5 do if g[i] then g[i].Brightness=k*(g[1] and .9 or .7) end end end end
local B=R.B
B.H_shrine.look="gold" B.H_shrine.sun=V(-.75,.9,.2)
B.E_follow.p={V(4.5,305.4,24253),V(3.5,305,24217)} B.E_follow.fov=42
B.I_forest_night.look="dusk" B.F_gate_dusk.look="night"
R.preview({"E_follow","F_gate_dusk","H_shrine","I_forest_night","L_hall_night","M_overview","N_road_squad","O_stall","P_squad_front","Q_alone","R_squad_back"},13) return "ok"

---------------------------------------------------------------- block 9
local R=_G.Rig local V=Vector3.new local C=Color3.fromRGB local B=R.B
-- five lanterns: copies of the village's stone lantern on the street, only in this running test
R.looks.dark={d=.26,h=.5,g=0,c=C(60,74,120),dec=C(30,36,70),exp=.15,amb=C(44,48,80),out=C(50,56,92),br=1,rays=0,tint=C(246,246,255),con=.14,sat=-.04}
local src for _,m in R.leaf:GetDescendants() do if m.Name=="p_stone_lantern" and m:IsA("Model") and m:FindFirstChild("AtlasBG") then src=m break end end
if R.fiveF then R.fiveF:Destroy() end R.fiveF=Instance.new("Folder") R.fiveF.Name="FilmFive" R.five={}
local xs={-2.7,3.3,-4.4,5.2,-6.2} local zs={24239,24230.5,24221,24210.5,24199}
local bottom do local cf,sz=src:GetBoundingBox() bottom=src:GetPivot().Position.Y-(cf.Position.Y-sz.Y/2) end
for i=1,5 do local m=src:Clone() for _,l in m:GetDescendants() do if l:IsA("Light") then l:Destroy() end end m:PivotTo(CFrame.new(xs[i],299.55+bottom,zs[i])) m.Parent=R.fiveF
 local b=m:FindFirstChild("AtlasBG") local l=Instance.new("PointLight") l.Color=C(255,170,92) l.Range=20 l.Brightness=0 l.Shadows=true local a=Instance.new("Attachment") a.Position=V(0,0,0) a.Parent=b l.Parent=a b.CastShadow=false for _,x in m:GetDescendants() do if x:IsA("BasePart") then x.CastShadow=x.Name~="AtlasBG" and false end end
 R.five[i]={b,l} end
function R.fiveset(ks) for i,f in R.five do local k=ks[i] or 0 f[1].Material=k>.02 and Enum.Material.Neon or Enum.Material.SmoothPlastic f[1].Color=C(58,56,60):Lerp(C(255,176,96),k) f[2].Brightness=3.2*k end end
local on={1.0,1.9,2.8,3.7,4.6}
local who={"fusae","chika","raizo","kenta","sota"}
local cast={} for i=1,5 do local sx=xs[i]>0 and -1 or 1 cast[i]={who[i],path={V(xs[i]+sx*2.9,299.6,zs[i]-.6)},yaw=math.pi+sx*.25} end
B.S_five={p={V(0,307.6,24260),V(0,306.2,24252)},l={V(0,304.6,24215),V(0,306,24205)},fov=50,dur=8,look="dark",clock=22,only=true,cast=cast,
 glow=function(t) if R.fiveF.Parent~=workspace then R.fiveF.Parent=workspace end local ks={} for i=1,5 do local u=math.clamp((t-on[i])/.35,0,1) ks[i]=u*u*(3-2*u)*(1+.12*math.sin(t*9+i*2)*(u<1 and 1 or .35)) end R.fiveset(ks) local g=math.clamp((t-5.3)/1.0,0,1) R.glow(g*g*(3-2*g)) end}
-- heads of possible actors
local a={} local f={"ayane","chie","chika","fusae","genta","masaki","morio","raizo","sota","kenta","toma","kayo"}
for g=0,3 do local c={} for i=1,3 do c[i]={f[g*3+i],path={V(-6.6+i*3.3,299.6,24200)},yaw=math.pi} end a[#a+1]={shot={p={V(0,304.4,24214)},l={V(0,303,24200)},fov=40,look="plain",clock=9.5,cast=c,only=true,dur=1},k=0} end
for _,t in {0,.17,.3,.42,.55,.66,.8,1} do a[#a+1]={shot=B.S_five,k=t} end
local old=R.setlook
R.sheet(a,14) while not R.done do task.wait() end task.wait(.4) R.fiveF.Parent=nil return src:GetFullName().." "..bottom

---------------------------------------------------------------- block 10
local R=_G.Rig local V=Vector3.new local C=Color3.fromRGB local B=R.B
local xs={-2.7,3.3,-4.3,5.0,-5.6} local zs={24229,24217,24203,24187,24169} local ax={.4,6.1,-7.2,7.9,-8.6}
for i,m in R.fiveF:GetChildren() do end
for i,f in R.five do local m=f[1].Parent local p=m:GetPivot().Position m:PivotTo(CFrame.new(xs[i],p.Y,zs[i])) f[2].Range=17 end
function R.fiveset(ks) for i,f in R.five do local k=ks[i] or 0 f[1].Material=k>.02 and Enum.Material.Neon or Enum.Material.SmoothPlastic f[1].Color=C(58,56,60):Lerp(C(255,160,84),k) f[2].Brightness=.95*k end end
local who={"fusae","chika","chie","genta","morio"}
local cast={} for i=1,5 do cast[i]={who[i],path={V(ax[i],299.6,zs[i]-.8)},yaw=math.pi+(ax[i]>0 and -.2 or .2)} end
local S=B.S_five S.cast=cast S.p={V(0,312.5,24248),V(0,310.5,24241)} S.l={V(0,303.2,24208),V(0,304.2,24203)} S.fov=48 S.dur=8
local set0=R.setlook if not R.hook then R.hook=true local d=R.draw R.draw=function(s,q) if s~=S and R.fiveF.Parent then R.fiveF.Parent=nil end d(s,q) end end
local five={"fusae","chie","genta","morio","chika"} local sx={0,-2.9,2.9,-5.4,5.4} local sz={0,2.6,3,5.6,6.2}
function R.squad(x0,z0,x1,z1,sp,n) local c={} local d=V(x1-x0,0,z1-z0).Unit local r=V(-d.Z,0,d.X) for i=1,n or 5 do local o=r*sx[i]-d*sz[i] local a=V(x0,0,z0)+o local b=V(x1,0,z1)+o c[i]={five[i],path={V(a.X,R.ground(a.X,a.Z).Y,a.Z),V(b.X,R.ground(b.X,b.Z).Y,b.Z)},speed=sp or 6.6} end return c end
B.P_squad_front.cast=R.squad(0,24188,0,24236) B.P_squad_front.p={V(1.5,301.8,24210),V(.5,301.8,24238)} B.P_squad_front.l={V(0,304.4,24180),V(0,304.4,24208)} B.P_squad_front.fov=54 B.P_squad_front.dur=4.5
B.R_squad_back.cast=R.squad(0,24132,0,24050) B.R_squad_back.p={V(1,302.4,24150),V(0,303.6,24122)} B.R_squad_back.dur=4.5 B.R_squad_back.look="dawn"
B.Q_alone.look="night" B.Q_alone.exp=.75 B.Q_alone.p={V(-3,302.2,24243),V(-1.2,302.6,24229)} B.Q_alone.dur=4.5
B.H_shrine.p={V(-483,311.5,24529),V(-497,321.5,24542)} B.H_shrine.dur=4.5
B.N_road_squad.p={V(3,304,24458),V(1.5,304.6,24436)} B.N_road_squad.l={V(0,309,24340),V(0,309,24330)} B.N_road_squad.cast=R.squad(0,24446,0,24380) B.N_road_squad.dur=4.5
B.M_overview.p={V(-10,408,24330),V(10,396,24300)} B.M_overview.look="gold" B.M_overview.sun=V(-1,.5,.35) B.M_overview.dur=4.5
B.O_stall.look="gold" B.O_stall.sun=V(-1,.6,-.2) B.O_stall.glow=0 B.O_stall.p={V(20,303.2,24076),V(23,303.4,24070)} B.O_stall.l={V(46,304,24044)}
B.I_forest_night.p={V(394,309.5,24252),V(410,309.5,24243)} B.I_forest_night.l={V(455,310,24222)} B.I_forest_night.cast[1].path={R.ground(408,24243),R.ground(430,24231),R.ground(460,24221)} B.I_forest_night.dur=4.5
local a={} for _,k in {0,.2,.34,.56,.8,1} do a[#a+1]={shot=S,k=k} end
for _,n in {"P_squad_front","R_squad_back","Q_alone","N_road_squad","M_overview","O_stall","I_forest_night"} do a[#a+1]={shot=B[n],k=.02} a[#a+1]={shot=B[n],k=1} end
R.sheet(a,13) while not R.done do task.wait() end task.wait(.4) return "ok"

---------------------------------------------------------------- block 11
-- FILM RIG part 6: final numbers and takes. R.arm(name) goes to the first picture and waits; R.go(next) films it and arms the next
local R=_G.Rig local V=Vector3.new local C=Color3.fromRGB local B=R.B
R.looks.gold.c=C(238,204,176) R.looks.gold.dec=C(160,112,96)
R.squadLast=nil
function R.glow(k) for _,g in R.glows do if g[1] then g[1].FillTransparency=1-.45*k g[1].Enabled=k>0 end for i=3,5 do if g[i] then g[i].Brightness=k*(g[1] and .72 or .7) end end end end
for i,f in R.five do f[2].Range=12 end
function R.fiveset(ks) for i,f in R.five do local k=ks[i] or 0 f[1].Material=k>.02 and Enum.Material.Neon or Enum.Material.SmoothPlastic f[1].Color=C(30,29,32):Lerp(C(255,160,84),k) f[2].Brightness=1.5*k end end
B.M_overview.look="dawn" B.M_overview.sun=V(.5,.45,-1) B.M_overview.p={V(6,410,24330),V(6,396,24296)} B.M_overview.l={V(0,310,23985)}
B.N_road_squad.p={V(4,305,24447),V(2.5,305.4,24432)} B.N_road_squad.l={V(0,309,24340),V(0,309,24330)} B.N_road_squad.cast=R.squad(0,24428,0,24360)
B.I_forest_night.p={V(403,309.5,24248),V(414,309.5,24241)}
B.P_squad_front.p={V(1.5,302,24206),V(.5,302,24234)}
B.S_five.cast=nil local xs={.6,6.2,-7.4,8.2,-8.8} local zs={24228,24216,24202,24186,24168} local who={"fusae","chika","chie","genta","morio"} local c={} for i=1,5 do c[i]={who[i],path={V(xs[i],299.6,zs[i])},yaw=math.pi+(xs[i]>0 and -.2 or .2)} end B.S_five.cast=c
B.T_five_b=B.S_five
for _,s in B do s.dur=math.min(s.dur,s==B.S_five and 8 or 4.3) end
function R.arm(n,from) local s=B[n] R.cset=nil R.set=nil R.want={n,from or 0} R.shot=nil R.slides=nil R.armed=s R.arming=true
 local k=0 repeat task.wait() k+=1 local w=workspace.CurrentCamera R.draw(s,from or 0) until k>30 R.arming=false end
function R.go(next,from) local s=R.armed local f=R.want[2] R.sub=0 R.done=false R.last=math.min(math.floor(s.dur*30),f+132) R.q=f R.shot=s R.arming=false
 while R.q<=R.last and not R.done do task.wait() end R.shot=nil for i=0,14 do R.bits[i].BackgroundColor3=Color3.new() end task.wait(.3) local r="filmed "..R.want[1].." "..f.."-"..R.last if next then R.arm(next,from) end return r end
R.arm("S_five",0) return "armed"

---------------------------------------------------------------- block 12
local R=_G.Rig local V=Vector3.new local C=Color3.fromRGB local B=R.B
local bad=0 local L=game.Lighting
R.looks.dawn.d=.3 R.looks.dawn.h=1.25
R.looks.blue={d=.32,h=1.6,g=0,c=C(84,112,176),dec=C(50,62,120),exp=.5,amb=C(72,80,124),out=C(82,94,146),br=1.6,rays=0,tint=C(252,248,250),con=.12,sat=-.02}
B.B_street_dawn.p={V(-15.5,303.4,24248),V(-7.5,303.4,24246)}
local function cp(s,t) local c={} for k,v in s do c[k]=v end for k,v in t do c[k]=v end return c end
local A=B.A_street_night
local a={}
for _,t in {{look="blue",clock=18.2},{look="blue",clock=18.6},{look="blue",clock=20.5},{look="blue",clock=23.5},{look="blue",clock=5.6}} do a[#a+1]={shot=cp(A,t),k=.8} end
a[#a+1]={shot=cp(B.F_gate_dusk,{look="blue",clock=18.4}),k=.7}
a[#a+1]={shot=cp(B.P_squad_front,{look="blue",clock=18.4}),k=.7}
a[#a+1]={shot=cp(B.Q_alone,{look="blue",clock=18.4,exp=.6}),k=.7}
a[#a+1]={shot=cp(B.I_forest_night,{look="blue",clock=18.4,exp=.7}),k=.7}
a[#a+1]={shot=cp(B.G_lantern_close,{look="blue",clock=18.4}),k=.7}
a[#a+1]={shot=B.B_street_dawn,k=.02} a[#a+1]={shot=B.B_street_dawn,k=.5} a[#a+1]={shot=B.B_street_dawn,k=1}
a[#a+1]={shot=B.C_root_dawn,k=.5}
R.sheet(a,18) while not R.done do task.wait() end task.wait(.4) return "ok"

---------------------------------------------------------------- block 13
local R=_G.Rig local V=Vector3.new local B=R.B
function R.arm(n,from) local s=B[n] local far=R.lastLook~=s.look R.lastLook=s.look R.cset=nil R.set=nil R.want={n,from or 0} R.shot=nil R.slides=nil R.armed=s
 local k=0 repeat task.wait() k+=1 R.draw(s,from or 0) until k>(far and 130 or 60) end
B.E_follow.p={V(3.6,305,24252),V(2.6,304.8,24223)} B.E_follow.l={V(.4,304,24230),V(0,304,24199)}
B.Q_alone.p={V(-2.4,302.2,24242),V(-1,302.8,24226)}
R.arm("F_gate_dusk") return "armed"

---------------------------------------------------------------- block 14
-- FILM RIG part 7: jutsu on the film clock (effects unchanged, only their clock is ours). After jutsufx/ink/preview.luau
local R=_G.Rig local V=Vector3.new local B=R.B local C=Color3.fromRGB
local P={v=0,slow=5.83} _G.InkP=P
P.clock=function() return P.v end P.dt=function() return P.run and 1/60 or 0 end
P.delay=function(t,f,...) local a,s=table.pack(...),P.v return task.spawn(function() while P.v-s<(t or 0) do task.wait() end f(table.unpack(a,1,a.n)) end) end
P.wait=function(t) local s=P.v repeat task.wait() until P.v-s>=(t or 0) end
P.debris={AddItem=function(_,i,t) P.delay(t or 1,function() i:Destroy() end) end}
P.info=function(t,...) return TweenInfo.new(t*P.slow,...) end
local function patch(s) s=s:gsub("os%.clock%(%)","_G.InkP.clock()"):gsub("task%.wait%(","_G.InkP.wait("):gsub("task%.delay%(","_G.InkP.delay(")
 s=s:gsub('game:GetService%("Debris"%)',"_G.InkP.debris"):gsub("TweenInfo%.new%(","_G.InkP.info("):gsub("local function step%(dt%)","local function step(dt)\n\tdt = _G.InkP.dt()"):gsub("cam%.CFrame %*=","local _ = cam.CFrame *") return s end
local K=game.ReplicatedStorage.Kurai
for _,n in {"TESTING_InkPreview","KuraiInkFX"} do local o=workspace:FindFirstChild(n) if o then o:Destroy() end end
local box=Instance.new("Folder") box.Name="TESTING_InkPreview"
for _,m in K:GetChildren() do if m:IsA("ModuleScript") and m.Name:sub(1,3)=="Ink" and #m.Source>0 then local x=Instance.new("ModuleScript") x.Name=m.Name x.Source=patch(m.Source) x.Parent=box end end
K.InkParts:Clone().Parent=box box.Parent=workspace
local X=require(box.InkView) X.FX.load() X.FX.sound=function() end X.FX.shake=function() end P.V=X R.X=X
local home=workspace:FindFirstChild("KuraiInkFX") if home then home.DescendantAdded:Connect(function(d) if d:IsA("ParticleEmitter") then d.TimeScale=1/P.slow end end) end
local pic={} for _,id in X.FX.Sheet do if type(id)=="string" then local d=Instance.new("Decal") d.Texture=id pic[#pic+1]=d end end
game:GetService("ContentProvider"):PreloadAsync(pic)
-- the clock runs only while a shot is being filmed
if R.pconn then R.pconn:Disconnect() end
R.pconn=game:GetService("RunService").PreRender:Connect(function() P.run=(R.shot~=nil and not R.done and R.q>=0) or R.force if P.run then P.v+=1/60 local s=R.shot or R.fs if s and s.events then for _,e in s.events do if not e.done and P.v>=e[1] then e.done=true task.spawn(e[2]) end end end end end)
-- invisible figure where the actor stands: the effects ask it for hands and chest
function R.dummy(at,face) local m=Instance.new("Model") m.Name="FilmDummy" local cf=CFrame.lookAt(at+V(0,3,0),at+V(0,3,0)+face)
 for n,o in {HumanoidRootPart=V(0,0,0),Torso=V(0,0,0),Head=V(0,1.5,0),["Right Arm"]=V(1.5,0,0),["Left Arm"]=V(-1.5,0,0),["Right Leg"]=V(.5,-2,0),["Left Leg"]=V(-.5,-2,0)} do local p=Instance.new("Part") p.Name=n p.Anchored=true p.CanCollide=false p.CanQuery=false p.Transparency=1 p.Size=n=="Torso" and V(2,2,1) or V(1,n=="Head" and 1 or 2,1) p.CFrame=cf*CFrame.new(o) p.Parent=m end
 m.PrimaryPart=m.HumanoidRootPart Instance.new("Humanoid").Parent=m m.Parent=workspace.FilmCast return m end
-- arms: pose[limb]=function(t) -> CFrame relative to the chest, or nil
local dr=R.draw7 or R.draw R.draw7=dr
function R.draw(s,q) dr(s,q) if s.arms and R.cast then local w=R.cast.People[1] local t=q/30 if w and w.Limbs and w.Limbs.Torso then for limb,f in s.arms do local rel=f(t) if rel then local at=w.Limbs.Torso*rel for _,list in {w.Pieces,w.Small} do for _,pc in list do if pc.Limb==limb then pc.Part.CFrame=at*pc.Off pc.At=nil end end end end end end end end
local go0=R.go0 or R.go R.go0=go0
function R.go(n,f) P.v=0 if R.armed.events then for _,e in R.armed.events do e.done=nil end end return go0(n,f) end
local mods={} for _,k in {"charge","fly","end","strike","rise","fall","hit"} do mods[#mods+1]=k.."="..tostring(X[k]~=nil) end
return table.concat(mods," ").." home "..tostring(home)

---------------------------------------------------------------- block 15
local R=_G.Rig local V=Vector3.new local B=R.B local X=R.X local P=_G.InkP
local A=function(x,y,z,a,b,c) return CFrame.new(x,y,z)*CFrame.Angles(math.rad(a),math.rad(b or 0),math.rad(c or 0)) end
local function mix(t,t0,d,a,b) local k=math.clamp((t-t0)/d,0,1) k=k*k*(3-2*k) return a:Lerp(b,k) end
local restR,restL=A(1.5,0,0,0),A(-1.5,0,0,0)
local gy=R.ground(0,24176).Y
local function caster(s,id,at,yaw,face) s.cast={{id,path={at},yaw=yaw}} s.only=true s.dum=R.dummy(at,face) return s end
if R.pconn then R.pconn:Disconnect() end
R.pconn=game:GetService("RunService").PreRender:Connect(function() local s=R.shot P.run=s~=nil and not R.done and R.q>=0 if P.run then local r=s.rate or 1 P.v+=r/60 P.dt=function() return P.run and r/60 or 0 end if s.events then for _,e in s.events do if not e.done and P.v>=e[1] then e.done=true task.spawn(e[2]) end end end end end)
-- 1 fire towards the camera
local s=caster({p={V(3.2,301.6,24209),V(2.6,302,24205)},l={V(-.6,304.4,24176)},fov=46,dur=3.8,look="blue",clock=20.5,glow=1,rate=.5},"fusae",V(0,gy,24176),math.pi,V(0,0,1))
local from=V(0,gy+4.2,24179.5) local to=V(-3.6,305.4,24212)
s.events={{.35,function() X.charge{jutsu="Fire_Ember",char=s.dum,time=.34} end},{.69,function() X.fly{jutsu="Fire_Ember",id="ff"..math.random(1e6),from=from,dir=(to-from).Unit,speed=58,range=100,size=4.2} end}}
s.arms={["Right Arm"]=function(t) return mix(t,.3,.5,restR,A(.75,.75,-.95,100,0,-28)) end,["Left Arm"]=function(t) return mix(t,.3,.5,restL,A(-.75,.75,-.95,100,0,28)) end} B.U_fire_front=s
-- 2 fire away, burst down the street
local s2=caster({p={V(3.4,302.6,24240),V(2.8,303,24235)},l={V(-.4,305,24190)},fov=50,dur=4.2,look="blue",clock=20.5,glow=1,rate=.7},"fusae",V(0,gy,24226),0,V(0,0,-1))
local f2=V(0,gy+4.2,24222.5)
s2.events={{.3,function() X.charge{jutsu="Fire_Ember",char=s2.dum,time=.34} end},{.64,function() s2.id="fb"..math.random(1e6) X.fly{jutsu="Fire_Ember",id=s2.id,from=f2,dir=V(0,.02,-1).Unit,speed=58,range=100,size=4.2} end},{.64+44/58,function() X["end"]{id=s2.id,at=f2+V(0,.9,-44),hit=true} end}}
s2.arms=s.arms B.V_fire_away=s2
-- 3 thunderbolt on the square
local s3=caster({p={V(4.2,301.8,24107),V(3.4,302,24103)},l={V(-.8,312,24062)},fov=62,dur=4.3,look="blue",clock=20.5,glow=1,exp=.8,rate=.55},"chie",V(1,gy,24092),0,V(0,0,-1))
s3.events={{.3,function() X.charge{jutsu="Lightning_Spark",char=s3.dum,time=.6} X.strike{jutsu="Lightning_Spark",id="fs"..math.random(1e6),at=R.ground(-2,24058),wait=.6,radius=7} end}}
s3.arms={["Right Arm"]=function(t) return mix(t,.35,.5,restR,A(1.5,1.6,-.2,170)) end} B.W_bolt=s3
s3.dum["Right Arm"].CFrame=s3.dum.Torso.CFrame*A(1.5,1.6,-.2,170)
-- 4 earth wall on the square
local s4=caster({p={V(8.5,301.4,24112),V(7,301.8,24108)},l={V(-1.5,306,24074)},fov=54,dur=4.2,look="blue",clock=20.5,glow=1,exp=.8,rate=.7},"genta",V(1,gy,24094),0,V(0,0,-1))
s4.events={{.45,function() local at=R.ground(0,24074) X.charge{jutsu="Earth_Rampart",char=s4.dum,time=.5} X.rise{id="fw",jutsu="Earth_Rampart",at=CFrame.lookAt(at,at+V(0,0,-1)),width=18,wait=.5,from=V(1,gy,24091)} end}}
s4.arms={["Right Arm"]=function(t) return t<.9 and mix(t,.2,.4,restR,A(1.3,1.5,-.5,150)) or mix(t,.9,.16,A(1.3,1.5,-.5,150),A(1.1,.1,-1,60)) end,["Left Arm"]=function(t) return t<.9 and mix(t,.2,.4,restL,A(-1.3,1.5,-.5,150)) or mix(t,.9,.16,A(-1.3,1.5,-.5,150),A(-1.1,.1,-1,60)) end} B.X_wall=s4
R.glowx=nil R.arm("U_fire_front") return "armed gy "..gy

---------------------------------------------------------------- block 16
local R=_G.Rig local V=Vector3.new local B=R.B local C=Color3.fromRGB local X=R.X
local b2={} for k,v in R.looks.blue do b2[k]=v end b2.amb=C(104,112,164) b2.out=C(116,128,184) b2.exp=.75 R.looks.blue2=b2
local U=B.U_fire_front U.p={V(3.4,301.9,24199),V(2.8,302.2,24196)} U.l={V(-.5,304.2,24176)} U.look="blue2" U.exp=.6 U.rate=.42
local gy=R.ground(0,24176).Y local from=V(0,gy+4.2,24179.5) local to=V(-2.6,304.6,24201)
U.events[2][2]=function() X.fly{jutsu="Fire_Ember",id="ff"..math.random(1e6),from=from,dir=(to-from).Unit,speed=58,range=60,size=4.2} end
local S2=B.V_fire_away S2.p={V(5.2,302.8,24241),V(4.8,303,24238.5)} S2.l={V(.6,304.6,24196)} S2.look="blue2" S2.exp=.6 S2.rate=.6
local f2=V(0,gy+4.2,24222.5) S2.events[3]={.64+27/58,function() X["end"]{id=S2.id,at=f2+V(0,.5,-27),hit=true} end}
B.W_bolt.look="blue2" B.W_bolt.exp=nil B.W_bolt.p={V(4.6,302,24108),V(3.8,302.2,24104.5)}
local W=B.X_wall W.look="blue2" W.cast[1].C=nil W.cast={{"genta",path={V(-1.5,gy,24228)},yaw=0}} W.dum:Destroy() W.dum=R.dummy(V(-1.5,gy,24228),V(0,0,-1))
W.p={V(5.5,302,24244),V(4.6,302.4,24240.5)} W.l={V(.5,306,24206)} W.fov=52
W.events={{.45,function() local at=R.ground(0,24208) X.rise{id="fw"..math.random(1e6),jutsu="Earth_Rampart",at=CFrame.lookAt(at,at+V(0,0,-1)),width=18,wait=.5,from=V(-1.5,gy,24225)} end}}
R.looks.clear={d=.2,h=.5,g=.2,c=C(214,220,232),dec=C(150,130,130),exp=.5,amb=C(110,106,126),out=C(140,132,142),br=3.2,rays=.12,tint=C(255,244,232),con=.12,sat=.02}
B.M_overview.look="clear" B.M_overview.sun=V(-.6,.42,-.9)
B.N_road_squad.look="clear" B.N_road_squad.p={V(4,302.6,24447),V(2.5,303,24432)} B.N_road_squad.l={V(0,314.5,24340)}
R.arm("U_fire_front") return "armed"

---------------------------------------------------------------- block 17
local R=_G.Rig local V=Vector3.new local B=R.B local C=Color3.fromRGB local X=R.X
local A=function(x,y,z,a,b,c) return CFrame.new(x,y,z)*CFrame.Angles(math.rad(a),math.rad(b or 0),math.rad(c or 0)) end
local b2={} for k,v in R.looks.blue do b2[k]=v end b2.amb=C(104,112,164) b2.out=C(116,128,184) b2.exp=.75 R.looks.blue2=b2
local U=B.U_fire_front U.p={V(3.4,301.9,24199),V(2.8,302.2,24196)} U.l={V(-.5,304.2,24176)} U.look="blue2" U.exp=.6 U.rate=.42
local gy=R.ground(0,24176).Y local from=V(0,gy+4.2,24179.5) local to=V(-2.6,304.6,24201)
U.events[2][2]=function() X.fly{jutsu="Fire_Ember",id="ff"..math.random(1e6),from=from,dir=(to-from).Unit,speed=58,range=60,size=4.2} end
local S2=B.V_fire_away S2.p={V(5.2,302.8,24241),V(4.8,303,24238.5)} S2.l={V(.6,304.6,24196)} S2.look="blue2" S2.exp=.6 S2.rate=.6
local f2=V(0,gy+4.2,24222.5) S2.events[3]={.64+27/58,function() X["end"]{id=S2.id,at=f2+V(0,.5,-27),hit=true} end}
B.W_bolt.look="blue2" B.W_bolt.exp=nil B.W_bolt.p={V(4.6,302,24108),V(3.8,302.2,24104.5)}
local W=B.X_wall W.look="blue2" W.cast={{"genta",path={V(-1.5,gy,24228)},yaw=0}} W.dum:Destroy() W.dum=R.dummy(V(-1.5,gy,24228),V(0,0,-1))
W.p={V(5.5,302,24244),V(4.6,302.4,24240.5)} W.l={V(.5,306,24206)} W.fov=52
W.events={{.45,function() local at=R.ground(0,24208) X.rise{id="fw"..math.random(1e6),jutsu="Earth_Rampart",at=CFrame.lookAt(at,at+V(0,0,-1)),width=18,wait=.5,from=V(-1.5,gy,24225)} end}}
R.looks.clear={d=.2,h=.5,g=.2,c=C(214,220,232),dec=C(150,130,130),exp=.5,amb=C(110,106,126),out=C(140,132,142),br=3.2,rays=.12,tint=C(255,244,232),con=.12,sat=.02}
B.M_overview.look="clear" B.M_overview.sun=V(-.6,.42,-.9)
B.N_road_squad.look="clear" B.N_road_squad.p={V(4,302.6,24447),V(2.5,303,24432)} B.N_road_squad.l={V(0,314.5,24340)}
-- player's eyes: walking / running bob on top of the path. s.bob = {steps per second, height, roll degrees}
local dr=R.drawb or R.draw R.drawb=dr
function R.draw(s,q) dr(s,q) if s.bob then local t=q/30 local w=t*s.bob[1]*math.pi local c=workspace.CurrentCamera c.CFrame*=CFrame.new(math.sin(w)*s.bob[2]*.5,-math.abs(math.cos(w))*s.bob[2],0)*CFrame.Angles(0,0,math.rad(s.bob[3]*math.sin(w))) end
 -- everybody in the cast runs with the arms stretched back
 if s.ninja and R.cast then for _,w in R.cast.People do if w.Limbs and w.Limbs.Torso then local lean=w.Limbs.Torso*CFrame.new(0,-1,0)*CFrame.Angles(math.rad(-24),0,0)*CFrame.new(0,1,0) local rel={Torso=CFrame.new(),Head=A(0,1.5,.1,18),["Right Arm"]=A(1.45,.25,1.05,-74,0,8),["Left Arm"]=A(-1.45,.25,1.05,-74,0,-8)} for _,list in {w.Pieces,w.Small} do for _,pc in list do local r=rel[pc.Limb] if r then pc.Part.CFrame=lean*r*pc.Off pc.At=nil end end end end end end end
local dawn=V(.5,.45,-1) local side=V(1,.6,.2)
B["1_pov_walk"]={p={V(1,304.9,24262),V(-.6,304.9,24238)},l={V(2,307,24200),V(-1,308,24170)},fov=64,dur=4.3,look="dawn",sun=dawn,day=525,bob={3.4,.13,.35}}
B["2_pov_run"]={p={V(1.5,304.6,24250),V(-2,304.6,24215),V(1.5,304.7,24176),V(0,304.6,24138)},l={V(0,306,24200),V(0,306,24170),V(0,307,24120),V(0,312,24060)},fov=74,dur=4,look="clear",sun=side,day=525,bob={6.4,.2,.8}}
B["3_run_one"]={p={V(5,302.2,24226),V(4,302.6,24152)},l={V(0,303.4,24216),V(0,303.8,24142)},fov=56,dur=4,look="clear",sun=side,day=525,ninja=true,cast={{"toma",path={V(0,gy,24214),V(0,gy,24040)},speed=18.5}}}
local sq=R.squad(0,24196,0,24400,17) B["4_run_squad"]={p={V(1.5,301.9,24211),V(.5,302.1,24277)},l={V(0,304,24186),V(0,304,24252)},fov=56,dur=4,look="clear",sun=side,only=true,ninja=true,cast=sq}
local names={"1_pov_walk","2_pov_run","3_run_one","4_run_squad"} local a={} for _,n in names do for _,k in {.05,.5,1} do a[#a+1]={shot=B[n],k=k} end end
R.pov=a return "ok"

---------------------------------------------------------------- block 18
local R=_G.Rig local V=Vector3.new R.clean() local N=R.B.N_road_squad
N.p={V(3,304.6,24449),V(2,305,24436)} N.l={V(0,313,24340)} N.look="gold" N.sun=V(-1,.5,.35)
local o={} for _,n in {"Cracks"} do local c=workspace.TESTING_InkPreview.InkParts:FindFirstChild(n,true) if c then o[#o+1]=c.ClassName.." "..c.Material.Name.." "..c.Color:ToHex().." tr"..c.Transparency for _,d in c:GetChildren() do o[#o+1]=d.Name.." "..d.ClassName.." "..(d:IsA("Decal") and tostring(d.Color3).." z"..d.ZIndex.." tr"..d.Transparency or "") end end end
o[#o+1]="ground "..tostring(R.ground(3,24449)).." "..tostring(R.ground(0,24428))
R.arm("N_road_squad") return table.concat(o,"\n")
