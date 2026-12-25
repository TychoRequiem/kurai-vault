-- Indoor walk check (2026-12-23, Leaf; reuse for Sand and Mist): compares what you stand on / bump into with the triangles you see.
-- Run once per Studio session in Edit: puts the functions in _G.KWF. Then: V=K.vis(mn,mx) ; return K.flood(V,{start},mn,mx,opt)
local AS=game:GetService("AssetService")
local K={cache=_G.KWF and _G.KWF.cache or {}} _G.KWF=K
local function aabb(cf,s)
 local r,u,l=cf.RightVector*s.X/2,cf.UpVector*s.Y/2,cf.LookVector*s.Z/2
 local h=Vector3.new(math.abs(r.X)+math.abs(u.X)+math.abs(l.X),math.abs(r.Y)+math.abs(u.Y)+math.abs(l.Y),math.abs(r.Z)+math.abs(u.Z)+math.abs(l.Z))
 return cf.Position-h,cf.Position+h
end
K.aabb=aabb
function K.vis(mn,mx)
 local V={mesh={},box={},fail={}}
 for _,p in workspace:GetDescendants() do
  if p:IsA("BasePart") and not p:IsA("Terrain") and p.Transparency<0.9 then
   local a,b=aabb(p.CFrame,p.Size)
   if a.X<mx.X and b.X>mn.X and a.Y<mx.Y and b.Y>mn.Y and a.Z<mx.Z and b.Z>mn.Z then
    if p:IsA("MeshPart") then
     local e=K.cache[p.MeshId]
     if e==nil then
      local ok,em=pcall(function() return AS:CreateEditableMeshAsync(Content.fromUri(p.MeshId)) end)
      if ok and em then e={em=em,c=em:GetCenter(),s=em:GetSize()} else e=false table.insert(V.fail,p:GetFullName().." "..tostring(em)) end
      K.cache[p.MeshId]=e
     end
     if e then table.insert(V.mesh,{p=p,a=a,b=b,e=e,cf=p.CFrame,k=Vector3.new(e.s.X<1e-3 and 1 or e.s.X/p.Size.X,e.s.Y<1e-3 and 1 or e.s.Y/p.Size.Y,e.s.Z<1e-3 and 1 or e.s.Z/p.Size.Z)}) end
    else table.insert(V.box,{p=p,a=a,b=b,cf=p.CFrame,h=p.Size/2}) end
   end
  end
 end
 return V
end
local max,min,abs=math.max,math.min,math.abs
local function seg(o,e,a,b) return max(o.X,e.X)>=a.X and min(o.X,e.X)<=b.X and max(o.Y,e.Y)>=a.Y and min(o.Y,e.Y)<=b.Y and max(o.Z,e.Z)>=a.Z and min(o.Z,e.Z)<=b.Z end
local trp=RaycastParams.new() trp.FilterType=Enum.RaycastFilterType.Include trp.FilterDescendantsInstances={workspace.Terrain}
local prp=RaycastParams.new() prp.RespectCanCollide=true prp.IgnoreWater=true
K.prp=prp
function K.cast(V,o,d)
 local best,bp=1,nil local e=o+d
 for _,m in V.mesh do if seg(o,e,m.a,m.b) then
  local lo=m.cf:PointToObjectSpace(o)*m.k+m.e.c local ld=m.cf:VectorToObjectSpace(d)*m.k
  local f,pt=m.e.em:RaycastLocal(lo,ld)
  if f and pt then local t=(pt-lo):Dot(ld)/ld:Dot(ld) if t>=0 and t<best then best=t bp=m.p end end
 end end
 for _,m in V.box do if seg(o,e,m.a,m.b) then
  local lo=m.cf:PointToObjectSpace(o) local ld=m.cf:VectorToObjectSpace(d) local t0,t1,ok=0,1,true
  for _,x in {"X","Y","Z"} do local q,r,h=lo[x],ld[x],m.h[x]
   if abs(r)<1e-6 then if abs(q)>h then ok=false end else local a1,a2=(-h-q)/r,(h-q)/r if a1>a2 then a1,a2=a2,a1 end t0=max(t0,a1) t1=min(t1,a2) end end
  if ok and t0<=t1 and t0>0 and t0<best then best=t0 bp=m.p end
 end end
 local h=workspace:Raycast(o,d,trp) if h then local t=h.Distance/d.Magnitude if t<best then best=t bp=workspace.Terrain end end
 return bp and best*d.Magnitude or nil,bp
end
local soft={cloth=1,cloth2=1,linen=1,linen2=1,rope=1,trimcloth=1,leaf=1,veg=1,soil=1,straw=1,rice=1,herb=1,steam=1}
local function nm(p) return p and (p.Parent and p.Parent.Name.."."..p.Name or p.Name) or "-" end
-- walks from the start points over what is really solid. opt.step grid, opt.up highest step (2 walk, 7 jump), opt.novis skip looking
function K.flood(V,starts,mn,mx,opt)
 opt=opt or {} local st,up=opt.step or 1.25,opt.up or 2
 local seen,q,G={}, {}, {} local n=0
 local function add(kind,p,pos,val) local k=kind.." "..nm(p) local g=G[k] if not g then g={n=0,s=0,m=0,at=pos} G[k]=g end g.n+=1 g.s+=val if abs(val)>abs(g.m) then g.m=val g.at=pos end end
 local dn=Vector3.new(0,-1,0)
 local function put(ix,iz,y,from)
  local x,z=ix*st,iz*st if x<mn.X or x>mx.X or z<mn.Z or z>mx.Z then return end
  local h=workspace:Raycast(Vector3.new(x,y+up+.2,z),dn*(up+14),prp) if not h or h.Position.Y<mn.Y or h.Position.Y>mx.Y then return end
  local k=ix..","..iz..","..math.floor(h.Position.Y/1.5+.5) if seen[k] then return end
  local c=workspace:Raycast(h.Position+Vector3.new(0,.2,0),Vector3.new(0,4.6,0),prp) if c then return end
  seen[k]={x,h.Position.Y,z,h.Instance} table.insert(q,{ix,iz,h.Position.Y,h.Instance})
 end
 for _,s in starts do put(math.floor(s.X/st+.5),math.floor(s.Z/st+.5),s.Y) end
 local i,t=1,os.clock() local size=Vector3.new(1.5,2.6,1.5)
 while i<=#q do
  local s=q[i] i+=1 n+=1 local x,y,z=s[1]*st,s[3],s[2]*st local P=Vector3.new(x,y,z)
  if not opt.novis then
   local d,p=K.cast(V,P+Vector3.new(0,2.5,0),dn*8)
   if not d then add("AIR",s[4],P,5.5) else local df=y-(y+2.5-d) if df>.3 then add("FLOAT",s[4],P,df) elseif df<-.3 and p and not soft[p.Name] then add("SINK",p,P,df) end end
  end
  for a,D in {Vector3.new(1,0,0),Vector3.new(-1,0,0),Vector3.new(0,0,1),Vector3.new(0,0,-1)} do
   local b=workspace:Blockcast(CFrame.new(P+Vector3.new(0,(up>3 and up or 2.1)+1.35,0)),size,D*st,prp)
   if not b then put(s[1]+D.X,s[2]+D.Z,y) end
   if not opt.novis then for _,hh in {1.5,4} do
    local o=P+Vector3.new(0,hh,0) local h=workspace:Raycast(o,D*(st+.3),prp)
    if h then if not K.cast(V,o-D*.6,D*(st+1.9)) then add("INVWALL",h.Instance,P,hh) end
    elseif a%2==1 then local d,p=K.cast(V,o,D*st) if d and p and not soft[p.Name] then add("THROUGH",p,P,hh) end end
   end end
  end
  if os.clock()-t>.25 then task.wait() t=os.clock() end
 end
 local L={} for k,g in G do table.insert(L,{g.n,string.format("%s n%d avg%.2f max%.2f at %.0f,%.1f,%.0f",k,g.n,g.s/g.n,g.m,g.at.X,g.at.Y,g.at.Z)}) end
 table.sort(L,function(a,b) return a[1]>b[1] end)
 local o={} for j=1,min(#L,opt.top or 25) do o[j]=L[j][2] end
 local H={} for _,s in seen do local k=math.floor(s[2]/2)*2 H[k]=(H[k] or 0)+1 end
 local hs={} for k,c in H do table.insert(hs,k) end table.sort(hs) local hh={} for _,k in hs do table.insert(hh,k..":"..H[k]) end
 K.seen=seen
 return "cells "..n.." heights "..table.concat(hh," ").."\n"..table.concat(o,"\n")
end
return "ok"
