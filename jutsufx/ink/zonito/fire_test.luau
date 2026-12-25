-- ZonitoVisuals example round Fireball (Edit, main). Needs preview.luau loaded (_G.InkP). Installs nothing.
-- One patched copy of main's InkFire holds both looks: a cast made while _G.ZNEW is true gets the new sparks and smoke, else the present ones.
local V3 = Vector3.new
local Z = { smoke = "rbxassetid://16509877465", spark = "rbxassetid://16879603071" } -- Quick Fog Burst (uploaded by Quantum1zed), Spec12 (uploaded by Z0nito)
local function swap(s, a, b)
	local i, j = s:find(a, 1, true)
	assert(i and not s:find(a, j + 1, true), "anchor: " .. a:sub(1, 50))
	return s:sub(1, i - 1) .. b .. s:sub(j + 1)
end
function _G.ZSource()
	local s = game.ReplicatedStorage.Kurai.InkFire.Source
	s = swap(s, [[local LAMP, HALO =]], [[FX.Sheet.zsmoke, FX.Sheet.zspark = "]] .. Z.smoke .. [[", "]] .. Z.spark .. [["
	local ZHOT = ColorSequence.new({ ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 238, 200)), ColorSequenceKeypoint.new(0.18, Color3.fromRGB(255, 176, 78)), ColorSequenceKeypoint.new(0.38, Color3.fromRGB(236, 104, 36)), ColorSequenceKeypoint.new(1, Color3.fromRGB(120, 40, 20)) })
	local LAMP, HALO =]])
	-- the strip has eight moments and eight empty ones, so a spark lives twice as long to be seen just as long
	s = swap(s, [[e.LightEmission, e.Brightness, e.ZOffset = 1, 4, 3]], [[e.LightEmission, e.Brightness, e.ZOffset = 1, 4, 3
		if _G.ZNEW then
			e.Texture, e.FlipbookLayout, e.FlipbookMode = FX.Sheet.zspark, Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
			e.Lifetime, e.Rotation, e.Squash, e.Color = NumberRange.new(life[1] * 1.9, life[2] * 1.9), LAID, NumberSequence.new(0), ZHOT
			e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, size * _G.ZS.spark, size * _G.ZS.spark * 0.4), NumberSequenceKeypoint.new(1, size * _G.ZS.spark * 0.8, size * _G.ZS.spark * 0.3) })
		end]])
	s = swap(s, [[local function smoke(host, wide, life, clear, z)
		local e = shape(host, "f9smoke", wide, life, nil, z)]], [[local function smoke(host, wide, life, clear, z, new)
		local e = shape(host, new and "zsmoke" or "f9smoke", wide, life, nil, z)
		if new then e.Texture, e.Color, e.LightInfluence, e.Brightness, clear = new.id or FX.Sheet.zsmoke, ColorSequence.new(new.tint), new.lit, 1, new.clear end]])
	-- the strip fades by itself, so the clock only closes the very end
	s = swap(s, "(1 - FX.ss(0.3, 0.97, q))) end)", "(1 - FX.ss(new and 0.8 or 0.3, new and 1 or 0.97, q))) end)")
	s = swap(s, [[e.Size = key({ 0, wide * 0.3 }, { 1, wide * 0.55 })]], [[local g = new and new.smoke or 1
		e.Size = key({ 0, wide * 0.3 * g }, { 1, wide * 0.55 * g })]])
	s = swap(s, [[local _, ground = flatOn(pos)]], [[local znew = _G.ZNEW and (type(_G.ZNEW) == "table" and _G.ZNEW or _G.ZS) or nil
		local _, ground = flatOn(pos)]])
	s = swap(s, [[small and 0.9 or 1.3, 0.6, 2)]], [[(small and 0.9 or 1.3) * (znew and znew.last or 1), 0.6, 2, znew)]])
	s = swap(s, "sparks(host, { 0.35, 0.85 }, { 9, 20 }, 0.16)", "sparks(host, { 0.35, 0.85 }, znew and _G.ZS.fly or { 9, 20 }, 0.16)")
	assert(loadstring(s))
	return s
end
_G.ZS = { spark = 2.4, smoke = 2.1, clear = 0.1, lit = 1, last = 1.35, fly = { 16, 34 }, tint = Color3.fromRGB(50, 50, 55) }

function _G.ZEnd()
	local b = workspace:FindFirstChild("TESTING_ZFire")
	if b then
		local L, cam = game.Lighting, workspace.CurrentCamera
		L.ClockTime, cam.FieldOfView, cam.CFrame = b:GetAttribute("Clock"), b:GetAttribute("Fov"), b:GetAttribute("Cf")
		b:Destroy()
	end
	_G.InkP.clear()
	_G.ZNEW, _G.InkP.src = nil, nil
	game.StarterGui.ShowDevelopmentGui = true
end
-- times: seconds after the hit, one column each; top row the present look, bottom row the new one. gap studs between columns, far the camera
-- looks: a list of settings, one per column; then both rows are new and the top row shows the first half of times, the bottom row the second
function _G.ZStrip(clock, times, gap, far, slow, back, looks)
	if workspace:FindFirstChild("TESTING_ZFire") then _G.ZEnd() end
	local P, L, cam = _G.InkP, game.Lighting, workspace.CurrentCamera
	P.src = { InkFire = _G.ZSource() }
	slow = slow or 5
	P.slow = slow
	local V = P.load()
	P.setSlow(slow)
	local box = Instance.new("Folder")
	box.Name = "TESTING_ZFire"
	box:SetAttribute("Clock", L.ClockTime) box:SetAttribute("Fov", cam.FieldOfView) box:SetAttribute("Cf", cam.CFrame)
	box.Parent = workspace
	game.StarterGui.ShowDevelopmentGui = false
	L.ClockTime = clock
	local O = V3(0, 3000, 0)
	cam.FieldOfView, cam.CFrame = 30, CFrame.lookAt(O + V3(0, 2, far), O)
	local wall = Instance.new("Part")
	wall.Anchored, wall.Size, wall.Position, wall.Color, wall.Material, wall.Parent = true, V3(400, 260, 1), O + V3(0, 0, -30), back or Color3.fromRGB(104, 112, 120), Enum.Material.SmoothPlastic, box
	local jobs, n = {}, looks and #looks or #times
	if looks then local all = times times = {} for k in looks do times[k] = 0 end times.at = all end
	for r = 0, 1 do
		for k = 1, n do
			local h = looks and times.at[r + 1] or times[k]
			local new = looks and looks[k] or r == 1
			local at = O + V3((k - (n + 1) / 2) * gap, (r == 0 and 1 or -1) * gap * 0.47, 0)
			local id = r .. "-" .. k
			table.insert(jobs, { t = h + 0.3, f = function() _G.ZNEW = new V.fly({ jutsu = "Fire_Ember", id = id, from = at - V3(48 * 0.3, 0, 0), dir = V3(1, 0, 0), speed = 48, range = 100, size = 4.2 }) end })
			table.insert(jobs, { t = h, f = function() _G.ZNEW = new V["end"]({ id = id, at = at, hit = true }) end })
		end
	end
	table.sort(jobs, function(a, b) return a.t > b.t end)
	local T = jobs[1].t + 0.1
	local t0 = P.clock()
	for _, j in jobs do
		while P.clock() - t0 < T - j.t do task.wait() end
		j.f()
	end
	while P.clock() - t0 < T do task.wait() end
	P.setSlow(1e9)
	local c = 0
	for _, e in workspace.KuraiInkFX:GetDescendants() do if e:IsA("ParticleEmitter") then e.TimeScale = 0 c += 1 end end
	return c
end
-- film: two balls at once, left the present look, right the new one, 6x slow. Returns start times in ms; run tools/film.ps1 meanwhile
function _G.ZFilm(clocks)
	if workspace:FindFirstChild("TESTING_ZFire") then _G.ZEnd() end
	local P, L, cam, S = _G.InkP, game.Lighting, workspace.CurrentCamera, 6
	P.src = { InkFire = _G.ZSource() }
	P.slow = S
	local V = P.load()
	P.setSlow(S)
	local pic = {}
	for k, id in V.FX.Sheet do if k:sub(1, 2) == "f9" or k:sub(1, 3) == "f10" or k:sub(1, 1) == "z" then local d = Instance.new("Decal") d.Texture = id table.insert(pic, d) end end
	game:GetService("ContentProvider"):PreloadAsync(pic)
	local box = Instance.new("Folder")
	box.Name = "TESTING_ZFire"
	box:SetAttribute("Clock", L.ClockTime) box:SetAttribute("Fov", cam.FieldOfView) box:SetAttribute("Cf", cam.CFrame)
	box.Parent = workspace
	game.StarterGui.ShowDevelopmentGui = false
	local O, out = V3(0, 3000, 0), {}
	P.floor(Enum.Material.Slate, Color3.fromRGB(84, 84, 92), O):PivotTo(CFrame.new(O + V3(0, 3, 30)))
	cam.FieldOfView, cam.CFrame = 60, CFrame.lookAt(O + V3(0, 6.5, -5), O + V3(0, 5.5, -26))
	for i, clock in clocks do
		L.ClockTime = clock
		task.wait(1)
		table.insert(out, DateTime.now().UnixTimestampMillis)
		for k, x in { -10, 10 } do _G.ZNEW = k == 2 V.fly({ jutsu = "Fire_Ember", id = i .. "f" .. k, from = O + V3(x, 3.6, 4), dir = V3(0, 0, -1), speed = 48, range = 100, size = 4.2 }) end
		P.wait(30 / 48)
		for k, x in { -10, 10 } do _G.ZNEW = k == 2 V["end"]({ id = i .. "f" .. k, at = O + V3(x, 3.6, -26), hit = true }) end
		P.wait(2.3)
	end
	table.insert(out, DateTime.now().UnixTimestampMillis)
	_G.ZEnd()
	return table.concat(out, " ")
end
return "ready"