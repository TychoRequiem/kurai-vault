-- Thunderbolt v2, films in slow motion (Edit, main). Needs preview.luau loaded and _G.B2.src = the source of lightning-v2/InkLightning.luau. Take tools/studio-lock.ps1 first.
-- Start step.ps1 -Dir <frames> -Seconds <60 per view> -Period 480, then: return _G.B2.views({ { clock, eye, to }, ... }) -> "ms0 strike hold" per view, for slow.py / tofilm.py.
-- Studio runs at about 9 frames a second in the background; particles start late then, so the test's clock waits HOLD seconds at the strike. Not needed in the game.
local B, P = _G.B2, _G.InkP
local V3, Run = Vector3.new, game:GetService("RunService")
local SLOW, HOLD, K = 24, 1.4, 1.05
local v = 0
P.clock = function() return v end
P.setSlow = function(s) P.slow = s end
P.delay = function(t, f, ...) local a, s = table.pack(...), v return task.spawn(function() while v - s < (t or 0) do task.wait() end f(table.unpack(a, 1, a.n)) end) end
P.wait = function(t) local s = v repeat task.wait() until v - s >= (t or 0) end
P.debris = { AddItem = function(_, i, t) P.delay(t or 1, function() i:Destroy() end) end }
P.info = function(t, ...) return TweenInfo.new(t * P.slow, ...) end
B.stop = function()
	local o, cam = B.old, workspace.CurrentCamera
	if o then game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame, game.StarterGui.ShowDevelopmentGui = o[1], o[2], o[3], o[4] B.old = nil end
	P.clear()
end
B.film = function(clock, eye, to)
	local cam, O = workspace.CurrentCamera, V3(0, 3000, 0)
	B.old = { game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame, game.StarterGui.ShowDevelopmentGui }
	-- the same stones and the same lying picture every time, for the film only
	local s = B.src:gsub("local function stones%(flat, s, rock%)\n", "%0\t\trng = Random.new(5)\n"):gsub("NumberRange%.new%(0%.02%), Enum%.NormalId%.Top, NumberRange%.new%(%-180, 180%)", "NumberRange.new(0.02), Enum.NormalId.Top, NumberRange.new(40)")
	P.src, P.slow = { InkLightning = s }, SLOW / K
	local V = P.load() P.src = nil
	V.FX.sound, V.FX.shake = function() end, function() end
	V.FX.flash = function(pos, color, range, bright, time)
		local h, l = V.FX.host(CFrame.new(pos), Vector3.one * 0.2, time + 0.1), Instance.new("PointLight")
		l.Color, l.Range, l.Brightness, l.Parent = color, range, bright, h
		V.FX.run(time, 0, function(q) l.Brightness = bright * (1 - q) ^ 2 end, function() l.Brightness = 0 end)
	end
	local man = P.floor(Enum.Material.Ground, Color3.fromRGB(104, 80, 62), O)
	man:PivotTo(CFrame.lookAt(O + V3(0, 3, 0), O + V3(0, 3, -50)))
	man.Humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	man["Right Arm"].CFrame = man.Torso.CFrame * CFrame.new(1.5, 1.6, -0.2) * CFrame.Angles(math.rad(170), 0, 0)
	game.Lighting.ClockTime, cam.FieldOfView, cam.CFrame = clock, 70, CFrame.lookAt(O + eye, O + to)
	task.wait(1.2) game.StarterGui.ShowDevelopmentGui = false task.wait(0.3)
	local hold = 0
	local con = Run.Heartbeat:Connect(function(d) if hold > 0 then hold -= d else v += d / SLOW end end)
	local s0, ms, a, b = v, DateTime.now().UnixTimestampMillis, nil, nil
	V.charge({ jutsu = "Lightning_Spark", char = man, time = 0.6 })
	while v - s0 < 0.6 do task.wait() end
	V.strike({ jutsu = "Lightning_Spark", id = "f" .. ms, at = O + V3(0, 0, -30), wait = 0.6, radius = 7 })
	while v - s0 < 2.2 do
		local now, g = DateTime.now().UnixTimestampMillis - ms, v - s0 - 1.2
		if g < 0 then a = now - g * 1000 * SLOW elseif hold <= 0 and a and not b then if B.held then b = now - g * 1000 * SLOW else B.held, hold = true, HOLD end end
		task.wait()
	end
	B.held = nil con:Disconnect() B.stop()
	return ("%d %d %d"):format(ms, a, b - a)
end
B.views = function(list) local out = {} for _, x in list do table.insert(out, B.film(x[1], x[2], x[3])) end return table.concat(out, " | ") end
