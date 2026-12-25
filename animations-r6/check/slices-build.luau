-- KuraiSlices 2026-12-23: exported cuts (pack\slices.rbxmx) > settle into the live guard > contacts > ServerStorage.KuraiGripClips.N<name>. The handle stays put.
shared.KGF={} local M=require(game:GetObjects("rbxasset://kurai/frames.rbxmx")[1]) local fo=M.folder()
for _,k in game:GetObjects("rbxasset://kurai/slices.rbxmx")[1]:GetChildren() do local d=fo:FindFirstChild(k.Name) if d then d:Destroy() end k.Parent=fo end
local o={} local case={{w={"Katana"},under={M.CORE.idle,"KatanaIdle"},two=true}}
for i=0,6 do local n=i<5 and "Katana"..i or i==5 and "KatanaHeavy" or "KatanaCounter" local E=M.edit("KatanaS"..(i<5 and i+1 or i==5 and "H" or "C")) E.name=n
	if i<4 then M.tail(E,"KatanaIdle",.46,.70,i==0 and 5 or nil) elseif i==4 then M.tail(E,"KatanaIdle",.62,.90) elseif i==5 then M.tail(E,"KatanaIdle",.74,1,5) else M.tail(E,"KatanaIdle",.28,.45) M.head(E,"KatanaBlock",0,3,"KatanaIdle") end
	for f=0,E.n do E.tr.Grip[f]=CFrame.identity end
	-- the free arm: softened over its neighbours
	local a=E.tr["Left Arm"] for _=1,2 do local q={} for f=1,E.n-1 do q[f]=a[f]:Lerp(a[f-1]:Lerp(a[f+1],.5),.5) end for f,v in q do a[f]=v end end
	M.lift(E,case) local c=M.clear(E,case,{joints={"Left Arm","Right Arm","Head"},max=30,passes=10}) M.lift(E,case) M.save(E,n)
	local T=M.frames(n) o[#o+1]=n.." clear: "..c.." | "..(M.scan(n,case[1])).."\n   "..(M.slice(T,i<5 and .2 or i==5 and .45 or .05)) task.wait() end
shared.KSO=o
return table.concat(o,"\n")
