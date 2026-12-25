-- KuraiAirSlices 2026-12-23: old and new side by side for film2: set(M,{"air0"} or {"air","draw","spin"}) returns {list=...}
local OLD={KatanaAir0="18522310264",KatanaAir1="98807567642896",KatanaAir2="109363146500784",KatanaAir3="120943084853646",KatanaAir4="88706114199843",KDrawCut="127870349850719",KSpinSlash="106541461565150"}
local V={{152,3.6,12.5,58,.6},{90,1.4,17,42,.3},{-28,2,15,44,.4}}
return function(M,what) local C=M.CORE local L={}
	local function N(n,old) return old and OLD[n] or n end
	local function up() return 7 end
	for _,k in what do for _,old in {true,false} do local l,dur,y={},1,nil
		if k:sub(1,3)=="air" then y=up l={{C.fall,"Core",0,0},{"KatanaIdle","Idle",0,0}} local t=.2
			if k=="air" then for i=0,4 do l[#l+1]={N("KatanaAir"..i,old),"Action",t,.1} t+=.47 end dur=t+.45 else l[3]={N("KatanaAir"..k:sub(4),old),"Action",t,.1} dur=1 end
		elseif k=="draw" then l={{C.idle,"Core",0,0},{"KatanaIdle","Idle",0,0},{N("KDrawCut",old),"Action",.2,.09}} dur=1.15
		else l={{C.idle,"Core",0,0},{"KatanaIdle","Idle",0,0},{N("KSpinSlash",old),"Action",.2,.1}} dur=1.3 end
		L[#L+1]={(old and "old" or "new")..k,(M.sim(l,dur)),y,V} end end
	-- old and new of one camera behind each other
	return {list=L} end
