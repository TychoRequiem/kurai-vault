-- FILM RIG, one paste (CLIENT of a running test, through execute_luau). Put together from rig-steps.luau after filming; the parts are the ones that filmed batch 1, this joined file itself has not been run yet.
-- Studio in the background draws about 10 pictures a second. So the rig does not follow the real clock: every second drawn picture moves the world exactly 1/30 s (camera, people, cloth, effects).
-- Then: R.B.name = { shot } ; R.arm("name") ; video_capture start ; R.go("next name") ; video_capture stop ; python many.py name ...    A take is at most 30 real seconds = 132 film frames; longer: R.arm(name, 125) films the rest.
-- shot = { p = {camera points}, l = {look points}, fov, dur, look = name in R.looks, clock or sun = direction to the sun, glow = 0..1 or function(t), day = second of the village day (people; 700 and 525 = busy street),
--   exp, only = true hides the ordinary people, cast = {{ id of KuraiNPC.Live.Looks, path = {points}, speed, yaw, act }}, arms = { limb = function(t) CFrame from the chest }, ninja = true, bob = {steps a second, height, roll},
--   rate = speed of the effect clock, events = {{ second on the effect clock, function }}, each = function(t) }
local lp, L, CS, Run = game.Players.LocalPlayer, game.Lighting, game:GetService("CollectionService"), game:GetService("RunService")
local V, C = Vector3.new, Color3.fromRGB
local R = { B = {}, hold = 2, sub = 0, frames = 0, done = true, glows = {}, cloth = {} }
_G.Rig = R
pcall(function() game:GetService("StarterGui"):SetCoreGuiEnabled(Enum.CoreGuiType.All, false) end)
pcall(function() game:GetService("StarterGui"):SetCore("TopbarEnabled", false) end)
for _, n in { "KuraiNPCClient", "KuraiVillageLife" } do local s = lp.PlayerScripts:FindFirstChild(n) if s then s.Enabled = false end end
task.wait(0.3)
for _, f in workspace:GetChildren() do if f.Name == "KuraiPeople" then f:Destroy() end end

---------------------------------------------------------------- people: the game's own modules, stepped by the film clock
local K = game.ReplicatedStorage.KuraiNPC
local Routine, Config = require(K.Routine), require(K.Config)
local Crowd = require(lp.PlayerScripts.KuraiNPCClient.Crowd)
local folder = Instance.new("Folder") folder.Name = "KuraiPeople" folder.Parent = workspace
local stage = Instance.new("Folder") stage.Name = "FilmCast" stage.Parent = workspace
R.crowd = Crowd.new(Routine, Config, Routine.Load(K.Live.Public.Value), K.Live, folder)
for _, p in CS:GetTagged("KuraiSway") do if p:IsA("BasePart") then table.insert(R.cloth, { p, p.CFrame, math.random() * 6.28, p:GetAttribute("Sway") or 4 }) end end
local At = { Day = 1e6 }
function At.At(_, person, t, out)
	local c, P = person.C, person.C.path
	local d = math.max(0, t - 1000 - (c.start or 0)) * (c.speed or 7)
	out.Act, out.Time, out.Inside, out.Place = c.act or "walk", t - 1000, false, nil
	if #P == 1 then out.Pos, out.Yaw, out.Walking, out.Dist, out.Act = P[1], c.yaw or 0, false, 0, c.stand or "stand" return out end
	local n, far = 1, 0
	while n < #P - 1 and d > far + (P[n + 1] - P[n]).Magnitude do far += (P[n + 1] - P[n]).Magnitude n += 1 end
	local a, b = P[n], P[n + 1]
	local u = math.min(1, (d - far) / (b - a).Magnitude)
	out.Pos, out.Yaw, out.Dist = a:Lerp(b, u), math.atan2(a.X - b.X, a.Z - b.Z), d
	out.Walking = u < 1 and t - 1000 >= (c.start or 0)
	if not out.Walking then out.Act = c.stand or "stand" if u >= 1 and c.yaw then out.Yaw = c.yaw end end
	return out
end
local many = setmetatable({ MaxShown = 60, MaxClose = 60 }, { __index = Config })
function R.ground(x, z, y)
	local rp = RaycastParams.new()
	rp.FilterDescendantsInstances, rp.RespectCanCollide = { stage, lp.Character }, true
	local h = workspace:Raycast(V(x, (y or 304) + 4, z), V(0, -40, 0), rp)
	return h and h.Position or V(x, y or 300, z)
end
-- limb of an actor somewhere else than the walk puts it: rel = { limb = CFrame from the chest }
function R.pose(who, rel, chest)
	chest = chest or who.Limbs.Torso
	for _, list in { who.Pieces, who.Small } do for _, pc in list do local r = rel[pc.Limb] if r then pc.Part.CFrame = chest * r * pc.Off pc.At = nil end end end
end

---------------------------------------------------------------- strip with the number of the film frame (cut off by grab.py)
local gui = Instance.new("ScreenGui") gui.Name, gui.IgnoreGuiInset, gui.DisplayOrder, gui.ResetOnSpawn = "FilmStrip", true, 99999, false gui.Parent = lp.PlayerGui
local bar = Instance.new("Frame") bar.BackgroundColor3, bar.BorderSizePixel, bar.Position, bar.Size = Color3.new(), 0, UDim2.new(0, 0, 1, -20), UDim2.new(1, 0, 0, 20) bar.Parent = gui
local bits = {}
for i = 0, 14 do local f = Instance.new("Frame") f.BorderSizePixel, f.Position, f.Size, f.BackgroundColor3 = 0, UDim2.fromOffset(i * 24 + 4, 2), UDim2.fromOffset(16, 16), Color3.new() f.Parent = bar bits[i] = f end
local function strip(q)
	local par = 0
	for i = 0, 13 do local b = bit32.extract(q, i) par += b bits[i].BackgroundColor3 = b == 1 and Color3.new(1, 1, 1) or Color3.new() end
	bits[14].BackgroundColor3 = (q > 0 and par % 2 == 0) and Color3.new(1, 1, 1) or Color3.new()
end

---------------------------------------------------------------- light
local lat0, A = 41.733, L.Atmosphere
local grid = {}
for lat = -85, 85, 5 do L.GeographicLatitude = lat for c = 5.5, 18.5, 0.125 do L.ClockTime = c table.insert(grid, { lat, c, L:GetSunDirection() }) end end
local function sunfor(d) local b, bd for _, g in grid do local x = g[3]:Dot(d.Unit) if not bd or x > bd then b, bd = g, x end end return b[2], b[1] end
local cc = Instance.new("ColorCorrectionEffect") cc.Name = "FilmCC" cc.Parent = L
local rays = Instance.new("SunRaysEffect") rays.Name, rays.Intensity, rays.Spread = "FilmRays", 0, 0.8 rays.Parent = L
R.looks = {
	dawn = { d = .3, h = 1.25, g = .6, c = C(255, 214, 176), dec = C(196, 120, 90), exp = .55, amb = C(104, 104, 130), out = C(134, 128, 142), br = 3.2, rays = .18, tint = C(255, 244, 230), con = .12, sat = .02 }, -- sun V(.5, .45, -1)
	gold = { d = .3, h = 1.8, g = 1, c = C(238, 204, 176), dec = C(160, 112, 96), exp = .5, amb = C(104, 96, 120), out = C(140, 122, 134), br = 3.6, rays = .22, tint = C(255, 238, 220), con = .15, sat = .04 }, -- sun V(-1, .5, .35)
	clear = { d = .2, h = .5, g = .2, c = C(214, 220, 232), dec = C(150, 130, 130), exp = .5, amb = C(110, 106, 126), out = C(140, 132, 142), br = 3.2, rays = .12, tint = C(255, 244, 232), con = .12, sat = .02 }, -- sun V(1, .6, .2)
	blue = { d = .32, h = 1.6, g = 0, c = C(84, 112, 176), dec = C(50, 62, 120), exp = .5, amb = C(72, 80, 124), out = C(82, 94, 146), br = 1.6, rays = 0, tint = C(252, 248, 250), con = .12, sat = -.02 }, -- night: clock 20.5, glow 1
	blue2 = { d = .32, h = 1.6, g = 0, c = C(84, 112, 176), dec = C(50, 62, 120), exp = .75, amb = C(104, 112, 164), out = C(116, 128, 184), br = 1.6, rays = 0, tint = C(252, 248, 250), con = .12, sat = -.02 }, -- night with more fill, for fights and jutsu
	dark = { d = .26, h = .5, g = 0, c = C(60, 74, 120), dec = C(30, 36, 70), exp = .15, amb = C(44, 48, 80), out = C(50, 56, 92), br = 1, rays = 0, tint = C(246, 246, 255), con = .14, sat = -.04 },
}
local function setlook(s)
	local k = R.looks[s.look]
	A.Density, A.Haze, A.Glare, A.Color, A.Decay = k.d, k.h, k.g, k.c, k.dec
	L.ExposureCompensation, L.Ambient, L.OutdoorAmbient, L.Brightness = s.exp or k.exp, k.amb, k.out, k.br
	rays.Intensity, cc.TintColor, cc.Contrast, cc.Saturation = k.rays, k.tint, k.con, k.sat
	if s.sun then s.clock, s.lat = sunfor(s.sun) end
	L.GeographicLatitude = s.lat or lat0
end
-- the paper lanterns of the street lit: a warm layer over the paper and lamps under it
local glowF = Instance.new("Folder") glowF.Name = "FilmGlow" glowF.Parent = workspace
for _, m in workspace.KuraiRegions.Leaf:GetDescendants() do
	if m:IsA("MeshPart") and m.Name == "lamp" and m.Parent.Name == "lanterns" then
		local h = Instance.new("Highlight") h.Adornee, h.FillColor, h.OutlineTransparency, h.FillTransparency, h.DepthMode = m, C(255, 84, 30), 1, 1, Enum.HighlightDepthMode.Occluded h.Parent = glowF
		local g, long = { h }, math.max(m.Size.X, m.Size.Y, m.Size.Z)
		local ax = m.Size.X == long and m.CFrame.XVector or m.Size.Y == long and m.CFrame.YVector or m.CFrame.ZVector
		for i = -1, 1 do
			local p = Instance.new("Part") p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.Transparency, p.Size, p.Position = true, false, false, false, 1, V(.2, .2, .2), m.Position + ax * long * .33 * i - V(0, 3.2, 0) p.Parent = glowF
			local l = Instance.new("PointLight") l.Color, l.Range, l.Brightness, l.Shadows = C(255, 150, 86), 22, 0, false l.Parent = p
			table.insert(g, l)
		end
		table.insert(R.glows, g)
	elseif m:IsA("MeshPart") and m.Name == "AtlasBG" and m.Parent.Name == "p_lantern" then
		local a = Instance.new("Attachment") a.Position = V(0, -1.5, 0) a.Parent = m
		local l = Instance.new("PointLight") l.Color, l.Range, l.Brightness = C(255, 190, 120), 14, 0 l.Parent = a
		table.insert(R.glows, { false, l })
	end
end
function R.glow(k) for _, g in R.glows do if g[1] then g[1].FillTransparency, g[1].Enabled = 1 - .45 * k, k > 0 end for i = 2, #g do g[i].Brightness = k * (g[1] and .72 or .7) end end end

---------------------------------------------------------------- the effects of the jutsu (unchanged) on the film clock
local P = { v = 0, slow = 5.83 } _G.InkP = P
P.clock = function() return P.v end
P.dt = function() return P.run and P.rate / 60 or 0 end
P.delay = function(t, f, ...) local a, s = table.pack(...), P.v return task.spawn(function() while P.v - s < (t or 0) do task.wait() end f(table.unpack(a, 1, a.n)) end) end
P.wait = function(t) local s = P.v repeat task.wait() until P.v - s >= (t or 0) end
P.debris = { AddItem = function(_, i, t) P.delay(t or 1, function() i:Destroy() end) end }
P.info = function(t, ...) return TweenInfo.new(t * P.slow, ...) end
function R.effects()
	local function patch(s)
		s = s:gsub("os%.clock%(%)", "_G.InkP.clock()"):gsub("task%.wait%(", "_G.InkP.wait("):gsub("task%.delay%(", "_G.InkP.delay("):gsub('game:GetService%("Debris"%)', "_G.InkP.debris")
		s = s:gsub("TweenInfo%.new%(", "_G.InkP.info("):gsub("local function step%(dt%)", "local function step(dt)\n\tdt = _G.InkP.dt()"):gsub("cam%.CFrame %*=", "local _ = cam.CFrame *")
		return s
	end
	local box = Instance.new("Folder") box.Name = "TESTING_InkPreview"
	for _, m in game.ReplicatedStorage.Kurai:GetChildren() do if m:IsA("ModuleScript") and m.Name:sub(1, 3) == "Ink" and #m.Source > 0 then local x = Instance.new("ModuleScript") x.Name, x.Source = m.Name, patch(m.Source) x.Parent = box end end
	game.ReplicatedStorage.Kurai.InkParts:Clone().Parent = box
	box.Parent = workspace
	local X = require(box.InkView) X.FX.load() X.FX.sound, X.FX.shake = function() end, function() end
	workspace.KuraiInkFX.DescendantAdded:Connect(function(d) if d:IsA("ParticleEmitter") then d.TimeScale = 1 / P.slow end end)
	local pic = {} for _, id in X.FX.Sheet do if type(id) == "string" then local d = Instance.new("Decal") d.Texture = id table.insert(pic, d) end end
	game:GetService("ContentProvider"):PreloadAsync(pic)
	R.X = X return X -- X.charge, X.fly, X["end"], X.strike, X.rise: see B.U, V, W, X in rig-steps.luau
end
function R.clean() for _, p in workspace.KuraiInkFX:GetDescendants() do if p:IsA("BasePart") and p.Position.Y > 200 then p.CFrame = CFrame.new(0, -5000, 0) end end end

---------------------------------------------------------------- drawing one film frame
local function cr(p, k)
	local n = #p if n == 1 then return p[1] end
	local x = math.clamp(k, 0, 1) * (n - 1) local i = math.min(math.floor(x), n - 2) local u = x - i
	local b, c = p[i + 1], p[i + 2] local a, d = p[i] or b * 2 - c, p[i + 3] or c * 2 - b
	return 0.5 * (b * 2 + (c - a) * u + (a * 2 - b * 5 + c * 4 - d) * u * u + (b * 3 - a - c * 3 + d) * u * u * u)
end
local function A3(x, y, z, a, b, c) return CFrame.new(x, y, z) * CFrame.Angles(math.rad(a), math.rad(b or 0), math.rad(c or 0)) end
R.A3 = A3
function R.draw(s, q)
	local cam, t = workspace.CurrentCamera, q / 30
	if R.now ~= s then
		R.now = s setlook(s) R.glow(type(s.glow) == "number" and s.glow or 0)
		if R.cast then R.cast:Destroy() R.cast = nil end
		if s.cast then local ppl = {} for i, c in s.cast do ppl[i] = { Id = c[1], C = c } end R.cast = Crowd.new(At, many, { People = ppl }, K.Live, stage) for _ = 1, 30 do R.cast:Step(1000, s.p[1], nil, .05) end end
	end
	L.ClockTime = s.clock
	local k = math.clamp(t / s.dur, 0, 1)
	local cf = CFrame.lookAt(cr(s.p, k), cr(s.l, k))
	if s.bob then local w = t * s.bob[1] * math.pi cf *= CFrame.new(math.sin(w) * s.bob[2] * .5, -math.abs(math.cos(w)) * s.bob[2], 0) * CFrame.Angles(0, 0, math.rad(s.bob[3] * math.sin(w))) end
	cam.CameraType, cam.CFrame, cam.FieldOfView = Enum.CameraType.Scriptable, cf, s.fov or 45
	R.crowd:Step(((s.day or 700) + t) % 1500, cf.Position, nil, 1 / 30)
	if s.only then for _, w in R.crowd.People do if w.Shown then R.crowd:Show(w, false) end end end
	if R.cast then
		R.cast:Step(1000 + t, cf.Position, nil, 1 / 30)
		for i, w in R.cast.People do if w.Limbs and w.Limbs.Torso then
			if s.arms and i == 1 then local rel = {} for limb, f in s.arms do rel[limb] = f(t) end R.pose(w, rel) end
			if s.ninja then R.pose(w, { Torso = CFrame.new(), Head = A3(0, 1.5, .1, 18), ["Right Arm"] = A3(1.45, .25, 1.05, -74, 0, 8), ["Left Arm"] = A3(-1.45, .25, 1.05, -74, 0, -8) }, w.Limbs.Torso * CFrame.new(0, -1, 0) * CFrame.Angles(math.rad(-24), 0, 0) * CFrame.new(0, 1, 0)) end
		end end
	end
	local parts, frames = {}, {}
	for _, e in R.cloth do local part, rest = e[1], e[2] if part.Parent and (rest.Position - cf.Position).Magnitude < 130 then
		local h, gust = part.Size.Y / 2, .6 + .4 * math.sin(t * .37 + rest.X * .02)
		table.insert(parts, part) table.insert(frames, rest * CFrame.new(0, h, 0) * CFrame.Angles(math.rad(e[4]) * gust * math.sin(t * 1.5 + e[3]), 0, math.rad(e[4] * .4) * gust * math.sin(t * 2.3 + e[3] * 2)) * CFrame.new(0, -h, 0))
	end end
	if #parts > 0 then workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged) end
	if type(s.glow) == "function" then s.glow(t) end
	if s.each then s.each(t) end
end

---------------------------------------------------------------- every drawn picture
R.conn = Run.PreRender:Connect(function()
	R.frames += 1
	for _, x in lp.PlayerGui:GetChildren() do if x:IsA("LayerCollector") and x ~= gui and x.Enabled then x.Enabled = false end end
	if R.frames % 5 == 0 then
		for _, x in workspace.CurrentCamera:GetChildren() do if x.Name == "Wind" then x:Destroy() end end
		if lp.Character then for _, x in lp.Character:GetDescendants() do if x:IsA("BasePart") or x:IsA("Decal") then x.LocalTransparencyModifier = 1 elseif x:IsA("BillboardGui") or x:IsA("ParticleEmitter") then x.Enabled = false end end end
	end
	if R.slides then -- contact sheet: R.slides = {{ shot = , k = 0..1 }, ...}
		local i = math.floor(R.sub / R.per) + 1
		if i > #R.slides then R.slides, R.done = nil, true strip(0) return end
		local e, f = R.slides[i], R.sub % R.per R.sub += 1
		R.draw(e.shot, math.max(0, math.floor(e.k * e.shot.dur * 30) - R.per + f)) strip(f >= R.per - 3 and i or 0) return
	end
	local s = R.shot
	P.run = s ~= nil and not R.done and R.q >= 0
	if P.run then P.rate = s.rate or 1 P.v += P.rate / 60 for _, e in s.events or {} do if not e.done and P.v >= e[1] then e.done = true task.spawn(e[2]) end end end
	if not s then return end
	R.sub += 1 if R.sub % R.hold ~= 0 then return end
	R.q += 1
	if R.q <= math.floor(s.dur * 30) then R.draw(s, R.q - 1) strip(R.q) else strip(0) R.done = true end
end)
-- all shots in names, begin and end, at most 21 pictures a recording
function R.preview(names) local a = {} for _, n in names do table.insert(a, { shot = R.B[n], k = .03 }) table.insert(a, { shot = R.B[n], k = 1 }) end R.shot, R.per, R.sub, R.done, R.slides = nil, 14, 0, false, a while not R.done do task.wait() end task.wait(.4) end
function R.arm(n, from)
	local s = R.B[n] local far = R.last ~= s.look R.last, R.now, R.shot, R.armed, R.from = s.look, nil, nil, s, from or 0
	for _ = 1, far and 130 or 60 do task.wait() R.draw(s, R.from) end -- the light of the sky needs a moment to settle after another look
end
function R.go(next, from)
	local s = R.armed P.v = 0 for _, e in s.events or {} do e.done = nil end
	local last = math.min(math.floor(s.dur * 30), R.from + 132)
	R.sub, R.done, R.q, R.shot = 0, false, R.from, s
	while R.q <= last and not R.done do task.wait() end
	R.shot = nil strip(0) task.wait(.3)
	if next then R.arm(next, from) end
	return "filmed to frame " .. last
end
return "rig ready"
