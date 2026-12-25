-- The lightning family on film, in slow motion (Edit, main). After ../lightning-new/film.luau. Take tools/studio-lock.ps1 first. build.py <n> family packs it with preview.luau, the test version ("bolt")
-- and the installed one ("now"). _G.T.srcs = { bolt = source, now = source }
-- T.go({ move = "Fork", src = "bolt", clock = 14, eye = , to = , slow = 24, seed = 1, tail = 1.2, slope = degrees }, ...) -> T.log: "name move src clock ms:seconds ms:seconds ..." for family_film.py.
-- Seconds count from the moment the move is let go (Thunderbolt: from the strike). Between two points time runs evenly; it stands still for a moment when particles have to start.
local T, P = _G.T or {}, _G.InkP
_G.T = T
local V3, Run = Vector3.new, game:GetService("RunService")
local K = 1.05
local v = 0
P.clock = function() return v end
P.setSlow = function(s) P.slow = s end
P.delay = function(t, f, ...) local a, s = table.pack(...), v return task.spawn(function() while v - s < (t or 0) do task.wait() end f(table.unpack(a, 1, a.n)) end) end
P.wait = function(t) local s = v repeat task.wait() until v - s >= (t or 0) end
P.debris = { AddItem = function(_, i, t) P.delay(t or 1, function() i:Destroy() end) end }
P.info = function(t, ...) return TweenInfo.new(t * P.slow, ...) end
-- windows of plugins that lie over the view: out of sight for the take, back afterwards
local function windows(on)
	if on then for _, g in T.hid or {} do g.Enabled = true end T.hid = nil return end
	T.hid = T.hid or {}
	for _, n in { "TextureLibraryGUI", "MenuGUI", "ViewSelectorScreenGui" } do
		local g = game:GetService("CoreGui"):FindFirstChild(n)
		if g and g.Enabled then g.Enabled = false table.insert(T.hid, g) end
	end
end
T.stop = function()
	windows(true)
	local o, cam = T.old, workspace.CurrentCamera
	if T.con then T.con:Disconnect() T.con = nil end
	if o then game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame, game.StarterGui.ShowDevelopmentGui = o[1], o[2], o[3], o[4] T.old = nil end
	P.clear()
end
-- the numbers of the jutsu book
local MOVE = {
	Spark = { wind = 0.6 }, Fork = { wind = 0.4 },
	Needle = { wind = 0.3, speed = 160, range = 70, size = 1.2 }, Pearl = { wind = 0.35, speed = 70, range = 80, size = 2.6 },
}
T.film = function(x)
	local SLOW, m, id = x.slow or 24, MOVE[x.move], "Lightning_" .. x.move
	local cam, O = workspace.CurrentCamera, V3(0, 3000, 0)
	T.old = { game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame, game.StarterGui.ShowDevelopmentGui }
	local out = {}
	local ok, err = pcall(function()
		-- the same throw of the dice every time, for the film only
		P.src, P.slow = { InkLightning = (T.srcs[x.src]:gsub("local rng = Random%.new%(%)", "local rng = Random.new(" .. (x.seed or 1) .. ")")) }, SLOW / K
		local V = P.load() P.src = nil
		V.FX.sound, V.FX.shake = function() end, function() end
		local man = P.floor(Enum.Material.Ground, Color3.fromRGB(104, 80, 62), O)
		local floor = workspace.TESTING_Floor
		man:PivotTo(CFrame.lookAt(O + V3(0, 3, 0), O + V3(0, 3, -50)))
		man.Humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		local arm, torso = man["Right Arm"], man.Torso
		local up = torso.CFrame * CFrame.new(1.5, 1.6, -0.2) * CFrame.Angles(math.rad(170), 0, 0)
		local ahead = torso.CFrame * CFrame.new(1.4, 0.55, -1) * CFrame.Angles(math.rad(92), 0, 0)
		arm.CFrame = x.move == "Spark" and up or torso.CFrame * CFrame.new(1.5, 1, 0.5) * CFrame.Angles(math.rad(-150), 0, 0)
		local function foe(at)
			local c = man:Clone()
			c["Right Arm"].CFrame = c.Torso.CFrame * CFrame.new(1.5, 0, 0)
			c:PivotTo(CFrame.lookAt(O + at + V3(0, 3, 0), O + V3(0, 3, 0)))
			for _, p in c:GetDescendants() do if p:IsA("BodyColors") or p:IsA("Clothing") then p:Destroy() elseif p:IsA("BasePart") then p.Color = Color3.fromRGB(150, 128, 112) end end
			c.Parent = floor
			task.wait()
			for _, p in c:GetDescendants() do if p:IsA("BasePart") then p.Color = Color3.fromRGB(150, 128, 112) end end
			return O + at + V3(0, 3, 0)
		end
		local strike = O + V3(0, 0, -25)
		if x.slope then
			local s, a = floor:Clone(), math.rad(x.slope)
			s:ClearAllChildren()
			s.Size, s.CFrame, s.Parent = V3(70, 2, 70), CFrame.new(strike + V3(0, 8, 0)) * CFrame.Angles(0, math.rad(x.face or 0), 0) * CFrame.Angles(a, 0, 0) * CFrame.new(0, -1, 0), floor
			strike += V3(0, 8, 0)
		end
		game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame = x.clock, 70, CFrame.lookAt(O + x.eye, O + x.to)
		windows(false)
		task.wait(1.2) game.StarterGui.ShowDevelopmentGui = false task.wait(0.3)
		local hold, s0, z = 0, v, v + m.wind
		local function mark() table.insert(out, ("%d:%.4f"):format(DateTime.now().UnixTimestampMillis, v - z)) end
		local function still(t)
			mark()
			hold = t
			while hold > 0 do task.wait() end
			mark()
		end
		local function till(t) while v - z < t do task.wait() end end
		T.con = Run.Heartbeat:Connect(function(d) if hold > 0 then hold -= d else v += d / SLOW end end)
		mark()
		V.charge({ jutsu = id, char = man, time = m.wind })
		if x.move == "Spark" then
			V.strike({ jutsu = id, id = "f" .. s0, at = strike, wait = m.wind, radius = 7 })
			till(0)
			still(1.4)
		elseif x.move == "Fork" then
			local ends = {}
			for _, at in x.foes or { V3(-3.5, 0, -21), V3(4.5, 0, -18) } do table.insert(ends, { at = foe(at) + V3(0, 0, 1), hit = true }) end
			if x.loose then table.insert(ends, { at = O + V3(7, 4.5, -15) }) end
			till(0)
			arm.CFrame = ahead
			V.hit({ jutsu = id, char = man, from = O + V3(0, 3.6, -1.5), ends = ends })
			still(1.2)
		else
			local to = foe(V3(0, 0, -22)) + V3(0, 0, 1)
			till(0)
			arm.CFrame = ahead
			local from = O + V3(0, 3.4, -2.5)
			local dir, far = (to - from).Unit, (to - from).Magnitude
			V.fly({ id = "f" .. s0, jutsu = id, from = from, dir = dir, speed = m.speed, range = m.range, size = m.size })
			still(0.9)
			till(far / m.speed)
			V["end"]({ id = "f" .. s0, jutsu = id, at = to, dir = dir, hit = true, size = m.size })
			till(far / m.speed + (x.move == "Needle" and 0.055 or 0.004))
			still(1.2)
		end
		till(x.tail or 1.2)
		mark()
	end)
	T.stop()
	return ok and ("%s %s %g %s"):format(x.move, x.src .. (x.slope and "-slope" or ""), x.clock, table.concat(out, " ")) or "ERROR " .. tostring(err)
end
-- runs on its own, so a long film does not hold the tool: T.go({...}, {...}); T.log = the results
T.go = function(...) local L = { ... } T.log = {} task.spawn(function() for _, x in L do table.insert(T.log, T.film(x)) end table.insert(T.log, "END") end) end
return T
