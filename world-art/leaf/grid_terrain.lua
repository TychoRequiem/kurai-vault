-- Terrain of the eight squares around the Leaf (2026-12-22). Module: run(x0,z0,x1,z1) writes columns; coords are x and z-24000.
local M={}
local T=workspace.Terrain
local noise,abs,min,max,sqrt,floor=math.noise,math.abs,math.min,math.max,math.sqrt,math.floor
local function ss(a,b,x) local t=(x-a)/(b-a) if t<0 then t=0 elseif t>1 then t=1 end return t*t*(3-2*t) end
M.ss=ss
local function n2(x,z,s,o) return noise(x/s+(o or 0),z/s-(o or 0)*.7,(o or 0)*.31) end
-- paths: w = half width, {x,z,y}
M.paths={
 -- diagonals from the gate through the forest ring
 {n="se0",w=6.5,old=true,{12,312,299.6},{70,324,300},{150,322,300},{235,330,301},{305,352,302},{352,392,303},{398,440,304},{420,462,305}},
 {n="sw0",w=6.5,old=true,{-12,312,299.6},{-70,326,300},{-150,322,300},{-232,330,301},{-305,352,302},{-352,392,303},{-392,440,304},{-412,470,304}},
 -- south square side doors
 {n="s_e",w=8,old=true,{330,800,304},{372,800,305},{420,798,308}},
 {n="s_w",w=8,old=true,{-335,850,305},{-372,850,305},{-420,852,306}},
 -- east square
 {n="e1",w=7,old=true,{366,236,302},{398,236,302.5},{450,230,303},{530,205,304},{590,160,305},{640,128,305},{700,96,306},{780,92,306},{850,100,304},{905,100,303.6}},
 {n="e2",w=6,{610,142,305},{596,60,306},{572,8,304},{560,-55,304},{548,-130,306},{540,-250,308},{538,-395,309},{545,-440,307}},
 {n="e3",w=6,{770,92,306},{796,190,308},{800,290,316},{800,380,325},{800,425,329},{800,470,331}},
 {n="e4",w=6,{470,226,303},{508,310,308},{520,390,320},{524,430,326},{535,480,329}},
 {n="e5",w=6,{820,96,305},{856,10,306},{846,-90,306},{812,-250,308},{790,-395,311},{782,-450,307}},
 {n="e6",w=6,old=true,{340,-140,303},{398,-140,303},{450,-140,304},{548,-130,306}},
 -- south-east plateau
 {n="se1",w=6.5,{410,452,304.5},{440,478,310},{480,505,321},{530,530,329},{580,552,331},{600,584,331}},
 {n="se2",w=6,{580,552,331},{650,520,331},{730,494,331},{800,470,331},{862,500,331}},
 {n="se5",w=6,{738,494,331},{760,512,331},{760,545,331}},{n="se6",w=6,{760,700,331},{766,730,331},{768,790,332}},
 {n="se3",w=6,{600,706,331},{560,772,330},{490,800,320},{440,800,310},{400,798,307}},
 {n="se4",w=6,{600,706,331},{680,770,331},{770,790,332},{850,790,333}},
 -- south-west shrine hill
 {n="sw1",w=8,{-405,466,304},{-440,492,304},{-470,517,304}},
 {n="sw2",w=6,{-716,650,364},{-776,628,354},{-806,560,334},{-800,480,318},{-792,425,310},{-788,370,307}},
 {n="sw3",w=6,{-640,764,364},{-610,828,350},{-540,866,328},{-470,862,312},{-405,851,306}},
 {n="sw4",w=6,{-470,517,304},{-476,600,303},{-470,680,303},{-440,720,304},{-440,800,305},{-420,850,305.5}},
 {n="sw5",w=6,{-470,517,304},{-520,470,305},{-534,425,307},{-548,340,305}},
 -- west lake
 {n="w1",w=6,old=true,{-340,90,304},{-398,92,303.5},{-450,62,302},{-487,0,300},{-506,-72,300},{-560,-128,301},{-640,-140,301},{-712,-124,300.5},{-756,-92,300}},
 {n="w2",w=6,{-756,34,300},{-712,72,300.5},{-640,92,301},{-590,96,301.5},{-560,112,301.5}},
 {n="w3",w=6,{-620,100,301.5},{-636,200,304},{-590,290,305},{-548,340,305}},
 {n="w4",w=6,{-636,200,304},{-726,290,306},{-788,370,307}},
 {n="w5",w=6,{-600,-138,301},{-566,-250,303},{-530,-395,304},{-534,-450,302}},
 {n="w6",w=6,old=true,{-340,-190,303},{-398,-190,303},{-450,-172,302},{-520,-104,300.5}},
 {n="w7",w=6,{-815,170,361},{-852,80,361},{-862,10,360},{-862,-78,360},{-846,-180,350},{-812,-280,326},{-782,-395,307},{-788,-450,303}},
 -- north-west marsh
 {n="n1",w=6,{-534,-440,302},{-556,-520,301.5},{-600,-590,304},{-634,-632,318},{-650,-650,322}},
 {n="n2",w=6,{-786,-450,303},{-792,-540,301.5},{-742,-620,307},{-700,-652,320},{-676,-660,322}},
 {n="n3",w=6,{-420,-520,303},{-480,-528,301.5},{-556,-520,301.5}},
 {n="n4",w=6,{-420,-790,304},{-500,-792,301.5},{-590,-752,304},{-636,-700,318},{-650,-684,322}},
 {n="n5",w=6,old=true,{-345,-345,303},{-398,-398,304},{-440,-450,303},{-480,-528,301.5}},
 -- north stump
 {n="no1",w=7,{120,-560,304},{122,-610,305},{128,-660,306},{118,-718,306}},
 {n="no2",w=6,{124,-630,305},{230,-600,306},{340,-560,306},{398,-530,306},{450,-520,304}},
 {n="no3",w=6,{124,-640,305},{0,-640,306},{-130,-630,306},{-250,-590,306},{-398,-524,304},{-420,-520,303}},
 {n="no4",w=6,{-420,-790,304},{-398,-790,305},{-250,-840,307},{0,-878,308},{230,-840,307},{398,-790,306},{450,-780,304}},
 {n="no5",w=6,old=true,{275,-340,303},{280,-398,305},{276,-470,306},{250,-598,306}},
 {n="no6",w=6,old=true,{-275,-340,303},{-280,-398,305},{-276,-470,306},{-250,-590,306}},
 -- north-east battlefield
 {n="b1",w=6,{545,-440,307},{560,-520,304},{610,-590,304}},
 {n="b2",w=6,{782,-450,307},{760,-540,304},{700,-610,305}},
 {n="b3",w=6,{440,-520,304},{520,-560,303},{610,-590,304}},
 {n="b4",w=6,{440,-780,304},{540,-760,303},{620,-720,305}},
 {n="b5",w=6,old=true,{345,-345,303},{398,-398,304},{440,-450,304},{520,-560,303}},
}
-- on the gorge floor / lake shore, written after the water
M.floor={
 {n="g1",w=5.5,b=5,old=true,{330,560,300},{374,556,299.5},{434,570,299.5},{506,612,299.5},{588,622,299.5},{672,592,299.5},{758,592,299.5},{806,622,300},{838,632,301}},
 {n="g2",w=6,b=8,{838,632,301},{872,606,311},{880,560,322},{866,508,331}},
 {n="f1",w=6,b=6,{-742,-96,300},{-770,-80,300},{-788,-60,300},{-790,-30,300},{-788,0,300},{-770,20,300},{-742,38,300}},
}
M.rivers={
 {hw=11,lv=296,bed=289,bank=10,{-556,40},{-512,112},{-470,205},{-440,330},{-428,430},{-432,500},{-442,570},{-418,628},{-374,643}},
 {hw=13,lv=296,bed=288,bank=17,gorge=true,{372,582},{430,598},{500,640},{590,650},{680,620},{760,622},{840,680},{900,712},{965,735}},
 {hw=9,lv=294,bed=288,bank=9,{371,-60},{450,-52},{540,-25},{640,-45},{720,-110},{780,-165}},
 {hw=9,lv=294,bed=288,bank=6,{-371,-60},{-410,-62},{-446,-60}},
 {hw=9,lv=358,bed=353,bank=4,{-985,-10},{-900,-40},{-830,-28},{-766,-30}},
}
M.lakes={ {x=-625,z=-30,rx=118,rz=92,lv=296,bed=284},{x=-752,z=-30,rx=34,rz=36,lv=296,bed=286},{x=796,z=-176,rx=50,rz=42,lv=294,bed=285} }
M.craters={{520,-650,22,6},{600,-510,15,4},{740,-700,25,7},{690,-520,17,5},{800,-600,20,6},{570,-810,20,6},{700,-820,17,5},{470,-620,12,3.5},{830,-780,18,5},{840,-500,14,4},{640,-760,13,4}}
local function pseg(px,pz,P,loop)
 local bd,by,bt=1e9,0,0
 for i=1,#P-1 do local a,b=P[i],P[i+1] local dx,dz=b[1]-a[1],b[2]-a[2] local t=((px-a[1])*dx+(pz-a[2])*dz)/(dx*dx+dz*dz) if t<0 then t=0 elseif t>1 then t=1 end
  local qx,qz=px-a[1]-dx*t,pz-a[2]-dz*t local d=qx*qx+qz*qz if d<bd then bd=d by=(a[3] or 0)+((b[3] or 0)-(a[3] or 0))*t bt=i+t end end
 return sqrt(bd),by,bt
end
M.pseg=pseg
for _,L in {M.paths,M.floor,M.rivers} do for _,P in L do local x0,x1,z0,z1=1e9,-1e9,1e9,-1e9 for _,p in ipairs(P) do x0=min(x0,p[1]) x1=max(x1,p[1]) z0=min(z0,p[2]) z1=max(z1,p[2]) end P.bb={x0-75,x1+75,z0-75,z1+75} end end
local rp=RaycastParams.new() rp.FilterType=Enum.RaycastFilterType.Include rp.FilterDescendantsInstances={T} rp.IgnoreWater=true
local function old(x,z) local r=workspace:Raycast(Vector3.new(x,620,z+24000),Vector3.new(0,-360,0),rp) if r then return r.Position.Y,r.Material end return nil end
-- distance into the kept land (positive inside)
local function kept(x,z) local a=min(372-abs(x),z+382,385-z) local b=min(372-abs(x),z-380,922-z) return max(a,b) end
M.kept=kept
local function newbase(x,z)
 local wx,wz=x+n2(x,z,70,3)*22,z+n2(x,z,70,9)*22
 local col=wx<-395 and -1 or wx>395 and 1 or 0
 local row=wz<-398 and -1 or wz>428 and 1 or 0
 local b=304+n2(x,z,55,1)*3.2+n2(x,z,16,2)*.7
 local mound=max(0,n2(x,z,95,5)-.08)*26
 if col==1 and row==0 then b+=mound
 elseif col==1 and row==1 then b=331+n2(x,z,60,4)*4+mound*.7
 elseif col==-1 and row==1 then
  b+=mound*.4 local dx,dz=x+655,z-695 local r=sqrt(dx*dx+dz*dz) local an=math.atan2(dz,dx) r+=noise(math.cos(an)*2,math.sin(an)*2,4)*16*ss(60,110,r)
  if r<178 then local t=(r-66)/108 if t<0 then t=0 end t=min(1,t) local q=t*4 local f=floor(q) q=(f+ss(.42,.98,q-f))/4 b=b+(364-b)*(1-(q*.75+t*.25)) end
 elseif col==-1 and row==0 then b+=mound*.5
  local pl=ss(-768,-786,x+n2(x,z,22,6)*7)*ss(-232,-196,z+n2(x,z,40,2)*14)*ss(236,206,z+n2(x,z,40,8)*14) if pl>0 then b=b+(361+n2(x,z,30,3)*2-b)*pl end
 elseif col==-1 and row==-1 then
  b=301.5+n2(x,z,50,1)*2.4+max(0,n2(x,z,80,12)-.15)*14 local p=n2(x,z,62,15) b-=ss(.02,.22,p)*8.5
  local dx,dz=x+660,z+662 local r=sqrt(dx*dx+dz*dz)+n2(x,z,20,7)*9 b=b+(322-b)*ss(66,40,r)
 elseif col==0 and row==-1 then b=306+n2(x,z,60,1)*1.6+mound*.35 local r=sqrt(x*x+(z+760)^2) b=b+(306-b)*ss(118,98,r)
 elseif col==1 and row==-1 then b=303.5+n2(x,z,50,1)*2.2+n2(x,z,14,2)*1.1
  for _,c in M.craters do local dx,dz=x-c[1],z-c[2] local r=sqrt(dx*dx+dz*dz)/c[3] if r<1.5 then b+= r<1 and -c[4]*(1-r*r)+1.6*r*r or 1.6*(1-ss(1,1.5,r)) end end
  local dx,dz=x-655,z+664 b=b+(317-b)*ss(48,20,sqrt(dx*dx+dz*dz)+n2(x,z,14,3)*6)
 end
 -- ridges between the squares
 local function ridge(d,top,w) local q=1-abs(d)/(w*(1+n2(x,z,38,20)*.5)) if q>0 then q=q>.62 and 1 or ss(0,.62,q) local t=top+n2(x,z,44,22)*15+n2(x,z,11,23)*4 if t>b then b=b+(t-b)*q end end end
 if row==0 or abs(wz)<428 then ridge(abs(wx)-398,334,34) end
 if wz>380 then ridge(abs(wx)-396,366,36) elseif wz<-370 then ridge(abs(wx)-396,344,36) end
 if abs(wx)>360 then ridge(wz-426,352,34) ridge(wz+398,343,34) else ridge(wz+400,346,32) end
 -- back of the village mountain
 if col==0 and z<-380 then local m=ss(232,176,abs(x)+n2(x,z,30,9)*20)*ss(-622,-520,z+n2(x,z,26,10)*22)*ss(-396,-446,z) if m>0 then local t=478+n2(x,z,40,4)*24 local v=300+(t-300)*m if v>b then b=v end end end
 -- outer edge
 local ax,az=abs(x),abs(z-0) local e=max(ax,az)+ (min(ax,az)>780 and (min(ax,az)-780)^2/420 or 0) + n2(x,z,85,30)*20+n2(x,z,24,31)*6-3 if x>0 and row==0 then e+=26*ss(48,16,abs(z-100)) end
 if e>922 then local top=404+n2(x,z,75,33)*30+n2(x,z,20,34)*7 local q=ss(922,958,e) b=max(b,b+(top-b)*q) if e>1040 then b=b+(350-b)*ss(1040,1110,e) end end
 return b,col,row,e
end
function M.height(x,z)
 local k=kept(x,z) local h,om,col,row,e local keep=k>0
 if k>-13 then h,om=old(x,z) end
 if k>=0 and h then col,row,e=0,z>385 and 1 or 0,0
  if z>905 then local top=404+n2(x,z,75,33)*30 local q=ss(916,946,z+n2(x,z,40,30)*10) if q>0 then h=h+(max(top,h)-h)*q keep=false end end
 else local b b,col,row,e=newbase(x,z) if h and k>-13 then local q=ss(0,-13,k) h=h+(b-h)*q else h=b end keep=false end
 local mat=nil local pd=1e9
 for _,P in M.paths do local B=P.bb if x>B[1] and x<B[2] and z>B[3] and z<B[4] and (P.old or not (k>0)) then
  if P.n=='e1' and x>890 then continue end local d,y=pseg(x,z,P) local ed=n2(x,z,9,40)*2.2 local w=P.w local bl=16+abs(h-y)*.62
  if d<w+bl then local q=1-ss(w,w+bl,d) if q>.002 then h=h+(y+n2(x,z,13,41)*.35-h)*q keep=false end end
  local dd=d-w-ed if dd<pd then pd=dd end end end
 local wl=nil
 for _,R in M.rivers do local B=R.bb if x>B[1] and x<B[2] and z>B[3] and z<B[4] then
  local d,_,t=pseg(x,z,R) d+=n2(x,z,24,50)*4
  if not keep or k<=0 or (k<4) then
   local hw,bk=R.hw,R.bank
   if R.lv>350 and x>-778 then continue end
   if d<hw then local q=d/hw if h>R.bed-1 then wl=R.lv end h=min(h,R.bed+(R.lv+.6-R.bed)*q^3) keep=false
   elseif d<hw+bk then local v=R.lv+1+2.4*ss(0,bk,d-hw) if R.lv>350 then v=max(v,361) end h= h>v and v or max(h,min(v,h+2)) keep=false if h<R.lv+.5 then wl=R.lv end
   else local s=R.gorge and 15 or 22 local v=R.lv+3.4+(d-hw-bk)/s*38 if h>v then h=v+ (R.gorge and n2(x,z,12,51)*3 or 0) keep=false end end
  end end end
 for _,L in M.lakes do local dx,dz=(x-L.x)/L.rx,(z-L.z)/L.rz local d=sqrt(dx*dx+dz*dz)+n2(x,z,30,60)*.13+n2(x,z,10,61)*.04
  if d<1 then local v=L.bed+(L.lv+.4-L.bed)*d^4 if x<-762 and h>340 then else h=min(h,v) wl=L.lv keep=false end
  elseif d<1.35 and not keep then local v=L.lv+.4+(d-1)*22 if h>v and h<340 then h=v end if h<L.lv+.5 and h>L.bed then h=max(h,L.lv+.6) end end end
 for _,P in M.floor do local B=P.bb if x>B[1] and x<B[2] and z>B[3] and z<B[4] then
  if P.n=="f1" and x<-776 then continue end
  local d,y=pseg(x,z,P) if d<P.w+P.b+(h>y and (h-y)*.35 or 0) then local bl=P.b+(h>y and (h-y)*.35 or 0) local q=1-ss(P.w,P.w+bl,d) h=h+(y-h)*q keep=false if h>=(wl or 0)+.2 then wl=nil end end local dd=d-P.w-n2(x,z,9,40)*2 if dd<pd then pd=dd end end end
 if col==-1 and row==-1 and k<=0 and h<298 then wl=298 end
 return h,wl,pd,col,row,e,keep,om
end
local EM=Enum.Material
function M.run(x0,z0,x1,z1,wait_)
 local C=64 local cols=0
 for cx=x0,x1-1,C*4 do for cz=z0,z1-1,C*4 do
  local nx,nz=min(C,(x1-cx)/4),min(C,(z1-cz)/4) local G={} local any=false local top=0
  for i=0,nx+1 do local row={} G[i]=row for j=0,nz+1 do local x,z=cx+i*4-2,cz+j*4-2 local h,wl,pd,c,r,e,keep,om=M.height(x,z) row[j]={h,wl,pd,c,r,keep,om,e} if not keep then any=true if h>top then top=h end end end end
  if any then
   local y0,y1=264,max(440,math.ceil((top+6)/4)*4) local ny=(y1-y0)/4
   local reg=Region3.new(Vector3.new(cx,y0,cz+24000),Vector3.new(cx+nx*4,y1,cz+nz*4+24000))
   local ch=T:ReadVoxelChannels(reg,4,{"SolidMaterial","SolidOccupancy","LiquidOccupancy"}) local SM,SO,LO=ch.SolidMaterial,ch.SolidOccupancy,ch.LiquidOccupancy
   for i=1,nx do for j=1,nz do local g=G[i][j] if not g[6] then
    local x,z=cx+i*4-2,cz+j*4-2 local h,wl,pd,c,r=g[1],g[2],g[3],g[4],g[5]
    local gx=(G[i+1][j][1]-G[i-1][j][1])/8 local gz=(G[i][j+1][1]-G[i][j-1][1])/8 local sl=sqrt(gx*gx+gz*gz) local v=n2(x,z,26,70)+n2(x,z,8,71)*.5
    local m
    if pd<0 and sl<.9 then m=EM.Sand elseif pd<2.6 and sl<.9 then m=EM.Ground
    elseif sl>1.0+v*.25 then m=EM.Rock elseif sl>.72+v*.2 then m=v>0 and EM.Ground or EM.Rock
    elseif wl and h<wl then m=v>.1 and EM.Mud or EM.Ground
    elseif h<300.4 and (wl or c~=0) and r~=1 and h>290 and v>-.1 and not(c==1 and r==-1) then m=EM.Ground
    elseif c==1 and r==-1 then m=v>.22 and EM.Grass or v>-.05 and EM.Ground or v>-.35 and EM.Mud or EM.LeafyGrass
    elseif c==-1 and r==-1 then m=v>.25 and EM.Mud or v>-.05 and EM.LeafyGrass or v>-.3 and EM.Ground or EM.Grass
    elseif c==1 and r==0 then m=v>.12 and EM.LeafyGrass or v>-.3 and EM.Grass or EM.Ground
    else m=v>.1 and EM.LeafyGrass or v>-.42 and EM.Grass or EM.Ground end
    if h>392 and sl<.8 then m=v>0 and EM.LeafyGrass or EM.Grass end
    local sub=(m==EM.Rock or h>345) and EM.Rock or EM.Ground
    for y=1,ny do local yb=y0+(y-1)*4 local o=(h-yb)/4 if o>1 then o=1 elseif o<0 then o=0 end
     SO[i][y][j]=o SM[i][y][j]= o<=0 and EM.Air or (yb+12>h and m or (yb+28>h and sub or EM.Rock))
     local l=0 if wl then l=(wl-yb)/4 l= l>1 and 1 or l<0 and 0 or l if yb+4<h-10 then l=0 end end LO[i][y][j]=o>=1 and 0 or l end
    cols+=1
   end end end
   T:WriteVoxelChannels(reg,4,{SolidMaterial=SM,SolidOccupancy=SO,LiquidOccupancy=LO})
  end
  task.wait()
 end end
 return cols
end
return M
