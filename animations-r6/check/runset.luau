-- KuraiSlices 2026-12-23: sword run and its one-shots with the handle fixed in the fist (Grip = identity); the arm turns instead. Saves into ServerStorage.KuraiGripClips.
local M=require(game:GetObjects("rbxasset://kurai/frames.rbxmx")[1])
local V3,CF,ID=Vector3.new,CFrame.new,CFrame.identity local FPS=60 local TILT={0,1}
local JR,JL for _,x in M.J do if x[2]=="Right Arm" then JR=x elseif x[2]=="Left Arm" then JL=x end end
local function smooth(u) u=math.clamp(u,0,1) return u*u*(3-2*u) end
-- arm direction a, blade direction b -> rotation of the right arm with the blade straight across the fist
local function frame(a,b) a=a.Unit b=(b-a*a:Dot(b)).Unit return CFrame.fromMatrix(Vector3.zero,b:Cross(-a),-a,-b) end
local function clip(name,n,pri,loop) return {name=name,n=n,t={},tr={["Right Arm"]={},Grip={}},c={loop=loop or false,len=n/FPS,marks={},par={},pri=pri}} end
-- the joint sits on the inside of the arm, so a rolled arm would drift: work with the shoulder point in the middle of the arm (torso space)
local function tfOf(J,rot,s) return J[3]:Inverse()*(CF(s)*rot*CF(0,-.5,0))*J[4]:Inverse() end
local function sh(J,tf) return (J[3]*tf*J[4])*V3(0,.5,0) end
local function rotOf(J,tf) return J[3].Rotation*tf.Rotation*J[4].Rotation end
local I=M.CORE.idle
-- 1. the hold: arm as in the empty-handed run (same height), a little closer to the body so the blade can point straight right
local L=M.load("Run") local n=math.floor(L.len*FPS+.5) local E=clip("SwordRun",n,"Action",true) local OUT=.05
for i=0,n do local t=math.min(i/FPS,L.len-1e-6) E.t[i]=i/FPS local P=M.pose({{I,0},{"Run",t}}) local W=M.fk(M.ROOT,P,TILT) local d=-W["Right Arm"].UpVector
	local z=math.sqrt(math.max(0,1-d.Y*d.Y-OUT*OUT)) local a=V3(OUT,d.Y,z) local w=frame(a,V3(1,0,0))
	E.tr["Right Arm"][i]=tfOf(JR,W.Torso.Rotation:Inverse()*w,sh(JR,P["Right Arm"])) E.tr.Grip[i]=ID end
M.save(E,"SwordRun")
-- 2. guard <> run and run > cut: the arm goes round the outside over one waypoint. All in torso space, both ends exact
local function arc(A,V,B,u) local x=A:Lerp(V,u) local y=V:Lerp(B,u) return x:Lerp(y,u) end
local function lefts(E,A,B,T) E.tr["Left Arm"]={} for i=0,E.n do local b=type(B)=="function" and B(i/FPS)["Left Arm"] or B["Left Arm"] E.tr["Left Arm"][i]=(A["Left Arm"] or ID):Lerp(b or ID,smooth(i/FPS/T)) end end
local guard=M.pose({{I,0},{"KatanaIdle",0}}) local run=M.pose({{I,0},{"Run",.1},{"SwordRun",.1}})
local function one(name,T,N,A,B,via,pri) local E=clip(name,math.floor(N*FPS+.5),pri) local ra=rotOf(JR,A["Right Arm"])
	for i=0,E.n do local t=i/FPS E.t[i]=t local b=type(B)=="function" and B(t) or B local u=smooth(t/T) local tb=b["Right Arm"]
		E.tr["Right Arm"][i]=tfOf(JR,arc(ra,via,rotOf(JR,tb),u),sh(JR,A["Right Arm"]):Lerp(sh(JR,tb),u)) E.tr.Grip[i]=ID end
	lefts(E,A,B,T) M.save(E,name) end
one("SwordRunIn",.2,.2,guard,run,frame(V3(.55,-.83,-.1),V3(.9,.25,-.6)),"Action4")
one("SwordRunOut",.2,.2,run,guard,frame(V3(.55,-.83,-.1),V3(.9,.25,-.6)),"Action4")
-- the cut below starts at 0.08 s at half speed for 0.16 s (CombatCore.fromRun)
local function under(k) local c=M.load(k) return function(t) return M.pose({{I,0},{k,math.min(c.len,t<.16 and .08+t*.5 or t)}}) end end
one("SwordRunCut",.15,.30,run,under("Katana0"),frame(V3(.9,-.35,.1),V3(.1,.6,.75)),"Action4")
one("SwordRunHeavy",.17,.25,run,under("KatanaHeavy"),frame(V3(.9,-.35,.1),V3(.1,.6,.75)),"Action4")
return M
