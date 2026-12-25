-- KuraiAirSlices 2026-12-23: exported clips (pack\air.rbxmx) > settle into the live guard > contacts > ServerStorage.KuraiGripClips (temporary). The handle stays put.
shared.KGF={} local M=require(game:GetObjects("rbxasset://kurai/frames.rbxmx")[1]) local fo=M.folder() local o={}
local SRC={KatanaA1="KatanaAir0",KatanaA2="KatanaAir1",KatanaA3="KatanaAir2",KatanaA4="KatanaAir3",KatanaA5="KatanaAir4",KatanaDC="KDrawCut",KatanaSP="KSpinSlash"}
local HIT={KDrawCut=.15,KSpinSlash=.25} local ORDER={"KatanaA1","KatanaA2","KatanaA3","KatanaA4","KatanaA5","KatanaDC","KatanaSP"}
local got={} for _,k in game:GetObjects("rbxasset://kurai/air.rbxmx")[1]:GetChildren() do local d=fo:FindFirstChild(k.Name) if d then d:Destroy() end k.Parent=fo got[k.Name]=true end
for _,s in ORDER do if got[s] then local n=SRC[s] local air=n:find("Air")~=nil local case={{w={"Katana"},under={air and M.CORE.fall or M.CORE.idle,"KatanaIdle"},two=true,air=air}}
	local E=M.edit(s) E.name=n
	if air then M.tail(E,"KatanaIdle",.40,.50) elseif n=="KDrawCut" then M.tail(E,"KatanaIdle",.46,.70,5) else M.tail(E,"KatanaIdle",.60,.85,5) end
	-- the guard has no legs: in the air they go back to the hanging legs of the fall
	if air then local F=M.sample(M.load(M.CORE.fall),.2) for _,j in {"Right Leg","Left Leg"} do local l=E.tr[j] for f=24,E.n do local u=(f-23)/(E.n-23) u=u*u*(3-2*u) l[f]=l[f]:Lerp(F[j] or CFrame.identity,u) end end end
	for f=0,E.n do E.tr.Grip[f]=CFrame.identity end
	local a=E.tr["Left Arm"] for _=1,3 do local q={} for f=1,E.n-1 do q[f]=a[f]:Lerp(a[f-1]:Lerp(a[f+1],.5),.5) end for f,v in q do a[f]=v end end
	if not air then M.lift(E,case) end local c=M.clear(E,case,{joints={"Left Arm","Right Arm","Head"},max=30,passes=10}) if not air then M.lift(E,case) end M.save(E,n)
	local T=M.frames(n)
	o[#o+1]=n.." clear: "..c.." | "..(M.scan(n,case[1])).."\n   "..(M.slice(T,HIT[n] or .2)) fo:FindFirstChild(s):Destroy() task.wait() end end
shared.KAB=table.concat(o,"\n")
return M
