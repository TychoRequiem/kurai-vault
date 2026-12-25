-- ZonitoVisuals: old and new small particles of every new jutsu, frozen at the same moments (Edit, main). Needs preview.luau (_G.InkP). Installs nothing.
-- Since the install main holds the new look: to compare again set _G.POldFX = the Source of ServerStorage.KuraiCombatOld.InkFX_zonito_2026-12-25 and _G.PNew = { InkFX = main's InkFX.Source }.
-- _G.PNew = { InkFX = source, ... } the new versions. Top row (high) shows the pictures of now, bottom row the new ones: FX.dust and FX.flecks look at the height they stand at.
local V3 = Vector3.new
local SPLIT = 3011
local function swap(s, a, b)
	local i, j = s:find(a, 1, true)
	assert(i and not s:find(a, j + 1, true), "anchor: " .. a:sub(1, 60))
	return s:sub(1, i - 1) .. b .. s:sub(j + 1)
end
-- one InkFX that holds both looks. _G.POldFX: the source from before the install, once the new one is in main
function _G.PSource()
	local now, new = _G.POldFX or game.ReplicatedStorage.Kurai.InkFX.Source, _G.PNew.InkFX
	local a = now:find("local SHEET = {", 1, true)
	local _, b = now:find("\n}\n", a, true)
	local c = now:find("function FX.dust", 1, true)
	local _, d = now:find("\n\te.Parent = parent\n\treturn e\nend\n", now:find("function FX.flecks", 1, true), true)
	local e = now:find("local FLECK = ", 1, true)
	local both = now:sub(c, d)
	both = both:gsub("function FX%.dust", "function oldDust"):gsub("function FX%.flecks", "function oldFlecks")
	-- pictures that other files add to the list later are found in the new list
	both = both:gsub("SHEET%[kind%]", "(OLD[kind] or SHEET[kind])"):gsub("SHEET%.fleck", "OLD.fleck")
	local s = swap(new, "\nreturn FX\n", "\ndo\nlocal oldDust, oldFlecks\n" .. now:sub(a, b):gsub("local SHEET", "local OLD") .. 'OLD.rockDust = "rbxassetid://131419220865023"\n' .. both .. [[

	local nd, nf = FX.dust, FX.flecks
	local function high(p) return (p:IsA("Attachment") and p.WorldPosition or p.Position).Y > ]] .. SPLIT .. [[ end
	FX.dust = function(p, k, o) return (high(p) and oldDust or nd)(p, k, o) end
	FX.flecks = function(p, o) return (high(p) and oldFlecks or nf)(p, o) end
end
return FX
]])
	assert(e)
	assert(loadstring(s))
	return s
end
function _G.PEnd()
	local b = workspace:FindFirstChild("TESTING_ZDust")
	if b then
		local L, cam = game.Lighting, workspace.CurrentCamera
		L.ClockTime, cam.FieldOfView, cam.CFrame = b:GetAttribute("Clock"), b:GetAttribute("Fov"), b:GetAttribute("Cf")
		b:Destroy()
	end
	if _G.InkP then
		_G.InkP.gen = (_G.InkP.gen or 0) + 1
		_G.InkP.clear()
		_G.InkP.src = nil
	end
	game.StarterGui.ShowDevelopmentGui = true
end
-- cast(V, at, id) starts one cast at a place. times: seconds after the cast, one column each
-- o: gap (studs between columns), clock, far, up, front, mat, color, wall, slow
function _G.PStrip(cast, times, o)
	if workspace:FindFirstChild("TESTING_ZDust") then _G.PEnd() end
	local P, L, cam = _G.InkP, game.Lighting, workspace.CurrentCamera
	P.gen = (P.gen or 0) + 1
	-- waits run on the slowed clock, so a frozen picture stays frozen
	function P.wait(t)
		local g, till = P.gen, P.clock() + (t or 0)
		repeat
			task.wait()
			if g ~= P.gen then coroutine.yield() end
		until P.clock() >= till
	end
	function P.delay(t, f, ...)
		local a = { ... }
		return task.spawn(function()
			P.wait(t)
			f(unpack(a))
		end)
	end
	P.src = {}
	for n, s in _G.PNew do P.src[n] = s end
	P.src.InkFX = _G.PSource()
	local V = P.load()
	P.setSlow(o.slow or 4)
	local box = Instance.new("Folder")
	box.Name = "TESTING_ZDust"
	box:SetAttribute("Clock", L.ClockTime) box:SetAttribute("Fov", cam.FieldOfView) box:SetAttribute("Cf", cam.CFrame)
	box.Parent = workspace
	game.StarterGui.ShowDevelopmentGui = false
	L.ClockTime = o.clock or 8.3
	local n, gap = #times, o.gap
	local O = V3(0, 3000, 0)
	local wide = n * gap
	local rise, back = math.max(wide * 0.27, 13), wide * 0.34
	local function block(size, at, mat, color)
		local p = Instance.new("Part")
		p.CastShadow, p.Anchored, p.Size, p.Position, p.Material, p.Color, p.Parent = false, true, size, at, mat, color, box
	end
	local mat, color = o.mat or Enum.Material.Ground, o.color or Color3.fromRGB(118, 98, 76)
	for r = 0, 1 do block(V3(wide * 1.6, 14, back), O + V3(0, r * rise - 7, -r * back), mat, color) end
	block(V3(wide * 3, wide * 3, 1), O + V3(0, 0, -back * 1.55), Enum.Material.SmoothPlastic, o.wall or Color3.fromRGB(104, 112, 120))
	cam.FieldOfView = 24
	local far = wide * 0.5625 / 2 / math.tan(math.rad(12)) * (o.far or 1.04)
	local mid = O + V3(0, rise * (o.mid or 0.62), -back * 0.5)
	cam.CFrame = CFrame.lookAt(mid + CFrame.Angles(-math.rad(o.up or 14), 0, 0) * V3(0, 0, far), mid)
	-- both rows from the same side and distance: _G.PLook(1) the pictures of now, _G.PLook(0) the new ones. high: studs above the floor to look at, part: 1 = all columns
	function _G.PLook(r, high, part, x)
		local see = O + V3(x or 0, r * rise + (high or gap * 0.18), -r * back + (o.front or 0))
		cam.FieldOfView = 24
		cam.CFrame = CFrame.lookAt(see + CFrame.Angles(-math.rad(o.up or 14), 0, 0) * V3(0, 0, wide * (part or 1) * 0.5625 / 2 / math.tan(math.rad(12))), see)
		return "row " .. r
	end
	local jobs = {}
	for r = 0, 1 do
		for k = 1, n do
			local at = O + V3((k - (n + 1) / 2) * gap, r * rise, -r * back + (o.front or 0))
			local id, t = r .. "-" .. k, times[k]
			table.insert(jobs, { t = t, f = function() cast(V, at, id) end })
		end
	end
	table.sort(jobs, function(a, b) return a.t > b.t end)
	local T, t0 = jobs[1].t + 0.1, P.clock()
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
local X = V3(1, 0, 0)
local function wall(V, at, id) V.rise({ id = id, at = CFrame.new(at), from = at + V3(0, 3, 9), width = 18, wait = 0.5, time = 60 }) end
_G.PCast = {
	wall = wall,
	chip = function(V, at, id) wall(V, at, id) _G.InkP.delay(2.2, V.chip, { id = id, at = at + V3(0, 5, 4) }) end,
	fall = function(V, at, id) wall(V, at, id) _G.InkP.delay(2.2, V.fall, { id = id }) end,
	thorns = function(V, at, id) V.fly({ jutsu = "Earth_Thorns", id = id, from = at - X * 11, dir = X, speed = 45, range = 22, width = 6, height = 5.2 }) end,
}
local function thrown(jutsu, speed, size, y)
	return function(V, at, id)
		V.fly({ jutsu = jutsu, id = id, from = at + V3(-speed * 0.3, y or 3.4, 0), dir = X, speed = speed, range = 100, size = size })
		_G.InkP.delay(0.3, V["end"], { id = id, at = at + V3(0, y or 3.4, 0), hit = true })
	end
end
_G.PCast.stone = thrown("Earth_Stone", 56, 3.6)
_G.PCast.spike = thrown("Earth_Spike", 44, 3)
_G.PCast.drop = thrown("Water_Drop", 48, 4.2)
_G.PCast.coil = thrown("Wind_Coil", 58, 3.8)
_G.PCast.jet = function(V, at, id)
	V.fly({ jutsu = "Water_Jet", id = id, from = at + V3(-14, 3.4, 0), dir = X, speed = 70, range = 32, size = 2.2 })
	_G.InkP.delay(0.2, V["end"], { id = id, at = at + V3(0, 3.4, 0), hit = true })
end
-- the wave comes at the camera, a little from the side
_G.PCast.tide = function(V, at, id)
	local dir = V3(0.5, 0, 0.85).Unit
	V.fly({ jutsu = "Water_Tide", id = id, from = at - dir * 13, dir = dir, speed = 34, range = 48, width = 16, height = 9 })
	_G.InkP.delay(0.42, V["end"], { id = id, at = at })
end
_G.PCast.tongue = function(V, at, id) V.fly({ jutsu = "Fire_Tongue", id = id, from = at + V3(-9, 3.4, 0), dir = X, speed = 30, range = 17, size = 4 }) end
_G.PCast.gust = thrown("Wind_Gust", 78, 10)
return "ready"
