-- Dense strip in one picture (Edit, main): needs _G.InkP loaded. _G.Strip(clock) starts 12 flights and 18 hits one after the other and freezes them all at once. _G.StripEnd() cleans up. _G.Strip(clock,wall,true): 30 moments of the burn-out only, 0.70 to 1.48 s after the hit.
local V3=Vector3.new
_G.StripEnd=function()
	local b=workspace:FindFirstChild("TESTING_Strip")
	if b then game.Lighting.ClockTime=b:GetAttribute("Clock") workspace.CurrentCamera.FieldOfView=b:GetAttribute("Fov") b:Destroy() end
	_G.InkP.clear() game.StarterGui.ShowDevelopmentGui=true
end
_G.Strip=function(clock,wall,burn)
	local P=_G.InkP P.slow=8 local V=P.load() P.setSlow(8)
	local old=workspace:FindFirstChild("TESTING_Strip") if old then old:Destroy() end
	local box=Instance.new("Folder") box.Name="TESTING_Strip" box:SetAttribute("Clock",game.Lighting.ClockTime) box:SetAttribute("Fov",workspace.CurrentCamera.FieldOfView) box.Parent=workspace
	game.StarterGui.ShowDevelopmentGui=false if clock then game.Lighting.ClockTime=clock end
	local O=V3(0,3000,0) local cam=workspace.CurrentCamera
	cam.FieldOfView=30 cam.CFrame=CFrame.lookAt(O+V3(0,4,175),O)
	local function part(size,pos,col) local p=Instance.new("Part") p.Anchored,p.Size,p.Position,p.Color,p.Material,p.Parent=true,size,pos,col,Enum.Material.Slate,box return p end
	if wall then part(V3(300,200,1),O+V3(0,0,-30),Color3.fromRGB(44,52,66)) end
	local jobs={}
	for i=0,29 do
		local c,r=i%6,i//6
		local at=O+V3(-62+c*25,36-r*18,0)
		part(V3(23,.4,16),at-V3(0,3.4,0),Color3.fromRGB(70,72,82))
		if i<12 and not burn then
			local t=.05+.09*i -- flight, always caught at the same spot
			table.insert(jobs,{t=t,f=function() V.fly({jutsu="Fire_Ember",id="s"..i,from=at+V3(4-48*t,0,0),dir=V3(1,0,0),speed=48,range=100,size=4.2}) end})
		else
			local h=burn and .7+i*.027 or (i-12)*.055 -- seconds after the hit
			table.insert(jobs,{t=h+.3,f=function() V.fly({jutsu="Fire_Ember",id="s"..i,from=at-V3(48*.3,0,0),dir=V3(1,0,0),speed=48,range=100,size=4.2}) end})
			table.insert(jobs,{t=h,f=function() V["end"]({id="s"..i,at=at,hit=true}) end})
		end
	end
	table.sort(jobs,function(a,b) return a.t>b.t end)
	local T=jobs[1].t+.1 local t0=P.clock()
	for _,j in jobs do while P.clock()-t0<T-j.t do task.wait() end j.f() end
	while P.clock()-t0<T do task.wait() end
	P.setSlow(1e9) local n=0
	for _,e in workspace.KuraiInkFX:GetDescendants() do if e:IsA("ParticleEmitter") then e.TimeScale=0 n+=1 end end
	return n
end
