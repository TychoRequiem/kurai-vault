-- KuraiRunCut 2026-12-23, KuraiSlices 2026-12-23 (blade straight across the fist, handle never moves; the arm, shoulder and torso turn): low slash in passing, built on top of the live run (legs, lean and bob stay the run's). Needs check/frames.luau (M).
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
	-- forearm and blade together, {time, forearm, blade}: directions from (degrees to the right of ahead, degrees up)
	cut={{.06,{120,-64},{88,4}},{.115,{52,-42},{128,12}},{.15,{14,-38},{84,8}},{.175,{-22,-38},{48,2}},{.20,{-66,-36},{6,0}},{.225,{-92,-38},{-30,2}},{.26,{-96,-50},{-64,4}},{.32,{-74,-66},{-92,2}},{.43,{-56,-70},{-88,2}},{.50,{-18,-74},{-30,4}},{.56,{40,-74},{30,4}},{.62,{120,-58},{78,4}}},
	out={{0,V3()},{.11,V3(.05,.05,-.1)},{.20,V3(-.05,.1,-.5)},{.32,V3(-.1,.1,-.5)},{.43,V3(-.1,.05,-.4)},{.62,V3()},{.72,V3()}},
	left={{.05,V3(-.4,-.05,.9)},{.11,V3(-.55,-.35,.72)},{.20,V3(-.55,-.35,.75)},{.31,V3(-.62,-.15,.77)},{.45,V3(-.5,-.05,.86)}},
	reach={{0,0},{.11,-.05},{.20,.2},{.30,.15},{.45,0},{.72,0}},
}
function B.dir(d) local a,e=rad(d[1]),rad(d[2]) return V3(math.sin(a)*math.cos(e),math.sin(e),-math.cos(a)*math.cos(e)) end
function B.frame(a,b) a=a.Unit b=(b-a*a:Dot(b)).Unit return CFrame.fromMatrix(Vector3.zero,b:Cross(-a),-a,-b) end
-- smooth turn through rotations {t,CFrame}: the cubic of spline() on quaternions
local function quat(c) local ax,an=c:ToAxisAngle() local s=math.sin(an/2) return {ax.X*s,ax.Y*s,ax.Z*s,math.cos(an/2)} end
function B.turns(K,t) local q,p=nil,nil local A,W={},{} for i,k in K do q=quat(k[2]) if p and q[1]*p[1]+q[2]*p[2]+q[3]*p[3]+q[4]*p[4]<0 then for z=1,4 do q[z]=-q[z] end end p=q A[i]={k[1],V3(q[1],q[2],q[3])} W[i]={k[1],q[4]} end
	local v,w=spline(A,t),spline(W,t) return CFrame.new(0,0,0,v.X,v.Y,v.Z,w).Rotation end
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
	local tie=math.max(smooth((t-.62)/(B.LEN-.62)),1-smooth(t/.05))
	do local j="Left Arm" local d=spline(keys(K.left,-e0[j].UpVector,-e1[j].UpVector),t).Unit put(j,turn(w.Torso.Rotation,-w.Torso.UpVector,d):Lerp(R[j].Rotation,tie),base[j].Position) end
	-- sword arm: one turn for arm and blade together, around the middle of the shoulder; the hand holds still on the handle
	local Q={{0,e0["Right Arm"].Rotation}} for _,k in K.cut do Q[#Q+1]={k[1],B.frame(B.dir(k[2]),B.dir(k[3]))} end Q[#Q+1]={B.LEN,e1["Right Arm"].Rotation}
	local r=B.turns(Q,t):Lerp(R["Right Arm"].Rotation,tie) local x=J["Right Arm"] local s=(R.Torso:Inverse()*R["Right Arm"])*V3(0,.5,0)+spline(K.out,t)
	local arm=CF(w.Torso*s)*r*CF(0,-.5-spline(K.reach,t),0) tf["Right Arm"]=(w.Torso*x[3]):Inverse()*arm*x[4]:Inverse() w["Right Arm"]=arm tf.Grip=CFrame.identity
	local tx=J.Torso local c=tx[3]*CFrame.Angles(rad(14),0,0) tf.Torso=c:Inverse()*w.Torso*tx[4]:Inverse()
	return tf
end
function B.make(M,name,p0)
	local n=math.floor(B.LEN*60+.5) local E={name=name,n=n,t={},tr={},c={loop=false,len=n/60,marks={{"Hit",.2,""}},par={},pri="Action2"}}
	for i=0,n do E.t[i]=i/60 for j,c in B.pose(M,p0,i/60) do E.tr[j]=E.tr[j] or {} E.tr[j][i]=c end end
	-- contacts and single fast frames; only the sword arm may give way, the handle stays
	M.save(E,name) E=M.edit(name) E.name=name M.dejump(E) M.clear(E,{{w={"Katana"},under={M.CORE.idle},tilt=TILT,two=true}},{joints={"Right Arm"},max=30,passes=6}) for i=0,E.n do E.tr.Grip[i]=CFrame.identity end
	return M.save(E,name)
end
return B
