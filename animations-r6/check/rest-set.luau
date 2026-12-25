-- KuraiSwordRest 2026-12-23: old (live ids) and new (KuraiGripClips) one after the other for film2: set(M,{"dash","exec","heavy","m2","double","runbig","runtwo","duren"})
local V={{152,3.6,12.5,58,.6},{90,1.4,17,42,.3},{-28,2,15,44,.4}}
local VB={{152,4.2,17,58,.6},{90,1.4,24,42,.3},{-28,2.4,21,44,.4}}
return function(M,what) local C=M.CORE local L={} local DA=game.ReplicatedStorage.DefaultAnims local X,K="Executioner's Blade","Kiba Blades"
	local function id(n) local a=DA[n] return (a:GetAttribute("OldIdSlices") or a.AnimationId):match("%d+") end
	for _,k in what do for _,old in {true,false} do local function N(n,m) return old and id(n) or m or n end local l,dur,cut,w,run
		local function hold(h) l={{C.idle,"Core",0,0},{h,"Idle",0,0}} end
		local function str(n,st,last,m) for i=0,last do l[#l+1]={N(n..i,m and m..i),"Action",.2+i*st,.1,i<last and .2+(i+1)*st or nil,.08} end end
		if k=="dash" then hold("KatanaIdle") l[3]={N("SwiftSlash"),"Action2",.2,.1,.60,.08,rate=1.2} l[4]={"KDrawCut","Action2",.60,.1,1.1,.15,pos=.09} dur=1.5
		elseif k=="exec" then hold("KatanaIdle") l[3]={N("SwordGrip"),"Action",.2,.1} dur=3.4 cut=2.2
		elseif k=="heavy" then hold("BigSwordIdle") str("HeavyBlade",.62,4) dur=3.6 w=X
		elseif k=="m2" then hold("BigSwordIdle") l[3]={N("HeavyBladeHeavy"),"Action",.2,.1} dur=1.6 w=X
		elseif k=="double" then hold("YoneIdle") str("HimRelease",.47,4) dur=2.8 w=K
		elseif k=="duren" then hold("KatanaIdle") str("Durendal",.47,2,"Katana") dur=1.8 w="Durendal"
		elseif k=="runbig" then hold("BigSwordIdle") l[3]={"Run","Movement",0,0} l[4]={N("BigSwordRun","SwordRun"),"Action",0,0} dur=.8 w=X run=true
		elseif k=="runtwo" then hold("YoneIdle") l[3]={"Run","Movement",0,0} l[4]={N("KibaBladesRun"),"Action",0,0} dur=.8 w=K run=true end
		local T=(M.sim(l,dur)) if cut then local q={} for i=math.floor(cut*60),#T do q[#q+1]=T[i] end T=q end
		if k~="dash" then local q={} for i=1,#T,2 do q[#q+1]=T[i] end T=q end L[#L+1]={(old and "old" or "new")..k,T,nil,w==X and VB or V,w,run} end end
	return {list=L} end