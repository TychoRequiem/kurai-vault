-- KuraiRunCut 2026-12-23: low slash in passing, built on top of the live run (legs, lean and bob stay the run's). Needs check/frames.luau (M).
local V3,CF=Vector3.new,CFrame.new
local B={}
local rad=math.rad
local function smooth(u) u=math.clamp(u,0,1) return u*u*(3-2*u) end
-- cubic through keys {t,value}
local function spline(K,t)
	local n=#K if t<=K[1][1] then return K[1][2] end if t>=K[n][1] then return K[n][2] end
	local i=1 while K[i+1][1]<=t do i+=1 end
	local function m(k) if k==1 or k==n then return K[1][2]*0 end return (K[k+1][2]-K[k-1][2])/(K[k+1][1]-K[k-1][1]) end
	local a,b=K[i],K[i+1] local h=b[1]-a[1] local u=(t-a[1])/h local u2,u3=u*u,u*u*u
	return a[2]*(2*u3-3*u2+1)+m(i)*(h*(u3-2*u2+u))+b[2]*(3*u2-2*u3)+m(i+1)*(h*(u3-u2))
end
local function turn(R,from,to) local ax=from:Cross(to) local an=math.acos(math.clamp(from:Dot(to),-1,1)) if ax.Magnitude<1e-4 then return R end return CFrame.fromAxisAngle(ax.Unit,an)*R end
local TILT={0,1}
B.LEN=.72 B.HOLD=.45
-- speed of the stride (1 = 32 studs/s); the body does 10 studs/s while the cut lasts
B.RATE={{0,1},{.08,.6},{.16,.45},{.42,.45},{.52,.85},{.72,1}}
function B.phase(p0,t) local p,q=p0,0 while q<t-1e-9 do local d=math.min(1/240,t-q) p+=spline(B.RATE,q+d/2)*d q+=d end return p end
-- all directions in character space: +X right, +Y up, -Z forward
B.K={
	yaw={{0,0},{.05,-14},{.11,-30},{.16,-8},{.20,20},{.245,40},{.31,46},{.43,34},{.58,2},{.72,0}},
	legyaw={{0,0},{.05,-4},{.10,-8},{.14,2},{.18,14},{.23,20},{.31,20},{.45,12},{.60,0},{.72,0}},
	pitch={{0,0},{.11,3},{.20,-4},{.30,-5},{.45,0},{.72,0}},
	roll={{0,0},{.11,-5},{.20,4},{.30,7},{.45,3},{.60,0},{.72,0}},
	fwd={{0,0},{.11,.1},{.20,-.3},{.30,-.35},{.45,-.15},{.60,0},{.72,0}},
	swing={{0,1},{.10,1},{.20,1.12},{.32,1.12},{.50,1},{.72,1}},
	arm={{.05,V3(.45,-.25,.86)},{.11,V3(.62,-.5,.6)},{.155,V3(.82,-.56,-.02)},{.20,V3(.4,-.62,-.68)},{.245,V3(-.25,-.68,-.69)},{.31,V3(-.5,-.66,-.56)},{.43,V3(-.38,-.72,-.58)},{.50,V3(.12,-.86,-.5)},{.57,V3(.5,-.8,.15)},{.64,V3(.42,-.35,.8)}},
	blade={{.05,V3(.95,-.05,.3)},{.11,V3(.78,-.08,.62)},{.155,V3(.93,-.06,.1)},{.20,V3(.2,-.05,-.97)},{.245,V3(-.8,0,-.58)},{.31,V3(-.96,.1,.22)},{.43,V3(-.92,.2,.05)},{.50,V3(-.55,.12,-.8)},{.57,V3(.45,.02,-.88)},{.64,V3(.97,-.02,-.2)}},
	edge={{.05,V3(-.25,-.85,-.4)},{.11,V3(-.5,-.5,-.7)},{.155,V3(-.2,-.25,-.95)},{.20,V3(-.96,-.2,-.2)},{.245,V3(-.55,-.25,.8)},{.31,V3(.1,-.6,.8)},{.43,V3(-.15,-.98,.1)},{.50,V3(0,-1,0)},{.57,V3(0,-1,0)},{.64,V3(0,-1,0)}},
	left={{.05,V3(-.4,-.05,.9)},{.11,V3(-.55,-.35,.72)},{.20,V3(-.55,-.35,.75)},{.31,V3(-.62,-.15,.77)},{.45,V3(-.5,-.05,.86)}},
	reach={{0,0},{.11,-.12},{.20,.12},{.30,.1},{.45,0},{.72,0}},
}
function B.pose(M,p0,t)
	local K=B.K local J={} for _,x in M.J do J[x[2]]=x end
	local base=M.pose({{M.CORE.idle,0},{"Run",B.phase(p0,t)},{"SwordRun",B.phase(p0,t)}}) local R=M.fk(CF(),base,TILT)
	local w={HumanoidRootPart=CF()} local tf={}
	local T=CFrame.Angles(rad(spline(K.pitch,t)),0,0)*R.Torso.Rotation*CFrame.Angles(0,rad(spline(K.yaw,t)),0)*CFrame.Angles(0,0,rad(spline(K.roll,t)))
	w.Torso=T+R.Torso.Position+V3(0,0,spline(K.fwd,t))
	-- a limb turned to a wanted rotation (character space) on its own joint, offset as in the run
	local function put(j,rot,off) local x=J[j] local a=w[x[1]]*x[3] local r=a.Rotation:Inverse()*rot*x[4].Rotation:Inverse() tf[j]=CF(off)*r w[j]=a*tf[j]*x[4] end
	local ly=CFrame.Angles(0,rad(spline(K.legyaw,t)),0) local sw=spline(K.swing,t)
	local function legs() for _,l in {"Right Leg","Left Leg"} do local q=R[l].Rotation local d=-q.UpVector local a=math.atan2(-d.Z,-d.Y) put(l,ly*CFrame.Angles(a*(sw-1),0,0)*q,base[l].Position) end end
	-- the body rides on the lower foot, as high above the ground as in the run
	legs() local lowR,low=M.feet(R),M.feet(w) local want=math.max(-3,math.min(lowR,-2.9)) w.Torso+=V3(0,want-low,0) legs()
	put("Head",CFrame.Angles(0,rad(spline(K.yaw,t)*.12),0)*R.Head.Rotation,base.Head.Position)
	local function run(p) return M.fk(CF(),M.pose({{M.CORE.idle,0},{"Run",p},{"SwordRun",p}}),TILT) end
	local e0,e1=run(p0),run(B.phase(p0,B.LEN))
	local function keys(k,a,b) local o={{0,a}} for _,x in k do o[#o+1]=x end o[#o+1]={B.LEN,b} return o end
	local tie=math.max(smooth((t-.60)/(B.LEN-.60)),1-smooth(t/.05))
	for _,s in {{"Right Arm",K.arm},{"Left Arm",K.left}} do local j=s[1]
		local d=spline(keys(s[2],-e0[j].UpVector,-e1[j].UpVector),t).Unit
		local r=turn(w.Torso.Rotation,-w.Torso.UpVector,d):Lerp(R[j].Rotation,tie)
		put(j,r,base[j].Position+(j=="Right Arm" and J[j][3].Rotation:Inverse()*V3(0,0,-spline(K.reach,t)) or Vector3.zero)) end
	local d=spline(keys(K.blade,e0.Grip.LookVector,e1.Grip.LookVector),t).Unit local e=spline(keys(K.edge,-e0.Grip.UpVector,-e1.Grip.UpVector),t)
	e=(e-d*e:Dot(d)).Unit local g=CFrame.fromMatrix(Vector3.zero,(-e):Cross(-d),-e,-d):Lerp(R.Grip.Rotation,tie)
	local x=J.Grip local a=w["Right Arm"]*x[3] local r=a.Rotation:Inverse()*g*x[4].Rotation:Inverse()
	tf.Grip=CF(r.LookVector*base.Grip.Position:Dot(base.Grip.LookVector))*r
	local tx=J.Torso local c=tx[3]*CFrame.Angles(rad(14),0,0) tf.Torso=c:Inverse()*w.Torso*tx[4]:Inverse()
	return tf
end
function B.make(M,name,p0)
	local n=math.floor(B.LEN*60+.5) local E={name=name,n=n,t={},tr={},c={loop=false,len=n/60,marks={{"Hit",.2,""}},par={},pri="Action2"}}
	for i=0,n do E.t[i]=i/60 for j,c in B.pose(M,p0,i/60) do E.tr[j]=E.tr[j] or {} E.tr[j][i]=c end end
	return M.save(E,name)
end
return B
