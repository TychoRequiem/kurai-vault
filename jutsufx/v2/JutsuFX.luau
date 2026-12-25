-- Kurai JutsuFX v2 2026-12-21
local FX={}
local IMG={
 fire="rbxassetid://90274591299431",
 wind="rbxassetid://127675455953687",
 bolt="rbxassetid://93746346907271",
 smoke="rbxassetid://127970532184515",
 water="rbxassetid://89628884077837",
 blast="rbxassetid://128259036060802",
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
local loaded=false
function FX.play(element,form,phase,data)
 assert(game:GetService("RunService"):IsClient())
 if not loaded then
  loaded=true
  task.spawn(function()
   local list={}
   for _,id in IMG do table.insert(list,id) end
   game:GetService("ContentProvider"):PreloadAsync(list)
  end)
 end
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
  e.Texture=IMG[id] or "rbxasset://textures/particles/sparkles_main.dds"
  if IMG[id] then
   e.FlipbookLayout=Enum.ParticleFlipbookLayout.Grid8x8
   e.FlipbookMode=Enum.ParticleFlipbookMode.OneShot
  end
  e.Size=N({K(0,size*.68),K(.32,size),K(1,size*.94)})
  e.Transparency=N({K(0,.08),K(.63,.08),K(1,1)})
  e.Color=ColorSequence.new(tint)
  e.LightEmission=if id=="smoke" or earth then .04 else .48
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
  e.Size=N(.55,0)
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
  for i=1,7 do
   local a=rock(at,V(.7,.9,.55)*rng:NextNumber(.45,1.3))
   local off=CFrame.Angles(0,i*2.4,0).LookVector*rng:NextNumber(2,6)
   animate(a,.19,{Position=at+off*.65+Y*rng:NextNumber(1,4)})
   later(.19,function() animate(a,.36,{Position=at+off-Y,Size=Vector3.one*.06},Enum.EasingStyle.Linear) end)
   debris:AddItem(a,.56)
  end
 end

 local tint=if fire then white elseif bolt then C(255,215,36) elseif earth then color:Lerp(white,.42) else color:Lerp(white,.53)
 local function glow(a,size,life,rate)
  local e=emit(a,"core",size,life,0,color,0,0)
  e.Texture="rbxasset://textures/particles/smoke_main.dds"
  e.LightEmission=.24
  e.Size=N(size,size*.8)
  e:Emit(2)
  if rate>0 then
   e.Rate=rate
   e.Enabled=true
   later(t,function() e.Enabled=false end)
  end
 end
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
  emit(a,key,7,.2,0,tint,0,1,wind and 420 or 0)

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
  emit(a,key,10,.34,0,tint,8,1,wind and 520 or 0)
  glow(a,4.6,.26,13)
  if earth then cluster(p,q,1.2) end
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
  ring(anchor(data.ground or pos),8,.48,.42)
  local flash=beam(attach(a,-Y*1.6),attach(a,Y*1.6),4,white,.05)
  animate(flash,.09,{Width0=0,Width1=0})
  if form=="Wall" or form==5 or form=="Stream" or form==2 then return f end
  flecks(a,0,21)
  later(.035,function()
   emit(a,fire and "blast" or key,earth and 19 or 23,.72,0,tint,0,1,wind and 440 or 0)
   if earth then chips(pos) end
   if fire or wind or earth then emit(a,"smoke",11,.93,4,earth and tint or C(155,151,145),0,2) end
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
  local flow=emit(start,key,8,travel,(q-p).Magnitude/travel,tint,0,0,wind and 470 or 0)
  flow.EmissionDirection=Enum.NormalId.Front
  flow.SpreadAngle=Vector2.zero
  flow.Rate=26
  flow.Enabled=true
  flow:Emit(1)
  emit(b,key,14,.48,0,tint,7,1,wind and 360 or 0)
  flecks(b,29,6)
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
   emit(a,key,13,.42,0,C(255,151,8),5,1,32)
   emit(a,key,11,.42,0,color,5,1,32)
   emit(a,key,8.6,.42,0,white,5,1,32)
   flecks(a,32,14)
   local burst=emit(a,key,19,.32,0,tint,0,1,160)
   ring(a,6,.35,.27)
   later(t,function()
    burst:Emit(1)
    ring(a,7,.36,.32)
   end)
  elseif wind then
   local a=anchor(p)
   local radius=w*.48
   emit(a,key,w*1.7,.72,0,tint,4,1,320)
   emit(a,key,w*1.56,.64,0,white,3,1,-390)
   local floor=anchor(data.ground or p-Y*3)
   emit(floor,"smoke",w,.7,1,C(203,189,159),4,1,90)
   for i=-1,1 do
    local pivot=anchor(p)
    local l=attach(pivot,-Vector3.xAxis*radius)
    local r=attach(pivot,Vector3.xAxis*radius)
    l.Orientation=V(0,90,0)
    r.Orientation=V(0,-90,0)
    for _,sign in {-1,1} do
     local arc=beam(l,r,.24,tint,.35)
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
    emit(a,key,w*2,.36,0,white,0,1,550)
   end)
  elseif earth then
   local a=anchor(base)
   ring(a,w*.65,.6,.48)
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
   for i=-2,2 do
    local pos=base+side*(i*w*.2)
    local a=anchor(pos)
    local top=pos+Y*h*(fire and .43 or .64)
    animate(a,rise,{Position=top})
    local e=emit(a,key,h*(fire and 1.94 or 2.45),fire and .72 or .55,0,tint,fire and 3 or 6,1)
    stations[i]={a,e,pos}
    if not fire then
     local foot=attach(anchor(pos))
     local lip=attach(a,Y*h*.36)
     local sheet=beam(foot,lip,w*.23,color,.4)
     sheet.Color=ColorSequence.new(C(16,87,172),C(132,232,255))
     sheet.LightEmission=.15
     sheet.Width1=w*.26
     if i>-2 then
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
      e.Texture=IMG.smoke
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

