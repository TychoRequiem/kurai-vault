-- KuraiJutsuFX 2026-12-21
local JutsuFX = {}
local IMG = {
 flame='rbxassetid://121790304013388',
 blast='rbxassetid://130820497648267',
 smoke='rbxassetid://81061447493808',
 gust='rbxassetid://124067292400686',
 fork='rbxassetid://96093158755894',
 rock='rbxassetid://81007002575913',
 splash='rbxassetid://124476219639599',
}
local debris=game:GetService("Debris")
local ts=game:GetService("TweenService")
local V,C,R=Vector3.new,CFrame.new,CFrame.Angles
local Y,Z=Vector3.yAxis,Vector3.zero
local rgb=Color3.fromRGB
local white=rgb(255,255,255)
local names={"Fire","Wind","Lightning","Earth","Water"}
local colors={rgb(255,81,8),rgb(195,245,243),rgb(255,218,10),rgb(119,87,68),rgb(16,161,255)}
local hot={rgb(255,242,135),white,white,rgb(218,175,120),rgb(182,251,255)}
local sheets={"flame","gust","fork","rock","splash"}
local rng=Random.new()
local function rand(a) return rng:NextNumber(-a,a) end
local function tween(o,t,props,linear)
 ts:Create(o,TweenInfo.new(t,linear and Enum.EasingStyle.Linear or Enum.EasingStyle.Quad),props):Play()
end
local function part(parent,cf,size,color,alpha,life,stone)
 local p=Instance.new("Part")
 p.Anchored=true
 p.CanTouch=false
 p.CanQuery=false
 p.CanCollide=false
 p.CastShadow=false
 p.Material=(typeof(stone)=="EnumItem" and stone) or (stone and Enum.Material.Slate) or Enum.Material.Neon
 p.Color=color
 p.Size=size
 p.CFrame=cf
 p.Transparency=alpha
 p.Parent=parent
 debris:AddItem(p,life)
 return p
end
-- Earth takes its colour and material from the ground under the caster
local rocky={Enum.PartType.Wedge,Enum.PartType.CornerWedge}
local function chunk(p)
 p.Shape=rocky[rng:NextInteger(1,2)]
 return p
end
local groundMats={[Enum.Material.Grass]=Enum.Material.Ground,[Enum.Material.LeafyGrass]=Enum.Material.Ground,[Enum.Material.Water]=Enum.Material.Mud,[Enum.Material.Air]=Enum.Material.Rock}
local function ground(at)
 local ignore={}
 for _,pl in ipairs(game:GetService("Players"):GetPlayers()) do
  if pl.Character then table.insert(ignore,pl.Character) end
 end
 local params=RaycastParams.new()
 params.FilterType=Enum.RaycastFilterType.Exclude
 params.FilterDescendantsInstances=ignore
 params.IgnoreWater=true
 local hit=workspace:Raycast(at+Y*2,-Y*60,params)
 if not hit then return Enum.Material.Rock,rgb(105,92,80) end
 local m=hit.Material
 local col
 if hit.Instance:IsA("Terrain") then
  col=workspace.Terrain:GetMaterialColor(m)
 else
  col=hit.Instance.Color
 end
 -- grass/leaves become the soil under them; keep rock tones earthy, never neon
 if m==Enum.Material.Grass or m==Enum.Material.LeafyGrass then col=col:Lerp(rgb(98,76,52),.7) end
 return groundMats[m] or (m==Enum.Material.Neon and Enum.Material.Rock) or m,col
end
local function orb(root,cf,d,c,a,t)
 local p=part(root,cf,Vector3.one*d,c,a,t)
 p.Shape=Enum.PartType.Ball
 return p
end
local function link(p,q,c,w,endWidth,alpha)
 local b=Instance.new("Beam")
 b.Attachment0=p
 b.Attachment1=q
 b.Width0=w
 b.Width1=endWidth
 b.FaceCamera=true
 b.Color=ColorSequence.new(c)
 b.Transparency=NumberSequence.new(alpha or 0)
 b.LightEmission=.45
 b.Segments=10
 b.Parent=p
 return b
end
local function pin(p,v)
 local a=Instance.new("Attachment")
 a.Position=v
 a.Parent=p
 return a
end
-- Two cubic semicircles. Local X is tangent at both ends.
local function ring(p,cf,r,c,w,t,expand)
 local a=pin(p,Z)
 local b=pin(p,Z)
 local start=expand and r*.18 or r
 a.CFrame=cf*C(0,0,start)
 b.CFrame=cf*C(0,0,-start)*R(0,math.pi,0)
 for _,pair in ipairs({{a,b},{b,a}}) do
  local beam=link(pair[1],pair[2],c,w,.012,.16)
  beam.CurveSize0=start*1.333
  beam.CurveSize1=start*1.333
  if expand then
   tween(beam,t,{CurveSize0=r*1.333,CurveSize1=r*1.333,Width0=0,Width1=0})
  end
 end
 if expand then
  tween(a,t,{Position=cf:PointToWorldSpace(V(0,0,r))})
  tween(b,t,{Position=cf:PointToWorldSpace(V(0,0,-r))})
  debris:AddItem(a,t)
  debris:AddItem(b,t)
 end
end
local function spray(p,key,c,size,speed,life,count,rate,duration,cone,gravity)
 local e=Instance.new("ParticleEmitter")
 e.Enabled=false
 e.Rate=rate
 e.Lifetime=NumberRange.new(life)
 e.Speed=NumberRange.new(speed*.7,speed)
 e.SpreadAngle=Vector2.new(cone,cone)
 e.EmissionDirection=Enum.NormalId.Front
 e.Acceleration=Y*gravity
 e.Color=ColorSequence.new(c)
 e.LightEmission=(key=="smoke" or key=="rock") and 0 or .38
 e.LightInfluence=0
 e.Size=NumberSequence.new(size,size*(key and 1.35 or .1))
 e.Transparency=NumberSequence.new({NumberSequenceKeypoint.new(0,0),NumberSequenceKeypoint.new(.72,.1),NumberSequenceKeypoint.new(1,1)})
 if key then
  e.Texture=IMG[key]
  e.FlipbookLayout=Enum.ParticleFlipbookLayout.Grid8x8
  e.FlipbookMode=key=="flame" and Enum.ParticleFlipbookMode.Loop or Enum.ParticleFlipbookMode.OneShot
  e.FlipbookFramerate=NumberRange.new(32)
  e.FlipbookStartRandom=key=="flame"
  e.RotSpeed=NumberRange.new(-35,35)
 else
  e.Orientation=Enum.ParticleOrientation.VelocityParallel
  e.Squash=NumberSequence.new(-1.6)
 end
 e.Parent=p
 e:Emit(count)
 if rate>0 then
  e.Enabled=true
  task.delay(duration,function() if e.Parent then e.Enabled=false end end)
 end
 debris:AddItem(e,duration+life+.05)
end
local loaded=false
local function preload()
 if loaded then return end
 loaded=true
 local ids={}
 for _,id in pairs(IMG) do
  if not id:find("PENDING") then table.insert(ids,id) end
 end
 task.spawn(function() game:GetService("ContentProvider"):PreloadAsync(ids) end)
end
JutsuFX.preload=preload
preload()

local function face(x,v)
 return CFrame.lookAt(x,x+v,math.abs(v.Unit.Y)>.99 and Vector3.zAxis or Y)
end
local function bolt(p,x,y,width,n,t)
 local points={}
 for i=0,n do
  local v=x:Lerp(y,i/n)
  local a=pin(p,v)
  points[i]=a
  debris:AddItem(a,t)
  if i>0 then
   link(points[i-1],a,colors[3],width,width,.12)
   link(points[i-1],a,white,width*.42,width*.38)
  end
  if i>0 and i<n then
   if i%3==1 then
    local branch=pin(p,v+V(rand(2),rand(2),rand(2)))
    link(a,branch,colors[3],width*.45,0)
    debris:AddItem(branch,t)
   end
   local function jitter()
    if a.Parent then a.Position=v+V(rand(.75),rand(.65),rand(.75)) end
   end
   jitter()
   local goal=v*2-a.Position
   ts:Create(a,TweenInfo.new(.06,Enum.EasingStyle.Linear,Enum.EasingDirection.Out,-1,true),{Position=goal}):Play()
  end
 end
end
local function fragments(root,x,k,n,col,mat)
 for i=1,n do
  local angle=i*6.28/n
  local rock=k==4
  local s=rock and .65+rand(.35) or .18
  local p=part(root,C(x)*R(rand(3),angle,0),V(s,s*.7,s*1.6),rock and (col or colors[k]):Lerp(white,math.abs(rand(.12))) or rgb(126,154,84),0,.68,rock and (mat or true) or true)
  if rock then chunk(p) end
  local v=V(math.cos(angle),0,math.sin(angle))*(3+rand(1))
  tween(p,.22,{CFrame=C(x+v+Y*(3+rand(2)))*R(angle,1,2)})
  task.delay(.22,function()
   if p.Parent then tween(p,.42,{CFrame=C(x+v*2-Y)*R(3,angle,4),Size=Vector3.one*.05},true) end
  end)
 end
end
function JutsuFX.play(element,form,phase,data)
 if not game:GetService("RunService"):IsClient() then return end
 local k=type(element)=="number" and element or table.find(names,element)
 local c,h=colors[k],hot[k]
 if not c then return end
 local fire,wind,zap,earth,water=k==1,k==2,k==3,k==4,k==5
 local gm=true
 if earth then
  gm,c=ground(data.origin or data.position or data.pos or Z)
  h=c:Lerp(white,.3)
 end
 local x=data.origin or data.position or data.pos
 local y=data.target or data.aimPos or x+(data.direction or Vector3.zAxis)*(data.range or 20)
 local delta=y-x
 local len=delta.Magnitude
 local dir=len>.001 and delta.Unit or Vector3.zAxis
 local forward=face(x,dir)

 local root=Instance.new("Folder")
 root.Name="JutsuFX_"..names[k]
 root.Parent=workspace
 local t=math.max(.04,data.duration or (phase=="wall" and 3 or phase=="stream" and 1 or len/80))
 debris:AddItem(root,((phase=="impact" or phase=="charge") and .2 or t)+1.6)
 local function anchor(cf,life)
  return part(root,cf,V(.05,.05,.05),white,1,life)
 end
 local function flash(at,d)
  local p=orb(root,C(at),d,white,.04,.055)
  tween(p,.05,{Size=Vector3.one*d*1.6,Transparency=1})
 end
 local function dust(p,size,n,rate)
  spray(p,"smoke",fire and rgb(78,70,72) or earth and c:Lerp(white,.35) or rgb(235,204,168),size,4,.86,n,rate,rate>0 and t or 0,48,4)
 end
 if phase=="charge" then
  local p=orb(root,forward,.1,h,.05,.2)
  tween(p,.2,{Size=Vector3.one*1.25,CFrame=forward*R(0,0,3)})
  ring(p,R(.7,0,0),.85,c,.14,.2,false)
  spray(p,sheets[k],earth and c or zap and colors[3] or white,1.8,1,.19,2,0,0,180,0)
 elseif phase=="projectile" then
  local p=anchor(face(x,-dir),t+.95)
  local function fly(o,offset)
   tween(o,t,{CFrame=face(y,dir)*offset},true)
  end
  tween(p,t,{CFrame=face(y,-dir)},true)
  if earth then
   for i=1,4 do
    local offset=R(i*.67,i,0)
    local stone=chunk(part(root,forward*offset,V(2.2+rand(.5),2.4+rand(.5),2.1+rand(.5)),c:Lerp(h,i*.065),0,t,gm))
    fly(stone,offset*R(1,2,0))
   end
   dust(p,3,2,12)
   for i=1,4 do
    local offset=C(rand(1),rand(1),1.5+i*.62)*R(i,1,2)
    local pebble=chunk(part(root,forward*offset,Vector3.one*(.15+i*.06),c,0,t,gm))
    fly(pebble,offset*R(2,1,0))
   end
  else
   for i=1,2 do
    local o=orb(root,forward,i==1 and 2 or 3,i==1 and h or c,wind and .82 or i==1 and .02 or .52,t)
    fly(o,C())
   end
   if wind or water then
    for i=1,3 do ring(p,R(i,0,i),1.75,c,.25,t,false) end
    for _,a in ipairs(p:GetChildren()) do
     local goal=R(0,0,2.6)*a.CFrame
     ts:Create(a,TweenInfo.new(.21,Enum.EasingStyle.Sine,Enum.EasingDirection.InOut,-1,true),{CFrame=goal}):Play()
     debris:AddItem(a,t)
    end
   end
   if zap then
    for i=1,4 do bolt(p,Z,R(0,0,i*1.57).UpVector*2.6,.18,3,t) end
   end
   spray(p,sheets[k],zap and c or white,fire and 3.8 or 3,9,.35,3,24,t,14,2)
   if fire then dust(p,2,1,6) end
  end
  spray(p,nil,(earth or fire) and c or h,.42,7,.35,4,26,t,150,-12)
 elseif phase=="impact" then
  local at=data.position or data.pos or data.target or x
  local floor=data.ground or at
  local p=anchor(face(at,Y),1.4)
  local base=anchor(C(floor),.6)
  flash(at,(form=="Stream" or form==2) and 2 or 4)
  ring(base,C(),8,water and white or h,.55,.36,true)
  if form=="Stream" or form==2 or form=="Wall" or form==5 then
   return root
  end
  spray(p,fire and "blast" or sheets[k],earth and c or zap and c or white,fire and 17 or 13,0,.84,1,0,0,0,0)
  spray(p,nil,h,.5,32,.48,32,0,0,80,-48)
  if fire or wind or earth then dust(p,6,6,0) end
  if earth then fragments(root,at,k,8,c,gm) end
  for i=1,7 do
   local v=R(0,i*.898,0).LookVector
   if zap then bolt(base,Z,v*6+Y*math.abs(rand(4)),.26,4,.19)
   elseif wind then ring(base,R(rand(.7),i,rand(.6)),5+rand(2),white,.27,.25,true)
   elseif earth then
    local crack=part(root,face(floor+v*2.5,v),V(.14,.04,5),c:Lerp(rgb(0,0,0),.65),0,.85,gm)
    tween(crack,.84,{Transparency=1})
   end
  end
  if fire or zap then
   local mark=part(root,C(floor)*R(0,0,1.571),V(.055,5,5),rgb(36,24,20),.25,1.2,true)
   mark.Shape=Enum.PartType.Cylinder
   tween(mark,1.2,{Transparency=1})
  end
 elseif phase=="stream" then
  local p=anchor(forward,t+1)
  local hit=anchor(face(y,Y),t+1)
  local tip=V(0,0,-len)
  local a,b=pin(p,Z),pin(p,tip)
  debris:AddItem(a,t)
  debris:AddItem(b,t)
  if earth then
   local steps=math.clamp(math.ceil(len/3),3,12)
   for i=1,steps do
    task.delay(t*(i-1)/steps,function()
     if not root.Parent then return end
     local point=x:Lerp(y,i/steps)
     local cf=C(point)*R(rand(.35),rand(3),.65)
     local spike=part(root,cf-Y*3,V(1.6+rand(.5),5+rand(1.5),1.8+rand(.5)),c:Lerp(h,math.abs(rand(.25))),0,.7,gm)
     spike.Shape=Enum.PartType.Wedge
     tween(spike,.12,{CFrame=cf+Y})
     task.delay(.32,function() if spike.Parent then tween(spike,.36,{CFrame=cf-Y*4}) end end)
    end)
   end
   tween(p,t,{CFrame=forward+delta},true)
   dust(p,5,3,18)
   fragments(root,y,k,4,c,gm)
  else
   if zap then
    bolt(p,Z,tip,.56,math.clamp(math.ceil(len/3),6,17),t)
    link(a,b,rgb(255,154,4),.28,.14,.56)
   else
    link(a,b,c,1.3,fire and 6 or wind and 5 or 2,wind and .89 or .42)
    link(a,b,h,.68,fire and 3 or 1,wind and .85 or .08)
    local hoop=anchor(forward,t)
    ts:Create(hoop,TweenInfo.new(.24,Enum.EasingStyle.Linear,Enum.EasingDirection.Out,-1,false),{CFrame=forward*C(0,0,-len/5)*R(0,0,1.3)}):Play()
    for i=1,4 do
     local cf=C(0,0,-len*i/5)*R(0,0,i)*R(1.57,0,0)
     ring(hoop,cf,wind and 3 or fire and 1+i*.36 or 1.12,h,.19,t,false)
    end
    spray(p,sheets[k],white,fire and 4 or 3,len/.38,.4,2,48,t,2,0)
   end
   spray(p,nil,h,.36,len/.38,.4,5,42,t,3,-4)
   spray(hit,water and "splash" or fire and "flame" or zap and "fork" or "gust",zap and c or white,5,3,.32,2,10,t,52,1)
   spray(hit,nil,h,.42,17,.4,6,25,t,80,-25)
   if fire then
    spray(p,"smoke",rgb(103,88,84),3,len/.48,.51,2,10,t,6,9)
   elseif wind then
    spray(p,"smoke",rgb(215,198,168),4,len/.54,.54,2,9,t,6,-6)
   end
   if wind then
    for i=1,5 do
     local leaf=part(root,forward,V(.22,.05,.48),rgb(129,153,79),0,t,true)
     ts:Create(leaf,TweenInfo.new(.31+i*.053,Enum.EasingStyle.Linear,Enum.EasingDirection.Out,-1,false),{CFrame=forward*C(rand(3),rand(3),-len)*R(i,2,i)}):Play()
    end
   end
   flash(y,2)
   if fire then
    for i=1,math.min(24,math.floor(t/.14)) do
     task.delay(i*.14,function() if hit.Parent then flash(y,1.4+rand(.5)) end end)
    end
   end
  end
 elseif phase=="wall" then
  local w,height=data.width or 16,data.height or 9
  local horizontal=V(dir.X,0,dir.Z)
  local cf=face(x,horizontal.Magnitude>.01 and horizontal or Vector3.zAxis)
  local base=anchor(cf,t+1.3)
  local line=part(root,cf*R(math.pi/2,0,0),V(w,.1,.1),white,1,t+1.3)
  local top=line.CFrame+Y*height
  if earth or wind then
   dust(line,5,7,wind and 12 or 0)
   ring(base,C(),w*.55,h,.38,.38,true)
  end
  if earth then
   fragments(root,x,k,6,c,gm)
   for i=-2,2 do
    local endCF=cf*C(i*w/5,height*.47,0)*R(rand(.08),rand(.12),rand(.08))
    local slab=part(root,endCF-Y*height,V(w*.23,height+rand(1.5),3.4),c:Lerp(h,math.abs(rand(.24))),0,t+.45,gm)
    -- jagged rock cap so the wall top isn't a flat box edge
    local capH=1.5+math.abs(rand(1.2))
    local cap=chunk(part(root,slab.CFrame*C(rand(.6),slab.Size.Y/2+capH/2,0)*R(0,rng:NextInteger(0,1)*math.pi,0),V(w*.23,capH,3.4),slab.Color:Lerp(h,.15),0,t+.45,gm))
    local weld=Instance.new("WeldConstraint")
    weld.Part0,weld.Part1=slab,cap
    weld.Parent=cap
    cap.Anchored=false
    tween(slab,.15,{CFrame=endCF})
    task.delay(t,function() if slab.Parent then tween(slab,.38,{CFrame=endCF-Y*height}) end end)
   end
   task.delay(t,function() if root.Parent then fragments(root,x,k,8,c,gm) end end)
  else
   for i=-2,2 do
    local v=V(i*w/5,0,0)
    if zap then
     bolt(base,v+Y*height,v,.35,6,t)
     flash(x+cf.RightVector*v.X,1.7)
    else
     local a,b=pin(base,v),pin(base,v)
     local beam=link(a,b,c,w*.25,fire and .15 or w*.22,wind and .89 or .42)
     beam.CurveSize0=wind and 3 or .6
     beam.CurveSize1=wind and 3 or .6
     tween(b,.16,{Position=v+Y*height})
     task.delay(t,function()
      if b.Parent then tween(b,.22,{Position=v}) end
     end)
     debris:AddItem(a,t+.23)
     debris:AddItem(b,t+.23)
    end
   end
   spray(line,sheets[k],zap and c or white,fire and 5 or 4,height/.46,.55,9,48,t,7,0)
   spray(line,nil,h,.46,height*2,.55,16,30,t,19,-9)
   if water then
    local crest=anchor(top,t+.6)
    crest.Size=line.Size
    spray(crest,nil,white,.7,6,.45,8,36,t,58,-26)
   end
   if wind then
    local vortex=anchor(cf,t)
    ts:Create(vortex,TweenInfo.new(.55,Enum.EasingStyle.Linear,Enum.EasingDirection.Out,-1,false),{CFrame=cf*C(0,height*.22,0)*R(0,2.1,0)}):Play()
    for i=1,3 do ring(vortex,C(0,height*i/4,0)*R(.16,0,.1),w*.41,white,.24,t,false) end
   end
   task.delay(t,function()
    if not line.Parent then return end
    if fire then dust(line,5,10,0)
    elseif water then spray(line,"splash",white,7,3,.7,6,0,0,18,0) end
   end)
  end
 end
 return root
end
return JutsuFX
