-- Edit only. The four lightning jutsu caught at their clearest moments in one frozen picture. Needs _G.InkP (preview.luau).
-- _G.Bolt(board 1|2, clock) builds and freezes; _G.BoltEnd() puts camera, clock and workspace back. _G.InkP.src = { InkLightning = source } shows a version that is not installed.
local V3 = Vector3.new
local SLOW = 20
_G.BoltEnd = function()
	local b = workspace:FindFirstChild("TESTING_Bolt")
	if b then
		local cam = workspace.CurrentCamera
		game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame = b:GetAttribute("Clock"), b:GetAttribute("Fov"), b:GetAttribute("Cam")
		game.StarterGui.ShowDevelopmentGui = b:GetAttribute("Gui")
		b:Destroy()
	end
	_G.InkP.clear()
end
_G.Bolt = function(board, clock)
	local P, cam = _G.InkP, workspace.CurrentCamera
	local box = workspace:FindFirstChild("TESTING_Bolt")
	if not box then
		box = Instance.new("Folder")
		box.Name, box.Parent = "TESTING_Bolt", workspace
		box:SetAttribute("Clock", game.Lighting.ClockTime) box:SetAttribute("Fov", cam.FieldOfView) box:SetAttribute("Cam", cam.CFrame) box:SetAttribute("Gui", game.StarterGui.ShowDevelopmentGui)
	end
	box:ClearAllChildren()
	game.StarterGui.ShowDevelopmentGui, game.Lighting.ClockTime = false, clock
	P.slow = SLOW
	local V = P.load()
	V.FX.sound, V.FX.shake = function() end, function() end
	P.setSlow(SLOW)
	local O = V3(0, 3000, 0)
	cam.FieldOfView, cam.CFrame = 30, CFrame.lookAt(O + V3(0, 5, 56), O + V3(0, board == 1 and 0.5 or 0, 0))
	local function floor(y)
		local p = Instance.new("Part")
		p.Anchored, p.Size, p.Position, p.Color, p.Material, p.Parent = true, V3(64, 0.6, 18), O + V3(0, y - 0.3, 0), Color3.fromRGB(112, 104, 92), Enum.Material.Slate, box
	end
	local look = Instance.new("HumanoidDescription")
	for _, k in { "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" } do look[k] = Color3.fromRGB(196, 190, 182) end
	local body = game.Players:CreateHumanoidModelFromDescription(look, Enum.HumanoidRigType.R6)
	for _, p in body:GetDescendants() do if p:IsA("BodyColors") then p:Destroy() elseif p:IsA("BasePart") then p.Anchored, p.Color = true, Color3.fromRGB(196, 190, 182) end end
	local function man(x, y, z, turn)
		local m = body:Clone()
		m:PivotTo(CFrame.new(O + V3(x, y + 3, z or 0)) * CFrame.Angles(0, math.rad(turn or 0), 0))
		m.Parent = box
		return m
	end
	local jobs, n = {}, 0
	local function job(t, f) table.insert(jobs, { t = t, f = f }) end -- t: seconds before the picture is taken
	local function id() n += 1 return "b" .. n end
	local X = Vector3.xAxis
	if board == 1 then
		floor(-11)
		for x, t in { [-19] = 0.03, [-2] = 0.14 } do
			man(x, -11, -1.5)
			job(0.6 + t, function() V.strike({ jutsu = "Lightning_Spark", id = id(), at = O + V3(x, -11, 0), wait = 0.6, radius = 7 }) end)
		end
		man(8, -11, 0, -90) man(25, -11, -2, 90) man(22, -11, 4, 90)
		job(0.08, function() V.hit({ jutsu = "Lightning_Fork", from = O + V3(10, -7.4, 0), ends = { { at = O + V3(24.4, -7, -2), hit = true }, { at = O + V3(21.4, -8.4, 4), hit = true } } }) end)
	else
		floor(1) floor(-12)
		local function throw(kind, x, y, speed, range, size, fly, hit)
			local k, far = nil, speed * fly
			job(fly + (hit or 0), function() k = id() V.fly({ jutsu = kind, id = k, from = O + V3(x - far, y, 0), dir = X, speed = speed, range = range, size = size }) end)
			if hit then job(hit, function() V["end"]({ id = k, at = O + V3(x, y, 0), hit = true }) end) end
		end
		throw("Lightning_Pearl", -17, 5, 70, 80, 2.6, 0.25)
		man(3, 1, -1.5, 90) throw("Lightning_Pearl", 2, 5, 70, 80, 2.6, 0.2, 0.1)
		man(19, 1, -1.5, 90) throw("Lightning_Pearl", 18, 5, 70, 80, 2.6, 0.2, 0.26)
		throw("Lightning_Needle", -12, -8.5, 160, 70, 1.2, 0.14)
		man(3, -12, -1.5, 90) throw("Lightning_Needle", 2, -8.5, 160, 70, 1.2, 0.1, 0.12)
		local c = man(18, -12, 0, 180)
		job(0.3, function() V.charge({ jutsu = "Lightning_Pearl", char = c, time = 0.35 }) end)
	end
	table.sort(jobs, function(a, b) return a.t > b.t end)
	local T, t0 = jobs[1].t + 0.02, P.clock()
	for _, j in jobs do
		while P.clock() - t0 < T - j.t do task.wait() end
		j.f()
	end
	while P.clock() - t0 < T do task.wait() end
	-- lamps that a tween is putting out stay as they are now
	for _, a in workspace.Terrain:GetChildren() do
		local l = a:IsA("Attachment") and a:FindFirstChildOfClass("PointLight")
		if l and (a.WorldPosition - O).Magnitude < 80 then -- only our own
			local h = Instance.new("Part")
			h.Anchored, h.Transparency, h.Size, h.Position, h.CanCollide, h.Parent = true, 1, Vector3.one * 0.2, a.WorldPosition, false, box
			l:Clone().Parent = h
			l.Enabled = false
		end
	end
	for _, e in workspace.KuraiInkFX:GetDescendants() do
		if e:IsA("ParticleEmitter") then
			if e.Enabled and e.Rate > 0 then e:Emit(2) end -- Rate does not run in Edit
			task.defer(function() e.TimeScale = 0 end)
		end
	end
	P.setSlow(1e9)
end
