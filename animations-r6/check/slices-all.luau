-- KuraiSlices 2026-12-23: builds everything (cuts, sword run, running cut) and measures the joints between the clips
local L=function(n) return require(game:GetObjects("rbxasset://kurai/"..n..".rbxmx")[1]) end
local o={L("slices-build")} local M=L("runset") local B=L("slash") local C=M.CORE local K="KatanaIdle"
for k,p in {RunSlashL=.01,RunSlashR=.21} do B.make(M,k,p) end
for _,k in {"RunSlashL","RunSlashR"} do o[#o+1]=k.." "..(M.scan(k,{w={"Katana"},under={C.idle},tilt={0,1},two=true})).." "..(M.slice(M.frames(k,{{C.idle,0}}),.2,0,{0,1})) end
for _,k in {"SwordRun","SwordRunIn","SwordRunOut","SwordRunCut","SwordRunHeavy"} do o[#o+1]=k.." "..(M.slice(M.frames(k,{{C.idle,0},{K,0},{"Run",0}}),.1,0,{0,1})) end
-- joints; F keeps the range of the blade in the fist over all of them
local F={999,-999,999,-999} local sim=M.sim M.sim=function(a,b,c) local T,S=sim(a,b,c) for _,x in M.blade(T) do F[1]=math.min(F[1],x.ang) F[2]=math.max(F[2],x.ang) F[3]=math.min(F[3],x.roll) F[4]=math.max(F[4],x.roll) end return T,S end
M.SETS[1][6]={"Katana"} o[#o+1]=M.chains({Katana=true})
local tl=function(t) return {0,math.clamp((.25-t)/.15,0,1)} end
for _,p in {0,.1,.2,.3} do local function base() return {{C.idle,"Core",0,0},{K,"Idle",0,0},{"Run","Movement",0,0,.1,.1,pos=p},{"SwordRun","Action",0,0,.1,.1,pos=p}} end
	for n,s in {Katana0="SwordRunCut",KatanaHeavy="SwordRunHeavy"} do local x=base() x[5]={n,"Action",.1,.08,rate=.5,pos=.08,ev={{.26,"rate",1}}} x[6]={s,"Action4",.1,.03} local _,_,r=M.judge(M.sim(x,1.4),{w="Katana",two=true,tilt=tl}) o[#o+1]=("run>%s stride %.1f %s"):format(n,p,r) end end
for k,p0 in {RunSlashL=.01,RunSlashR=.21} do for _,d in {-.08,0,.08} do local s=.4 local p=(p0+d-s)%.4
	local x={{C.idle,"Core",0,0},{K,"Idle",0,0},{"Run","Movement",0,0,s,.1,pos=p},{"SwordRun","Action",0,0,s,.1,pos=p},{k,"Action",s,.08},{"Run","Movement",s+.47,.18,pos=B.phase(p0,.47)%.4},{"SwordRun","Action",s+.6,.05}}
	local _,_,r=M.judge(M.sim(x,1.5),{w="Katana",two=true,tilt={0,1}}) o[#o+1]=("run>%s>run off %.2f %s"):format(k,d,r) end
	local x={{C.idle,"Core",0,0},{K,"Idle",0,0},{k,"Action",0,0,.47,.08},{"Katana1","Action",.47,.08}} local _,_,r=M.judge(M.sim(x,1.2),{w="Katana",two=true}) o[#o+1]=k..">Katana1 "..r end
o[#o+1]=("in the fist over all joints: angle %.1f..%.1f roll %.1f..%.1f"):format(unpack(F))
return table.concat(o,"\n")
