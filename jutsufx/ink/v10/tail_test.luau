-- Fireball v10, tail test in Edit (main): row A = three Beams (static_test.luau), row B = simulated tail as a 4x4 strip on the same plane as the head.
-- Load: _G.F10 = loadstring(this)() ; F10.build(tag) ; F10.clear()
assert(game.PlaceId==18519811112)
local V3,CF,C,K,N=Vector3.new,CFrame,Color3.new,ColorSequenceKeypoint.new,NumberSequenceKeypoint.new
local M={} local O,U=V3(0,3000,0),5.1/3.5
local function ns(...) local l={} for _,k in {...} do table.insert(l,N(k[1],k[2])) end return NumberSequence.new(l) end
local AGE=ColorSequence.new({K(0,C(1,1,1)),K(.38,C(1,1,1)),K(.6,C(1,.62,.45)),K(.8,C(.75,.25,.16)),K(1,C(.4,.08,.05))})
function M.clear() local b=workspace:FindFirstChild("TESTING_Fire10") if b then game.Lighting.ClockTime=b:GetAttribute("Clock") b:Destroy() end game.StarterGui.ShowDevelopmentGui=true end
function M.build(tag,cam)
	M.clear() cam=cam or O+V3(0,5,34)
	local box=Instance.new("Folder") box.Name="TESTING_Fire10" box:SetAttribute("Clock",game.Lighting.ClockTime) box.Parent=workspace
	local fl=Instance.new("Part") fl.Anchored=true fl.Size=V3(300,2,300) fl.Position=O-V3(0,5,0) fl.Material=Enum.Material.Ground fl.Color=Color3.fromRGB(96,78,60) fl.Parent=box
	game.StarterGui.ShowDevelopmentGui=false
	local function T(n,t) return "rbxasset://n2r/fire10/"..n.."_"..(t or "c")..".png" end
	local all={}
	local function strip(p,off,tex,wide,z,dir,see,ball)
		local at=Instance.new("Attachment") at.Parent=p
		local e=Instance.new("ParticleEmitter") e.Texture=tex
		e.FlipbookLayout,e.FlipbookMode,e.FlipbookFramerate,e.FlipbookBlendFrames=Enum.ParticleFlipbookLayout.Grid4x4,Enum.ParticleFlipbookMode.Loop,NumberRange.new(17.9),true
		e.Lifetime,e.Rate,e.LightEmission,e.LightInfluence,e.Brightness,e.LockedToPart,e.Transparency,e.ZOffset=NumberRange.new(20),0,0,0,1.5,true,NumberSequence.new(0),z
		e.Size=NumberSequence.new(wide*U/2)
		if ball then e.Speed,e.Orientation=NumberRange.new(0),Enum.ParticleOrientation.FacingCameraWorldUp
		else
			e.Speed,e.Rotation,e.Orientation,e.SpreadAngle=NumberRange.new(.02),NumberRange.new(-90),Enum.ParticleOrientation.VelocityParallel,Vector2.zero
			local flat=(dir-see*dir:Dot(see)).Unit at.CFrame=CF.fromMatrix(-dir*off*U,flat:Cross(see).Unit,flat)
		end
		e.Parent=at table.insert(all,e)
	end
	local function make(pos,dir,kind)
		local p=Instance.new("Part") p.Anchored,p.CanCollide,p.Transparency,p.Size,p.CFrame,p.Parent=true,false,1,V3(.2,.2,.2),CF.new(pos),box
		local see=(pos-cam).Unit
		if kind=="beam" then
			local a0,a1=Instance.new("Attachment"),Instance.new("Attachment") a0.Parent,a1.Parent=p,p
			a0.CFrame=CF.fromMatrix(Vector3.zero,-dir,Vector3.yAxis) a1.CFrame=CF.fromMatrix(-dir*8.5*U+V3(0,.9,0),-dir,Vector3.yAxis)
			local function beam(tex,w0,w1,clear,z,col,b)
				local e=Instance.new("Beam") e.Attachment0,e.Attachment1,e.Texture,e.TextureMode,e.TextureLength,e.TextureSpeed=a0,a1,T(tex),Enum.TextureMode.Wrap,6*U,1.1
				e.FaceCamera,e.Width0,e.Width1,e.Segments=true,6*U*w0,6*U*w1,20
				e.LightEmission,e.LightInfluence,e.Brightness,e.Transparency,e.ZOffset,e.Color=0,0,b or 1.5,clear,z,col
				e.CurveSize0,e.CurveSize1,e.Parent=2,1.5,p
			end
			beam("soot",1.15,1.15,ns({0,1},{.3,.85},{.6,.45},{.8,.6},{1,1}),-1,ColorSequence.new(Color3.fromRGB(28,18,16)),1)
			beam("tail3",1,.7,ns({0,1},{.36,1},{.5,0},{.62,.15},{.8,.7},{.93,1},{1,1}),0,AGE)
			beam("tail2",1,1,ns({0,1},{.14,1},{.28,0},{.42,0},{.62,1},{1,1}),.2,AGE)
			beam("tail1",1,1,ns({0,1},{.1,0},{.24,0},{.44,1},{1,1}),.6,AGE)
		elseif kind=="sim" then strip(p,2.8,T("simtail",tag),8.8,.6,dir,see) end
		if kind=="ball" then strip(p,0,T("ball"),5.6,.4,dir,see,true) else strip(p,.55,T("head"),7.4,.4,dir,see) end
		local l=Instance.new("PointLight") l.Color,l.Range,l.Brightness,l.Shadows,l.Parent=Color3.fromRGB(255,158,84),20,.8,false,p
	end
	local a=V3(.62,0,-.78).Unit
	make(O+V3(-6,9,0),V3(1,0,0),"beam") make(O+V3(13,9,0),a,"beam")
	make(O+V3(-6,1,0),V3(1,0,0),"sim") make(O+V3(13,1,0),a,"sim") make(O+V3(20,5,0),V3(0,0,-1),"ball")
	local ids={} for _,d in box:GetDescendants() do if d:IsA("Beam") or d:IsA("ParticleEmitter") then table.insert(ids,d) end end
	game:GetService("ContentProvider"):PreloadAsync(ids)
	task.wait(1) for _,e in all do e:Emit(1) end
	return #ids
end
return M
