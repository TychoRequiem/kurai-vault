-- KuraiSwordRest 2026-12-23: dash and execution (pack\rest.rbxmx), big blade and double swords out of the approved cuts, double sword run > ServerStorage.KuraiGripClips (temporary)
shared.KGF={} local M=require(game:GetObjects("rbxasset://kurai/frames.rbxmx")[1]) local fo=M.folder() local o={} local FPS,CF,ID=60,CFrame.new,CFrame.identity local I=M.CORE.idle
for _,k in game:GetObjects("rbxasset://kurai/rest.rbxmx")[1]:GetChildren() do local d=fo:FindFirstChild(k.Name) if d then d:Destroy() end k.Parent=fo end
local function done(E,n,cases,c,hit) M.save(E,n) local s={} for _,x in cases do for _,w in type(x.w)=="table" and x.w or {x.w} do s[#s+1]=w..(M.scan(n,{w={w},under=x.under,two=true,over=x.over}):gsub("\n"," "):sub(#n+1,120)) end end
	o[#o+1]=n.." clear: "..c.." |"..table.concat(s," | ").."\n   "..(hit and M.slice(M.frames(n),hit) or "") task.wait() end
local function zero(E,g) for f=0,E.n do E.tr[g][f]=ID end end
-- the new two
for _,x in {{"KatanaSW","SwiftSlash",.55,.80,1.0},{"KatanaEX","SwordGrip",2.567}} do local E=M.edit(x[1]) E.name=x[2] local case={{w={"Katana","Masamune"},under={I,"KatanaIdle"}}}
	case[1].two=true if x[4] then M.tail(E,"KatanaIdle",x[4],x[5],3) end zero(E,"Grip") M.lift(E,case) local c=M.clear(E,case,{joints={"Left Arm","Right Arm","Head"},max=30,passes=10}) M.lift(E,case) done(E,x[2],case,c,x[3]) fo:FindFirstChild(x[1]):Destroy() end
-- an approved cut on another clock: map = {{new time, old time},...}
local function clock(src,name,map,marks) local A=M.edit(src) local len=map[#map][1] local n=math.floor(len*FPS+.5) local c=table.clone(A.c) c.len=len c.marks=marks c.par=table.clone(A.c.par) local E={name=name,c=c,n=n,t={},tr={}}
	for j in A.tr do E.tr[j]={} end
	for i=0,n do local t=math.min(len,i/FPS) E.t[i]=t local u=0 for k=2,#map do if t<=map[k][1]+1e-6 then local a,b=map[k-1],map[k] u=a[2]+(b[2]-a[2])*(t-a[1])/(b[1]-a[1]) break end end local f=math.clamp(u*FPS,0,A.n) local lo=math.floor(f) local hi=math.min(A.n,lo+1) for j,l in A.tr do E.tr[j][i]=l[lo]:Lerp(l[hi],f-lo) end end return E end
local BIG={{w={"Executioner's Blade"},under={I,"BigSwordIdle"},two=true}}
local B={[0]="KatanaB1",[2]="KatanaB3",[4]="KatanaB5"} for i=0,5 do local E local n if i<4 then n="HeavyBlade"..i E=clock(B[i] or "Katana"..i,n,{{0,0},{.267,.20},{.60,.45},{.92,.70}},{{"Hit",.267},{"ComboEnd",.60}}) M.tail(E,"BigSwordIdle",.64,.92) if i%2==1 then M.FAR=90 M.head(E,"HeavyBlade"..i-1,.62,13,"BigSwordIdle") M.FAR=nil end
	elseif i==4 then n="HeavyBlade4" E=clock("KatanaB5",n,{{0,0},{.267,.20},{.70,.60},{1.05,.90}},{{"Hit",.267},{"ComboEnd",.70}}) M.tail(E,"BigSwordIdle",.74,1.05)
	else n="HeavyBladeHeavy" E=clock("KatanaBH",n,{{0,0},{.60,.45},{1.0,.70},{1.4,1.0}},{{"Hit",.60},{"ComboEnd",1.0}}) M.tail(E,"BigSwordIdle",1.04,1.40,5) end
	zero(E,"Grip") M.lift(E,BIG) local c=M.clear(E,BIG,{joints={"Right Arm","Left Arm","Head","Right Leg","Left Leg"},max=35,passes=16}) M.lift(E,BIG) done(E,n,BIG,c,i<5 and .267 or .60) end
do local E=clock("KatanaCounter","SameCounter",{{0,0},{.45,.45}},{{"Hit",.05}}) M.tail(E,"BigSwordIdle",.24,.45) zero(E,"Grip") M.lift(E,BIG) local c=M.clear(E,BIG,{joints={"Right Arm","Left Arm","Head"},max=35,passes=10}) M.lift(E,BIG) done(E,"SameCounter",BIG,c,.05) end
-- double swords: the right blade cuts, the left one stays clear of the body
local TWO={{w={"Kiba Blades","Chakra Longswords"},under={I,"YoneIdle"},two=true}}
local function left(E) E.c=table.clone(E.c) E.c.par=table.clone(E.c.par) E.c.par.LeftGrip="Left Arm" E.tr.LeftGrip={} zero(E,"LeftGrip") zero(E,"Grip") end
for i=0,4 do local len=i<4 and .70 or .90 local e=i<4 and .45 or .60 local n="HimRelease"..i local E=clock((i==0 or i==4) and B[i] or "Katana"..i,n,{{0,0},{len,len}},{{"Hit",.20},{"ComboEnd",e}}) M.tail(E,"YoneIdle",e+.04,len) left(E) M.lift(E,TWO) local c=M.clear(E,TWO,{joints={"Left Arm","Right Arm","Head"},max=50,passes=20}) M.lift(E,TWO) done(E,n,TWO,c,.20) end
do local E=M.edit("SwordRun") E.name="KibaBladesRun" local a=E.tr["Right Arm"] local b={} for f=0,E.n do local x,y,z,r00,r01,r02,r10,r11,r12,r20,r21,r22=a[f]:GetComponents() b[f]=CF(-x,y,z,r00,-r01,-r02,-r10,r11,r12,-r20,r21,r22) end E.tr["Left Arm"]=b left(E) E.c.par["Left Arm"]="Torso" M.save(E,"KibaBladesRun")
	local run=game.ReplicatedStorage.DefaultAnims.Run.AnimationId:match("%d+") for _,w in TWO[1].w do o[#o+1]="run "..w.." "..M.scan(run,{w={w},under={I},over={"KibaBladesRun"},two=true}):gsub("\n"," "):sub(1,130) end end
for _,n in {"KatanaB1","KatanaB3","KatanaB5","KatanaBH"} do fo:FindFirstChild(n):Destroy() end shared.KRB=table.concat(o,"\n") return M
