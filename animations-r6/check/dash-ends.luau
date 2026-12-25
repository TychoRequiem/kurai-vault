-- KuraiSlices 2026-12-23: every way a dash can end, with the tracks, priorities and fades of Input. return D: D.tracks(M,dir,weapon,ctx,ids) D.report(M,ids)
local D={} local C
D.T0=.5 D.E=.9
-- dir W/WL/A/D/S ; weapon nil/"Katana" ; ctx = "run","idle","walk" on the ground, "airrun","airidle","airwalk"
function D.tracks(M,dir,w,ctx,ids) C=M.CORE ids=ids or {} local function N(n) return ids[n] or n end
	local air=ctx:sub(1,3)=="air" local to=air and ctx:sub(4) or ctx local k=w=="Katana" local t0,e=D.T0,D.E local tl=1.35 local l={} local function put(x) l[#l+1]=x end
	if k then put{"KatanaIdle","Idle",0,0} end
	local base=to=="idle" and C.idle or C.walk
	if air then put{C.jump,"Core",0,0,.3,.3} put{C.fall,"Core",.3,.3,tl,.15} put{base,"Core",tl,.15} else put{base,"Core",0,0} end
	local clip="Dash"..dir if dir=="S" and k then clip="DashSArmed" end
	local ph=dir=="W" and .245 or .445 local st=dir=="W" and .07 or .27
	if to=="run" and not air then local p0=(st-t0)%.4 local function pos(S) for _,s in S do if s.d[1]==N(clip) then return (ph+s.pos-.4)%.4 end end end
		put{"Run","Movement",0,0,pos=p0,ev={{e,"pos",pos}}} if k then put{N("SwordRun"),"Action3",0,0,pos=p0,ev=ids.v1 and {{e,"pos",pos}} or {{t0,"rate",1+((ph-(p0+t0)+.2)%.4-.2)/.4},{e,"rate",1},{e,"pos",pos}}} end put{N(clip),"Action2",t0,.1,e,.13}
	else
		local hold=air and to=="run" and not ids.v1 put{N(clip),"Action2",t0,.1,hold and tl+.137 or e,hold and .13 or air and .3 or .22,ev=air and {{t0+.12,"rate",.55},{e,"rate",hold and .1 or 1},{tl+.017,"rate",1}} or nil} -- hold: the stride is kept until the landing
		if k and to=="run" and not ids.v1 then put{N("SwordRun"),"Action3",t0,.12} put{N("SwordRunIn"),"Action4",t0,0} elseif k and dir~="S" then put{N("SwordRun"),"Action3",t0,.12,e+.06,.1} put{N("SwordRunIn"),"Action4",t0,0} put{N("SwordRunOut"),"Action4",e,.03} end
		if air then if to=="run" then put{"Run","Movement",tl,.18,ev=not ids.v1 and {{tl+.017,"pos",function(S) for _,s in S do if s.d[1]==N(clip) then return (ph+s.pos-.4)%.4 end end end}} or nil} if k and ids.v1 then put{N("SwordRun"),"Action",tl+.017,.12} put{N("SwordRunIn"),"Action4",tl+.017,.05} end elseif not k then put{"Land","Movement",tl,.05} end end
	end
	return l,2.1
end
function D.tilt(dir,ctx) local v=({W={0,1},WL={0,1},A={-1,0},D={1,0},S={0,-1}})[dir] local run=ctx=="run" return function(t) local u=run and 1 or math.clamp(math.min((t-D.T0)/.1,(D.E+.15-t)/.15),0,1) return {v[1]*u,v[2]*u} end end
function D.one(M,dir,w,ctx,ids) local l,dur=D.tracks(M,dir,w,ctx,ids) local T=M.sim(l,dur) local tl=D.tilt(dir,ctx) local a,b=math.floor(D.E*60+1.5),math.floor((D.E+.75)*60+.5)
	local q={} for i,tf in T do local W=M.fk(CFrame.new(0,3,0),tf,tl((i-1)/60)) local lv=W.Torso.LookVector q[i]={yaw=math.deg(math.atan2(-lv.X,-lv.Z)),pit=math.deg(math.asin(lv.Y)),r=(W.Torso:Inverse()*W["Right Arm"]*Vector3.new(0,-1,0)),l=(W.Torso:Inverse()*W["Left Arm"]*Vector3.new(0,-1,0))} end
	-- how far something leaves the range between the pose at the end of the dash and the settled pose
	local function pop(f) local x,y=f(q[a]),f(q[b]) local lo,hi=math.min(x,y),math.max(x,y) local m,at=0,0 for i=a,b do local v=f(q[i]) local d=math.max(v-hi,lo-v) if d>m then m,at=d,(i-1)/60-D.E end end return m,at end
	local y,yt=pop(function(z) return z.yaw end) local r,rt=pop(function(z) return z.r.Y end) local le,lt=pop(function(z) return z.l.Y end)
	-- lean while still moving at dash speed
	local up=99 for i=math.floor((D.T0+.12)*60+1),a do up=math.min(up,math.abs(q[i].pit)) end
	local air=ctx:sub(1,3)=="air" local _,_,s=M.judge(T,{w=w and {w} or {},two=w~=nil,tilt=tl,air=air and function(t) return t<1.45 end or nil})
	local fa,fr=0,0 if w then for _,x in M.blade(T) do fa=math.max(fa,math.abs(x.ang-90)) fr=math.max(fr,math.abs(x.roll)) end end
	return ("%s%s>%s yaw at end %.0f, over %.0f@%.2f | arm pop R %.2f@%.2f L %.2f@%.2f | lean min %.0f%s | %s"):format(dir,w and "+katana" or "",ctx,q[a].yaw,y,yt,r,rt,le,lt,up,w and (" fist off %.0f roll %.0f"):format(fa,fr) or "",s),T
end
function D.report(M,ids) local o={} for _,w in {false,"Katana"} do for _,d in {"W","WL","A","D","S"} do for _,c in {"run","idle","walk","airrun","airidle","airwalk"} do if (c=="run" or c=="airrun") and d~="W" and d~="WL" or d=="WL" and c~="run" then continue end o[#o+1]=(D.one(M,d,w or nil,c,ids)) end task.wait() end end return table.concat(o,"\n") end
D.OLD={DashW="127420035704041",DashA="110983558787036",DashD="104824427228523",DashS="94244857426084",SwordRun="84394743740910",v1=true}
return D
