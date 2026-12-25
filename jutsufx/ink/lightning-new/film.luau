-- Ink thunder on film, in slow motion (Edit, main). After lightning-v2/film.luau. Take tools/studio-lock.ps1 first. pack.py puts this, preview.luau and the module in one file:
-- for _, m in game:GetObjects("rbxasset://n2r/ink/<out>.rbxmx") do ... end ; _G.T.src = <module source> ; _G.T.film({ clock, eye, to, slow, seed }) -> "ms0 strike hold slow" for tostrip.py / tofilm.py.
-- Studio in the background starts particles late, so the test's clock waits HOLD seconds at the strike. Not needed in the game.
local T, P = _G.T or {}, _G.InkP
_G.T = T
local V3, Run = Vector3.new, game:GetService("RunService")
local HOLD, K = 1.4, 1.05
local v = 0
P.clock = function() return v end
P.setSlow = function(s) P.slow = s end
P.delay = function(t, f, ...) local a, s = table.pack(...), v return task.spawn(function() while v - s < (t or 0) do task.wait() end f(table.unpack(a, 1, a.n)) end) end
P.wait = function(t) local s = v repeat task.wait() until v - s >= (t or 0) end
P.debris = { AddItem = function(_, i, t) P.delay(t or 1, function() i:Destroy() end) end }
P.info = function(t, ...) return TweenInfo.new(t * P.slow, ...) end
T.stop = function()
	local o, cam = T.old, workspace.CurrentCamera
	if T.con then T.con:Disconnect() T.con = nil end
	if o then game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame, game.StarterGui.ShowDevelopmentGui = o[1], o[2], o[3], o[4] T.old = nil end
	P.clear()
end
T.film = function(x)
	local clock, eye, to, SLOW, seed, tail = x[1], x[2], x[3], x[4] or 24, x[5] or 1, x[6] or 1.3
	local cam, O = workspace.CurrentCamera, V3(0, 3000, 0)
	T.old = { game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame, game.StarterGui.ShowDevelopmentGui }
	local ok, err = pcall(function()
		-- the same throw of the dice every time, for the film only
		P.src, P.slow = { InkLightning = (T.src:gsub("local rng = Random%.new%(%)", "local rng = Random.new(" .. seed .. ")")) }, SLOW / K
		local V = P.load() P.src = nil
		V.FX.sound, V.FX.shake = function() end, function() end
		local man = P.floor(Enum.Material.Ground, Color3.fromRGB(104, 80, 62), O)
		man:PivotTo(CFrame.lookAt(O + V3(0, 3, 0), O + V3(0, 3, -50)))
		man.Humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		man["Right Arm"].CFrame = man.Torso.CFrame * CFrame.new(1.5, 1.6, -0.2) * CFrame.Angles(math.rad(170), 0, 0)
		game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame = clock, 70, CFrame.lookAt(O + eye, O + to)
		task.wait(1.2) game.StarterGui.ShowDevelopmentGui = false task.wait(0.3)
		local hold = 0
		T.con = Run.Heartbeat:Connect(function(d) if hold > 0 then hold -= d else v += d / SLOW end end)
		local s0, ms, a, b = v, DateTime.now().UnixTimestampMillis, nil, nil
		V.charge({ jutsu = "Lightning_Spark", char = man, time = 0.6 })
		while v - s0 < 0.6 do task.wait() end
		V.strike({ jutsu = "Lightning_Spark", id = "f" .. ms, at = O + V3(0, 0, -25), wait = 0.6, radius = 7 })
		local held = false
		while v - s0 < 1.2 + tail do
			local now, g = DateTime.now().UnixTimestampMillis - ms, v - s0 - 1.2
			if g < 0 then a = now - g * 1000 * SLOW elseif hold <= 0 and a and not b then if held then b = now - g * 1000 * SLOW else held, hold = true, HOLD end end
			task.wait()
		end
		T.last = ("%d %d %d %g"):format(ms, a, b - a, SLOW)
	end)
	T.stop()
	return ok and T.last or "ERROR " .. tostring(err)
end
-- runs on its own, so a long film does not hold the tool: T.go({...}, {...}); T.log = the results
T.go = function(...) local L = { ... } T.log = {} task.spawn(function() for _, x in L do table.insert(T.log, T.film(x)) end table.insert(T.log, "END") end) end
return T
