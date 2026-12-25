-- Kurai JutsuFX v3 2026-12-21
local FX={}
local IMG={
 fire="rbxassetid://85694879039927",
 bolt="rbxassetid://124585657502296",
 water="rbxassetid://97385612876957",
 blast="rbxassetid://79419301578208",
 fork="rbxassetid://98338719545498",
 gust="rbxassetid://137151554592807",
 splash="rbxassetid://127056762872987",
 rock="rbxassetid://92977677076170",
 wind="rbxassetid://127675455953687",
 smoke="rbxassetid://127970532184515",
}
local debris=game:GetService("Debris")
local tween=game:GetService("TweenService")
local Y=Vector3.yAxis
local V=Vector3.new
local C=Color3.fromRGB
local white=C(255,255,255)
local N=NumberSequence.new
local K=NumberSequenceKeypoint.new
local R=NumberRange.new
local rng=Random.new()
local function animate(obj,t,props,style)
 tween:Create(obj,TweenInfo.new(t,style or Enum.EasingStyle.Quad),props):Play()
end
local function sample(p)
 local params=RaycastParams.new()
 local skip={}
 for _,player in game.Players:GetPlayers() do
  if player.Character then table.insert(skip,player.Character) end
 end
 params.FilterDescendantsInstances=skip
 params.IgnoreWater=true
 local hit=workspace:Raycast(p+Y*2,-Y*96,params)
 local soil=C(132,86,54)
 if not hit then return soil,Enum.Material.Ground end
 local m=hit.Material
 local c=if hit.Instance==workspace.Terrain then workspace.Terrain:GetMaterialColor(m) else hit.Instance.Color
 if m==Enum.Material.Grass or m==Enum.Material.LeafyGrass then return c:Lerp(soil,.78),Enum.Material.Ground end
 return c,m
end
local keys={Fire="fire",Wind="wind",Lightning="bolt",Earth="smoke",Water="water"}
local hues={fire=C(255,103,23),wind=C(175,248,241),bolt=C(255,214,21),water=C(50,179,255)}
local ready={}
if game:GetService("RunService"):IsClient() then
 task.spawn(function()
  local list={}
  for _,id in IMG do
   local x=Instance.new("ParticleEmitter")
   x.Texture=id
   table.insert(list,x)
  end
  game:GetService("ContentProvider"):PreloadAsync(list,function(id,status)
   ready[id]=status==Enum.AssetFetchStatus.Success
  end)
  for _,x in list do x:Destroy() end
 end)
end
function FX.play(element,form,phase,data)
 assert(game:GetService("RunService"):IsClient())
 local key=assert(keys[element] or ({"fire","wind","bolt","smoke","water"})[element])
 local earth=key=="smoke"
 local fire=key=="fire"
 local bolt=key=="bolt"
 local wind=key=="wind"
 local p=data.origin or data.position
 local q=data.target or p+(data.direction or Vector3.zAxis)*20
 local dir=if (q-p).Magnitude>.01 then (q-p).Unit else Vector3.zAxis
 local forward=data.direction or dir
 local side=forward:Cross(Y)
 side=if side.Magnitude>.01 then side.Unit else Vector3.xAxis
 local t=math.max(.04,data.duration or (phase=="wall" and 3 or phase=="stream" and 1 or (q-p).Magnitude/80))
 local color,mat=hues[key],nil
 if earth then color,mat=sample(p) end
 local f=Instance.new("Folder")
 f.Name="Kurai_"..key.."_"..phase
 f.Parent=workspace
 debris:AddItem(f,(phase=="charge" and .2 or phase=="impact" and .1 or t)+1.4)
 local function later(delayTime,fn)
  task.delay(delayTime,function() if f.Parent then fn() end end)
 end
 local function anchor(at)
  local a=Instance.new("Part")
  a.Size=V(.05,.05,.05)
  a.Transparency=1
  a.Anchored=true
  a.CanCollide=false
  a.CanTouch=false
  a.CanQuery=false
  a.CastShadow=false
  a.Position=at
  a.Parent=f
  return a
 end
 local function attach(a,offset)
  local b=Instance.new("Attachment")
  b.Position=offset or Vector3.zero
  b.Parent=a
  return b
 end
 local function emit(a,id,size,life,speed,tint,rate,count,spin)
  local e=Instance.new("ParticleEmitter")
  e.Enabled=false
  e.Texture=ready[IMG[id]] and IMG[id] or IMG[id] and "rbxasset://textures/particles/smoke_main.dds" or "rbxasset://textures/particles/sparkles_main.dds"
  if ready[IMG[id]] then
   e.FlipbookLayout=if id=="wind" or id=="smoke" then Enum.ParticleFlipbookLayout.Grid8x8 else Enum.ParticleFlipbookLayout.Grid4x4
   e.FlipbookMode=Enum.ParticleFlipbookMode.OneShot
  end
  e.Size=N({K(0,size*.48),K(.17,size*.94),K(1,size*1.12)})
  e.Transparency=N({K(0,.08),K(.63,.08),K(1,1)})
  e.Color=ColorSequence.new(tint)
  e.LightEmission=if id=="smoke" or id=="rock" then .03 else .62
  e.LightInfluence=0
  e.Lifetime=R(life)
  e.Speed=R(speed)
  e.SpreadAngle=Vector2.new(25,25)
  e.RotSpeed=R(spin or 0)
  e.LockedToPart=speed==0
  e.Rate=rate
  e.Parent=a
  if count>0 then e:Emit(count) end
  if rate>0 then
   e.Enabled=true
   later(t,function() e.Enabled=false end)
  end
  return e
 end
 local function flecks(a,rate,count)
  local e=emit(a,"spark",.58,.49,13,color,0,0)
  e.SpreadAngle=Vector2.new(90,90)
  e.Speed=R(5,19)
  e.Acceleration=Y*(fire and 6 or -32)
  e.Size=N(.85,0)
  e.Rate=rate
  e:Emit(count)
  if rate>0 then
   e.Enabled=true
   later(t,function() e.Enabled=false end)
  end
  return e
 end
 local function beam(a,b,w,c,alpha)
  local l=Instance.new("Beam")
  l.Attachment0=a
  l.Attachment1=b
  l.FaceCamera=true
  l.Width0=w
  l.Width1=w
  l.Color=ColorSequence.new(c)
  l.LightEmission=earth and 0 or .68
  l.Transparency=N(alpha)
  l.Segments=14
  l.Parent=f
  return l
 end
 local function ring(a,r,h,d,angle)
  local cf=CFrame.Angles(angle or 0,0,0)
  local left=attach(a)
  local right=attach(a)
  left.CFrame=cf*CFrame.Angles(0,math.pi/2,0)
  right.CFrame=cf*CFrame.Angles(0,-math.pi/2,0)
  animate(left,d,{Position=V(-r,0,0)})
  animate(right,d,{Position=V(r,0,0)})
  for _,sign in {-1,1} do
   local l=beam(left,right,h,color,.23)
   animate(l,d,{CurveSize0=sign*r*1.333,CurveSize1=sign*r*1.333,Width0=0,Width1=0})
  end
 end
 local function rock(at,size)
  local a=Instance.new(rng:NextInteger(1,3)==1 and "CornerWedgePart" or "WedgePart")
  a.Size=size
  a.Color=color:Lerp(C(60,33,19),rng:NextNumber(0,.26))
  a.Material=mat
  a.Anchored=true
  a.CanCollide=false
  a.CanTouch=false
  a.CanQuery=false
  a.CFrame=CFrame.lookAt(at,at+side:Cross(Y))*CFrame.Angles(rng:NextNumber(-.4,.4),rng:NextNumber(-.6,.6)+rng:NextInteger(0,1)*math.pi,rng:NextNumber(-.36,.36))
  a.Parent=f
  return a
 end
 local function chips(at)
  for i=1,10 do
   local a=rock(at,V(.7,.9,.55)*rng:NextNumber(.45,1.3))
   local off=CFrame.Angles(0,i*2.4,0).LookVector*rng:NextNumber(4,10)
   animate(a,.19,{Position=at+off*.65+Y*rng:NextNumber(2,7)})
   later(.19,function() animate(a,.36,{Position=at+off-Y,Size=Vector3.one*.06},Enum.EasingStyle.Linear) end)
   debris:AddItem(a,.56)
  end
 end

 local tint=if fire then white elseif bolt then C(255,215,36) elseif earth then color:Lerp(white,.42) else color:Lerp(white,.53)
 local function cluster(at,dest,scale)
  for i=1,5 do
   local delta=V(rng:NextNumber(-.6,.6),rng:NextNumber(-.5,.5),rng:NextNumber(-.6,.6))*scale
   local a=rock(at+delta,V(2,2.4,1.9)*scale)
   animate(a,t,{Position=dest+delta},Enum.EasingStyle.Linear)
   debris:AddItem(a,t)
  end
 end
 if phase=="charge" then
  local a=anchor(p)
  local pull=emit(a,key,12,.2,0,tint,0,0,wind and 660 or 160)
  pull.Size=N({K(0,14),K(.8,4),K(1,7)})
  pull:Emit(2)
  for i=1,6 do
   local tip=attach(a,CFrame.Angles(0,i*1.047,0).LookVector*5+Y*(i%3-1)*2)
   local ray=beam(tip,attach(a),.13,color,.18)
   ray.Width0=0
   ray.CurveSize0=2
   animate(tip,.19,{Position=Vector3.zero})
   animate(ray,.19,{CurveSize0=0,Width1=0})
  end

  if earth then
   for i=1,4 do
    local b=rock(p+CFrame.Angles(0,i*1.57,0).LookVector*1.7,V(.6,.9,.7))
    animate(b,.2,{Position=p})
    debris:AddItem(b,.2)
   end
  end
  debris:AddItem(a,.2)
 elseif phase=="projectile" then
  local a=anchor(p)
  local trail=Instance.new("Trail")
  trail.Attachment0=attach(a,Y*1.4)
  trail.Attachment1=attach(a,-Y*1.4)
  trail.FaceCamera=true
  trail.Color=ColorSequence.new(tint,color)
  trail.Transparency=N(.23,1)
  trail.WidthScale=N(1,0)
  trail.Lifetime=.17
  trail.Parent=a
  emit(a,key,earth and 11 or 16,.35,0,tint,11,2,wind and 660 or 0)
  emit(a,bolt and "fork" or wind and "gust" or earth and "rock" or key,10,.24,2,bolt and white or tint,14,1,-320)
  ring(a,4,.34,.19,1.1)
  if earth then cluster(p,q,1.65) end
  animate(a,t,{Position=q},Enum.EasingStyle.Linear)
  later(t,function()
   trail.Enabled=false
   for _,e in a:GetChildren() do
    if e:IsA("ParticleEmitter") then e:Clear() end
   end
  end)
 elseif phase=="impact" then
  local pos=data.position or q
  local a=anchor(pos)
  local floor=anchor((data.ground or pos)+Y*.14)
  ring(floor,15,.72,.48)
  later(.062,function() ring(floor,10,.3,.43) end)
  local function burst(id,size,life,c,n,v,spin,light)
   local e=emit(a,id,size,life,0,c,0,0,spin)
   e.LockedToPart=false
   e.Speed=R(v*.5,v)
   e.SpreadAngle=Vector2.new(104,104)
   e.Drag=3
   e.LightEmission=light
   e.Rotation=n>1 and R(-45,45) or R(0)
   e:Emit(n)
  end
  local gold=C(255,169,46)
  local accent=bolt and C(255,154,0) or earth and gold or color
  if form~=5 and form~="Wall" then burst("wind",18,.038,white,2,0,480,1) end
  for i=1,9 do
   local v=CFrame.Angles(0,i*2.4,0).LookVector+Y*rng:NextNumber(-.24,.92)
   local tip=attach(a,v*2)
   local ray=beam(attach(a),tip,.65,white,.03)
   ray.Color=ColorSequence.new(white,accent)
   ray.Width1=0
   ray.CurveSize1=wind and 6 or 0
   animate(tip,.16,{Position=v*rng:NextNumber(7,15)})
   animate(ray,.16,{Width0=0})
   debris:AddItem(ray,.17)
  end

  burst(earth and "rock" or fire and "blast" or key,earth and 39 or 35,.61,tint,1,0,wind and 510 or 0,.46)
  burst(bolt and "fork" or wind and "gust" or earth and "smoke" or fire and "fire" or "splash",27,.52,bolt and white or tint,3,17,wind and -460 or 44,.68)
  later(.035,function()
   burst("smoke",19,1.12,earth and color or C(84,78,87),4,22,32,.02)
   burst(wind and "gust" or bolt and "bolt" or earth and "smoke" or key,14,.48,accent,5,32,260,.92)
   if earth then chips(pos) end
  end)

 elseif phase=="stream" then
  local a,b=anchor(p),anchor(q)
  local start,finish=attach(a),attach(b)
  local outer=beam(start,finish,bolt and .74 or 2,color,.38)
  local inner=beam(start,finish,bolt and .19 or .84,earth and tint or white,.18)
  outer.Width1*=1.45
  inner.Width1*=1.35
  local travel=math.clamp((q-p).Magnitude/76,.12,.55)
  start.CFrame=CFrame.lookAt(Vector3.zero,dir,math.abs(dir.Y)>.99 and Vector3.xAxis or Y)
  local flow=emit(start,key,13,travel,(q-p).Magnitude/travel,tint,0,0,wind and 470 or 0)
  flow.EmissionDirection=Enum.NormalId.Front
  flow.SpreadAngle=Vector2.zero
  flow.Rate=26
  flow.Enabled=true
  flow:Emit(1)
  emit(b,key,22,.48,0,tint,7,1,wind and 360 or 0)
  flecks(b,46,9)
  if bolt then
   outer.Color=ColorSequence.new(C(255,143,4),color)
   local prev=start
   for i=1,8 do
    local mid=i==8 and finish or attach(a,(q-p)*(i/8)+side*(i%2==0 and 1 or -1)*rng:NextNumber(.6,2))
    beam(prev,mid,.39,color,.13)
    beam(prev,mid,.13,white,0)
    if i%2==1 then
     local tip=attach(a,mid.Position+side*4+dir*3+Y*2)
     local branch=beam(mid,tip,.22,color,.04)
     branch.Width1=0
     branch.CurveSize0=2
     animate(tip,t,{Position=tip.Position-side*9+dir*4})
    end
    prev=mid
   end
   later(t,function()
    for _,obj in f:GetChildren() do if obj:IsA("Beam") then obj:Destroy() end end
   end)
  elseif wind then
   for i=1,3 do
    local pivot=anchor(p)
    pivot.CFrame=CFrame.lookAt(p,q,math.abs(dir.Y)>.99 and Vector3.xAxis or Y)*CFrame.Angles(0,0,i*2.094)
    local ribbon=beam(attach(pivot,V(2,0,0)),attach(pivot,V(-4,0,-(q-p).Magnitude)),.42,tint,.16)
    ribbon.CurveSize0=7
    ribbon.CurveSize1=9
    ribbon.Width1=.04
    local cycle=TweenInfo.new(.21,Enum.EasingStyle.Sine,Enum.EasingDirection.InOut,-1,true)
    tween:Create(pivot,cycle,{CFrame=pivot.CFrame*CFrame.Angles(0,0,2.6)}):Play()
    debris:AddItem(pivot,t)
    debris:AddItem(ribbon,t)
   end
  end
  if earth then
   for i=0,math.min(120,math.floor(t*8)) do
    later(i/8,function()
     local x=rock(p,V(1.3,1.6,1.1))
     animate(x,travel,{Position=q},Enum.EasingStyle.Linear)
     debris:AddItem(x,travel)
    end)
   end
  end
  later(t,function()
   flow.Enabled=false
   flow:Clear()
   outer.Enabled=false
   inner.Enabled=false
  end)
 elseif phase=="wall" then
  local w,h=data.width or 16,data.height or 9
  local base=data.ground or p
  if bolt then
   local a=anchor(p)
   emit(a,key,16,.42,0,C(255,151,8),5,1,32)
   emit(a,key,14,.42,0,color,5,1,32)
   emit(a,key,11,.42,0,white,5,1,32)
   flecks(a,32,14)
   local burst=a:FindFirstChildOfClass("ParticleEmitter")
   for i=1,3 do
    local pivot=anchor(p)
    pivot.Orientation=V(0,i*120,0)
    local low=attach(pivot,V(1,-2.8,0))
    local joint=attach(pivot,V(2.6,.35,.7))
    local high=attach(pivot,V(.8,2.7,-.6))
    for _,pair in {{low,joint},{joint,high}} do
     for _,w0 in {.24,.075} do
      local arc=beam(pair[1],pair[2],w0,w0>.1 and color or white,.05)
      arc.Width1=w0*.4
      debris:AddItem(arc,t)
     end
    end
    animate(pivot,t,{Orientation=V(0,i*120+440*t,0)},Enum.EasingStyle.Linear)
    debris:AddItem(pivot,t)
   end
   ring(a,6,.35,.27)
   later(t,function()
    burst:Emit(1)
    ring(a,7,.36,.32)
   end)
  elseif wind then
   local a=anchor(p)
   local radius=w*.55
   emit(a,key,w*1.7,.72,0,tint,4,1,320)
   emit(a,key,w*1.56,.64,0,white,3,1,-390)
   local floor=anchor(data.ground or p-Y*3)
   local spiral=emit(floor,"gust",w*1.4,.72,13,white,6,2,490)
   spiral.SpreadAngle=Vector2.new(8,8)
   emit(floor,"smoke",w,.7,1,C(203,189,159),4,1,90)
   for i=-1,1 do
    local pivot=anchor(p)
    local l=attach(pivot,-Vector3.xAxis*radius)
    local r=attach(pivot,Vector3.xAxis*radius)
    l.Orientation=V(0,90,0)
    r.Orientation=V(0,-90,0)
    for _,sign in {-1,1} do
     local arc=beam(l,r,.58,tint,.35)
     arc.Width1=.01
     arc.CurveSize0=sign*radius*1.333
     arc.CurveSize1=arc.CurveSize0
    end
    pivot.Orientation=V(0,i*60,0)
    animate(pivot,t,{Orientation=V(0,i*60+210*t,0)},Enum.EasingStyle.Linear)
    l.CFrame=CFrame.Angles(i*1.12,0,0)*l.CFrame
    r.CFrame=CFrame.Angles(i*1.12,0,0)*r.CFrame
    debris:AddItem(pivot,t)
   end
   later(t,function()
    ring(a,radius*1.35,.6,.34)
    a:FindFirstChildOfClass("ParticleEmitter"):Emit(2)
   end)
  elseif earth then
   local a=anchor(base)
   ring(a,w*.65,.6,.48)
   flecks(a,0,32).Color=ColorSequence.new(C(255,176,57))
   local dust=emit(a,key,w*1.35,.86,3,tint,0,3)
   chips(base)
   local rise=math.min(t*.5,.24)
   for i=0,7 do
    for j=-1,1 do
     local height=h*rng:NextNumber(.85,1.22)
     local pos=base+side*((i-3.5)*w/8)+side:Cross(Y)*j*.83
     local x=rock(pos-Y*height,V(w*.23,height,3.8)*rng:NextNumber(.92,1.14))
     animate(x,rise,{Position=pos+Y*height*.39})
     later(t,function()
      animate(x,rng:NextNumber(.28,.54),{Position=pos-Y*height,Orientation=x.Orientation+V(25,12,16)},Enum.EasingStyle.Quad)
      debris:AddItem(x,.56)
     end)
    end
   end
   later(t,function() dust:Emit(4) chips(base) end)
  else
   local rise=math.min(.24,t*.5)
   local center=anchor(base)
   local stations={}
   for i=-1,1 do
    local pos=base+side*(i*w*.32)
    local a=anchor(pos)
    local top=pos+Y*h*(fire and .43 or .64)
    animate(a,rise,{Position=top})
    local e=emit(a,key,math.max(w*1.25,h*(fire and 2.55 or 3.15)),fire and .72 or .55,0,tint,fire and 6 or 8,1)
    stations[i]={a,e,pos}
    if not fire then
     local foot=attach(anchor(pos))
     local lip=attach(a,Y*h*.36)
     local sheet=beam(foot,lip,w*.35,color,.4)
     sheet.Color=ColorSequence.new(C(16,87,172),C(132,232,255))
     sheet.LightEmission=.15
     sheet.Width1=w*.36
     if i>-1 then
      local foam=beam(attach(stations[i-1][1],Y*h*.36),lip,.54,white,.21)
      foam.CurveSize0=.8
      foam.CurveSize1=-.8
      debris:AddItem(foam,t+.19)
     end
     debris:AddItem(sheet,t+.19)
    end
   end
   local bits=flecks(center,30,12)
   bits.SpreadAngle=Vector2.new(58,58)
   bits.Speed=R(12,26)
   later(t,function()
    for _,station in stations do
     local a,e,pos=table.unpack(station)
     animate(a,.19,{Position=fire and pos or pos-Y*h*.36})
     if fire then
      e:Clear()
      if ready[IMG.smoke] then
       e.Texture=IMG.smoke
       e.FlipbookLayout=Enum.ParticleFlipbookLayout.Grid8x8
      end
      e.Color=ColorSequence.new(C(136,129,121))
      e.LightEmission=.03
      e.LockedToPart=false
      e.Speed=R(4)
     end
     e:Emit(2)
    end
    bits:Emit(14)
   end)
  end
 else
  f:Destroy()
  error("Unknown JutsuFX phase")
 end
 return f
end
return FX

