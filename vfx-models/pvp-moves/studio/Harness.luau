-- KuraiPvpMoves 2026-12-24 (Helper P): test yard for the PvP moves, in the editor, no playtest. May be deleted.
-- Everything is a function of one test clock that can run slower than the real one (S.slow), in fixed steps of 1/120 s, so a slow film shows exactly the same test.
-- The dummy moves on its own (still / side / away) and knows nothing of the move; the move only sees where the dummy is and how fast it goes. Hit = Workspace:GetPartBoundsInBox on the dummy's real parts.
local H = {}
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
H.O = V3(3000, 800, 3000)
H.RUN, H.DASH = 41, 70
H.Loc = "rbxasset://n2r/pvp/"
local OLD = game.ServerStorage.KuraiCombatOld
local Rig = game.ServerScriptService.PlayerInteraction.KuraiCreator.Rig
local STEP = 1 / 120

---------------------------------------------------------------- small tools
function H.ss(a, b, x) x = math.clamp((x - a) / (b - a), 0, 1) return x * x * (3 - 2 * x) end
function H.out(x, p) return 1 - (1 - math.clamp(x, 0, 1)) ^ (p or 3) end
function H.flat(v) return V3(v.X, 0, v.Z) end
function H.unit(v) return v.Magnitude > 1e-4 and v.Unit or V3(0, 0, -1) end
-- turns a flat direction towards another one by part k of the angle between them
function H.turn(a, b, k)
	local x = math.atan2(a.X * b.Z - a.Z * b.X, a:Dot(b)) * k
	return V3(a.X * math.cos(x) - a.Z * math.sin(x), 0, a.X * math.sin(x) + a.Z * math.cos(x)).Unit
end
-- the one blue of all lightning (owner, 25 December: "i think i want lightning to be blue"), as seen on screen; the same as the game's own, see vault-inbox/2026-12-25-helper-blue-lightning. Keep LightEmission 0: above that blue fades against the sky
H.BLUE = { core = Color3.fromRGB(226, 241, 255), body = Color3.fromRGB(20, 88, 255), edge = Color3.fromRGB(8, 38, 190), light = Color3.fromRGB(110, 165, 255) }
function H.folder()
	local f = workspace:FindFirstChild("KuraiPvpTest") or Instance.new("Folder")
	f.Name, f.Parent = "KuraiPvpTest", workspace
	return f
end
function H.part(size, cf, col, mat)
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.Size, p.CFrame, p.Color, p.Material, p.Parent = true, false, false, false, size, cf, col, mat or Enum.Material.SmoothPlastic, H.fx or H.folder()
	return p
end
local meshes = {}
-- a mesh from Studio's content folder (not uploaded); about = { mid, size }
function H.mesh(folder, name, about, mat, col)
	local key = folder .. "/" .. name
	if not meshes[key] then meshes[key] = game:GetService("AssetService"):CreateMeshPartAsync(Content.fromUri(H.Loc .. key .. ".mesh")) end
	local p = meshes[key]:Clone()
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch = true, false, false, false
	p.Size, p.Material, p.Color, p.CFrame, p.Parent = V3(table.unpack(about.size)), mat, col, CF(0, -5000, 0), H.fx
	return p, V3(table.unpack(about.mid))
end

---------------------------------------------------------------- figures
local JOINT = { Torso = { "HumanoidRootPart", "RootJoint" }, Head = { "Torso", "Neck" }, ["Right Arm"] = { "Torso", "Right Shoulder" }, ["Left Arm"] = { "Torso", "Left Shoulder" }, ["Right Leg"] = { "Torso", "Right Hip" }, ["Left Leg"] = { "Torso", "Left Hip" } }
local SHORT = { torso = "Torso", head = "Head", ra = "Right Arm", la = "Left Arm", rl = "Right Leg", ll = "Left Leg" }
local C0, C1 = {}, {}
for part, j in JOINT do local m = Rig[j[1]][j[2]] C0[part], C1[part] = m.C0, m.C1 end
local function put(rig) return { rig = rig, j = (function() local t = {} for part, q in JOINT do t[part] = rig[q[1]][q[2]] end return t end)(), root = rig.HumanoidRootPart, face = rig:FindFirstChild("Fake") and rig.Fake:FindFirstChild("Head"), hair = rig:FindFirstChild("TestHair") } end
function H.caster(look)
	local had = workspace:FindFirstChild("KuraiClothTest")
	H.S = H.S or loadstring(OLD.KuraiClothTool_Stage.Source)()
	local rig = H.S.Make({ Name = "PvpCaster", Look = look, Skin = "tan", Hair = H.Hair or 1, HairColour = "#2b2320" })
	for _, d in rig:GetDescendants() do if d:IsA("BasePart") then d.CastShadow, d.CanQuery = d.Transparency < 1, false end end
	rig.Parent = H.folder()
	if not had then local f = workspace:FindFirstChild("KuraiClothTest") if f and #f:GetChildren() == 0 then f:Destroy() end end
	local f = put(rig)
	if f.hair then f.hairOn = rig.Head.CFrame:ToObjectSpace(f.hair.CFrame) end
	return f
end
-- R6 training dummy: straw and linen, no face
function H.dummy()
	local rig = Rig:Clone()
	rig.Name = "PvpDummy"
	for _, d in rig:GetDescendants() do
		if d:IsA("Decal") then d:Destroy()
		elseif d:IsA("BasePart") then
			d.Anchored, d.CanCollide = d.Name == "HumanoidRootPart" or d.Parent.Name == "Fake", false
			d.Color = (d.Name:find("Arm") or d.Name:find("Leg")) and Color3.fromRGB(196, 160, 104) or Color3.fromRGB(176, 138, 88)
			d.Material, d.MaterialVariant = Enum.Material.Fabric, "KR_Linen"
			d.CanQuery = d.Name ~= "HumanoidRootPart" and d.Parent.Name ~= "Fake"
		end
	end
	rig.HumanoidRootPart.Transparency = 1
	rig.Humanoid.DisplayDistanceType, rig.Humanoid.EvaluateStateMachine = Enum.HumanoidDisplayDistanceType.None, false
	rig.Humanoid.MaxHealth, rig.Humanoid.Health = 100, 100
	rig.Parent = H.folder()
	local f = put(rig)
	-- its health, a thin bar for the test only
	local g = Instance.new("BillboardGui") g.Size, g.StudsOffsetWorldSpace, g.AlwaysOnTop, g.Adornee, g.Parent = UDim2.fromScale(3.2, .22), V3(0, 2.6, 0), true, rig.Head, rig
	local a = Instance.new("Frame") a.Size, a.BackgroundColor3, a.BackgroundTransparency, a.BorderSizePixel, a.Parent = UDim2.fromScale(1, 1), Color3.fromRGB(24, 22, 22), .35, 0, g
	local b = Instance.new("Frame") b.Size, b.BackgroundColor3, b.BorderSizePixel, b.Parent = UDim2.fromScale(1, 1), Color3.fromRGB(196, 62, 50), 0, a
	f.bar = b
	return f
end
function H.clip(name, t, loop)
	local M = H.S.M
	local c = M.Load(name)
	if loop then t %= c.Length else t = math.clamp(t, 0, c.Length) end
	local o = {}
	for part, list in c.Joints do
		if C0[part] then
			local last, r = list[1], nil
			for _, k in list do
				if k[1] >= t then local s = k[1] - last[1] r = s > 0 and last[2]:Lerp(k[2], (t - last[1]) / s) or k[2] break end
				last = k
			end
			o[part] = r or last[2]
		end
	end
	return o
end
-- p.free = true: legs, arms and head are set against the ground instead of against the torso (x = swing along the way you look, y = outward, z = twist round their own length, fourth = the whole limb turned to the left)
-- own key pose, in degrees. limbs { forward, outward, turn }; torso { lean forward, turn left, tilt left, x, y, z(back) }; head like torso
function H.key(p)
	local o = {}
	local q = p.torso or { 0, 0, 0 }
	local back = p.free and (CFrame.Angles(0, rad(q[2] or 0), 0) * CFrame.Angles(-rad(q[1] or 0), 0, 0) * CFrame.Angles(0, 0, rad(q[3] or 0))):Inverse()
	for s, part in SHORT do
		local a = p[s] or { 0, 0, 0 }
		local x, y, z = rad(a[1] or 0), rad(a[2] or 0), rad(a[3] or 0)
		local R, w = C0[part].Rotation, nil
		if s == "torso" or s == "head" then w = CF(a[4] or 0, a[5] or 0, a[6] or 0) * CFrame.Angles(0, y, 0) * CFrame.Angles(-x, 0, 0) * CFrame.Angles(0, 0, z)
		else local side = (s == "ra" or s == "rl") and 1 or -1 w = back and CFrame.Angles(0, rad(a[4] or 0), 0) * CFrame.Angles(x, 0, 0) * CFrame.Angles(0, 0, y * side) * CFrame.Angles(0, z * side, 0) or CFrame.Angles(0, z * side, 0) * CFrame.Angles(x, 0, 0) * CFrame.Angles(0, 0, y * side) end
		if back and s ~= "torso" then w = back * w end
		o[part] = R:Inverse() * w * R
	end
	return o
end
function H.mix(a, b, w)
	if w <= 0 then return a elseif w >= 1 then return b end
	local o = {}
	for part in JOINT do o[part] = (a[part] or CFrame.identity):Lerp(b[part] or CFrame.identity, w) end
	return o
end
local EASE = { lin = function(x) return x end, out = function(x) return 1 - (1 - x) ^ 3 end, ["in"] = function(x) return x * x end, io = function(x) return x * x * (3 - 2 * x) end, snap = function(x) return 1 - (1 - x) ^ 5 end }
-- keys { { time, pose, ease of the way there } }
function H.keys(list, t)
	if t <= list[1][1] then return list[1][2] end
	for i = 2, #list do
		local a, b = list[i - 1], list[i]
		if t < b[1] then return H.mix(a[2], b[2], EASE[b[3] or "io"]((t - a[1]) / (b[1] - a[1]))) end
	end
	return list[#list][2]
end
-- lowest point of the feet under the root for a pose
local function low(T)
	local torso = C0.Torso * (T.Torso or CFrame.identity) * C1.Torso:Inverse()
	local m = 0
	for _, l in { "Right Leg", "Left Leg" } do
		local cf = torso * C0[l] * (T[l] or CFrame.identity) * C1[l]:Inverse()
		for x = -.5, .5 do for z = -.5, .5 do m = math.min(m, (cf * V3(x, -1, z)).Y) end end
	end
	return m
end
-- pos = point on the ground under the figure, dir = where it looks; stand 1 = the lowest foot on the ground, 0 = root 3 studs high; tilt = CFrame round the middle
function H.pose(f, T, pos, dir, stand, tilt)
	for part, m in f.j do m.C0 = C0[part] * (T[part] or CFrame.identity) end
	local y = 3
	if (stand or 0) > 0 then y = 3 + (-low(T) - 3) * stand end
	local at = pos + V3(0, y, 0)
	f.root.CFrame = CFrame.lookAt(at, at + H.unit(H.flat(dir))) * (tilt or CFrame.identity)
	local head = f.rig.Head.CFrame
	if f.face then f.face.CFrame = head end
	if f.hair then f.hair.CFrame = head * f.hairOn end
end

---------------------------------------------------------------- shared landing: whoever is thrown up turns upright on the way down and lands on their feet (owner, 25 December)
-- x = seconds from the touchdown (negative = still falling). From -TURN on this draws the enemy and returns true; before that the move draws its own flight.
-- o: air = pose at the start of the turn, tip = tilt then in degrees (+ on the back, - on the face), y = height of the feet, face = where it looks
H.LAND = { TURN = .36, LAG = .35, UP = .2 } -- LAG: cannot do anything for this long after the touchdown; UP: from the crouch into the fighting stance
local LK = {
	tuck = H.key({ torso = { 20 }, head = { 4 }, rl = { 74, 10 }, ll = { 48, 12 }, ra = { 60, 62 }, la = { 40, 70 } }),
	reach = H.key({ torso = { 8 }, head = { 14 }, rl = { 24, 8 }, ll = { -8, 10 }, ra = { 40, 72 }, la = { 30, 78 } }),
	crouch = H.key({ torso = { 58, 0, 0 }, head = { -28 }, rl = { 128, 14 }, ll = { -4, 12 }, ra = { 60, -4 }, la = { -30, 48 } }),
	rest = H.key({ torso = { 54, 0, 0 }, head = { -34 }, rl = { 122, 14 }, ll = { -4, 12 }, ra = { 57, -4 }, la = { -14, 40 } }),
}
H.guard = H.key({ torso = { 14, 8 }, head = { 4 }, rl = { 34, 8 }, ll = { -14, 10 }, ra = { 112, -14, 34 }, la = { 104, -14, 30 } }) -- blocks
function H.crouch() return LK.crouch, LK.rest end
function H.landing(W, x, o)
	local L, d = H.LAND, W.d
	if x < -L.TURN then return false end
	if x < 0 then
		local T = H.keys({ { -L.TURN, o.air }, { -L.TURN * .5, LK.tuck, "io" }, { -.03, LK.reach, "io" } }, x)
		H.pose(d.fig, T, V3(d.pos.X, H.O.Y + o.y, d.pos.Z), o.face, 0, CFrame.Angles(rad(o.tip * (1 - H.ss(-L.TURN, -.06, x))), 0, 0))
	else
		local T = H.keys({ { 0, LK.reach }, { .08, LK.crouch, "out" }, { L.LAG, LK.rest, "io" }, { L.LAG + L.UP, H.clip("combatidle", W.t, true), "io" } }, x)
		H.pose(d.fig, T, V3(d.pos.X, H.O.Y, d.pos.Z), o.face, math.min(1, x / .04) * (1 - H.ss(L.LAG + L.UP * .5, L.LAG + L.UP, x)))
	end
	return true
end
---------------------------------------------------------------- dust, chips
H.Dust = "rbxassetid://131419220865023"
H.Fleck = "rbxassetid://95510019226843"
function H.host(cf, size)
	local p = H.part(size or Vector3.one, cf, Color3.new())
	p.Transparency = 1
	return p
end
-- o: sheet, life, speed, size, color, spread, drag, pull, a = clear at the start, z, shape
function H.dust(host, o)
	local e = Instance.new("ParticleEmitter")
	e.Texture, e.FlipbookLayout, e.FlipbookMode = o.sheet or H.Dust, Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
	e.Lifetime, e.Speed = NumberRange.new(o.life[1], o.life[2]), NumberRange.new(o.speed[1], o.speed[2])
	local m, s = (o.size[1] + o.size[2]) / 2, (o.size[2] - o.size[1]) / 2
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, m * .55, s * .5), NumberSequenceKeypoint.new(.25, m * .95, s * .9), NumberSequenceKeypoint.new(1, m * 1.25, s) })
	local a = o.a or .12
	e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(.5, a + .15), NumberSequenceKeypoint.new(1, 1) })
	e.Rotation, e.RotSpeed, e.Color = NumberRange.new(-60, 60), NumberRange.new(-20, 20), ColorSequence.new(o.color)
	e.LightInfluence, e.LightEmission, e.Drag, e.Acceleration, e.ZOffset = 1, 0, o.drag or 4, o.pull or V3(0, 2, 0), o.z or 0
	e.SpreadAngle, e.Shape, e.ShapeStyle = o.spread or Vector2.new(40, 40), o.shape or Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
	e.Rate, e.Enabled, e.TimeScale, e.Parent = o.rate or 0, false, 1 / H.slow, host
	return e
end
-- Studio gives a particle at most about 1/20 s per picture, so below 20 pictures a second it ages too slowly on film. Call in draw: runs the clock of all emitters faster by just that much. A move that uses it needs no AGE.
function H.filmClock(W)
	local real = (W.t - (W.clockAt or W.t)) * H.slow
	W.clockAt = W.t
	W.real = W.real and W.real + (math.min(real, .2) - W.real) * .3 or .066
	local s = math.min(1, math.max(1, W.real * 20) / H.slow)
	for _, e in H.fx:GetDescendants() do if e:IsA("ParticleEmitter") then e.TimeScale = s end end
end
function H.chips(host, o)
	local e = Instance.new("ParticleEmitter")
	e.Texture, e.Lifetime, e.Speed = H.Fleck, NumberRange.new(o.life[1], o.life[2]), NumberRange.new(o.speed[1], o.speed[2])
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, o.size, o.size * .4), NumberSequenceKeypoint.new(1, o.size * .4) })
	e.Squash, e.Color, e.LightInfluence, e.LightEmission = NumberSequence.new(.5), ColorSequence.new(o.color), 1, 0
	e.Orientation, e.Drag, e.Acceleration, e.SpreadAngle = Enum.ParticleOrientation.VelocityParallel, 1, V3(0, -70, 0), o.spread or Vector2.new(35, 35)
	e.Rate, e.Enabled, e.TimeScale, e.Parent = 0, false, 1 / H.slow, host
	return e
end
-- a thrown solid piece: place and turn at age t
function H.thrown(p0, v, axis, spin, t, floor, half)
	local g = 80
	local y = p0.Y + v.Y * t - g * t * t / 2
	local land = (v.Y + math.sqrt(v.Y * v.Y + 2 * g * math.max(0, p0.Y - floor - half))) / g
	if t > land then t = land + H.out((t - land) / .25, 2) * .06 y = floor + half end
	return CF(p0.X + v.X * t, y, p0.Z + v.Z * t) * CFrame.fromAxisAngle(axis, spin * math.min(t, land + .03))
end

-- where to send something from `from` at `speed` so that it meets the enemy if they keep going: what a good player's aim does
function H.lead(from, pos, vel, speed)
	local T = 0
	for _ = 1, 30 do T = (H.flat(pos + vel * T - from)).Magnitude / speed end
	return pos + vel * T, T
end
function H.hand(f, left) return f.rig[left and "Left Arm" or "Right Arm"].CFrame * V3(0, -1.05, 0) end
-- two ends that can be moved, with one beam between them. o: texture, w0, w1, color, segments, light
function H.beam(o)
	local host = H.host(CF(H.O), Vector3.one * .2)
	local a, b, x = Instance.new("Attachment"), Instance.new("Attachment"), Instance.new("Beam")
	a.Parent, b.Parent = host, host
	x.Attachment0, x.Attachment1, x.FaceCamera, x.Segments, x.Width0, x.Width1 = a, b, true, o.segments or 1, o.w0 or .1, o.w1 or o.w0 or .1
	x.Color, x.LightInfluence, x.LightEmission, x.Brightness, x.ZOffset = ColorSequence.new(o.color or Color3.new(1, 1, 1)), o.lit or 1, o.light or 0, o.bright or 1, o.z or 0
	if o.texture then x.Texture, x.TextureMode, x.TextureLength, x.TextureSpeed = o.texture, Enum.TextureMode.Stretch, 1, 0 end
	x.Enabled, x.Parent = false, host
	return { a = a, b = b, beam = x, set = function(p, q) a.WorldPosition, b.WorldPosition = p, q end }
end
-- one picture strip of the game's lightning (its colours are in the picture): wide in studs, life in seconds
function H.film(host, sheet, wide, life, o)
	o = o or {}
	local e = H.dust(host, { sheet = sheet, life = { life, life }, speed = { 0, 0 }, size = { wide / 2, wide / 2 }, color = Color3.new(1, 1, 1), spread = Vector2.zero, drag = 0, pull = Vector3.zero, z = o.z or 2, rate = o.rate })
	e.LightInfluence, e.LightEmission, e.Brightness, e.Transparency, e.Size = 0, 0, 1.5, NumberSequence.new(0), NumberSequence.new(wide / 2)
	e.Rotation, e.RotSpeed, e.LockedToPart, e.Orientation = NumberRange.new(o.turn and -180 or 0, o.turn and 180 or 0), NumberRange.new(0), o.locked ~= false, Enum.ParticleOrientation.FacingCameraWorldUp
	if o.turn then e.Orientation = Enum.ParticleOrientation.FacingCamera end
	return e
end

---------------------------------------------------------------- the yard
function H.yard()
	local f = H.folder()
	if f:FindFirstChild("Yard") then return end
	local p = Instance.new("Part")
	p.Name, p.Anchored, p.Size, p.CFrame, p.Material, p.MaterialVariant, p.Color, p.Parent = "Yard", true, V3(1400, 2, 1400), CF(H.O - V3(0, 1, 0)), Enum.Material.Cobblestone, "KR_Cobble", Color3.fromRGB(196, 186, 170), f
	-- a little of the game's own training ground round it, so size and speed can be seen (copies, without scripts)
	local T = workspace.KuraiOldFunctional.TrainingGround
	local function set(src, x, z, turn)
		local m = src:Clone()
		for _, d in m:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("Sound") then d:Destroy() elseif d:IsA("BasePart") then d.Anchored, d.CanQuery = true, false end end
		local cf, size = m:GetBoundingBox()
		m:PivotTo(CF(H.O + V3(x, size.Y / 2, z)) * CFrame.Angles(0, rad(turn or 0), 0) * cf.Rotation * (cf:Inverse() * m:GetPivot()))
		m.Parent = f
	end
	for i = -2, 2 do set(T.LanternStand, i * 34, -92 - 4 * (i % 2), 0) end
	for _, q in { { -52, -40, 80 }, { 56, -30, -75 }, { 60, -62, -90 } } do set(T["Punching Bag"], q[1], q[2], q[3]) end
	for _, q in { { -58, -66, 90 }, { 78, -84, 20 } } do set(T.Obstcle, q[1], q[2], q[3]) end
	set(T["Prop 3"], -30, -84, 0) set(T["Water Barrel"], 40, -72, 0)
end
-- a wooden wall of the game's own training ground, to be thrown against; dist = its front face from the middle of the yard
function H.wall(dist)
	local m = workspace.KuraiOldFunctional.TrainingGround["Prop 3"]:Clone()
	for _, d in m:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("Sound") then d:Destroy() elseif d:IsA("BasePart") then d.Anchored, d.CanQuery = true, true end end
	local cf, size = m:GetBoundingBox()
	m:PivotTo(CF(H.O + V3(0, size.Y / 2, -dist - size.Z / 2)) * cf.Rotation * (cf:Inverse() * m:GetPivot()))
	m.Parent = H.fx
	return m
end
---------------------------------------------------------------- one test. move = module of the move; test = { kind = "still" | "side" | "away", dist, slow, length, press }
-- the dummy's own way of moving, before it is hit
local START = {
	still = function(d) return V3(0, 0, -d), Vector3.zero end,
	left = function(d, press, lead) return V3(H.RUN * (press + lead), 0, -d), V3(-H.RUN, 0, 0) end,
	side = function(d, press, lead) return V3(-H.RUN * (press + lead), 0, -d), V3(H.RUN, 0, 0) end,
	away = function(d) return V3(0, 0, -d), V3(0, 0, -H.RUN) end,
	rush = function(d, press) return V3(0, 0, -d - H.RUN * press), V3(0, 0, H.RUN) end, -- runs at the caster, d studs away at the press
}
function H.test(move, test, cam)
	H.slow = test.slow or 1
	game.StarterGui.ShowDevelopmentGui = false
	local f = H.folder()
	if H.fx then H.fx:Destroy() end
	H.fx = Instance.new("Folder") H.fx.Name, H.fx.Parent = "Fx", f
	local press = test.press or .45
	local W = { O = H.O, t = 0, press = press, log = {}, H = H, kind = test.kind, test = test }
	local p0, v0 = START[test.kind](test.dist, press, test.cross or .1)
	local chase = test.kind == "away" and H.RUN or 0 -- the caster runs after it
	W.c = { fig = H.C, pos = H.O + V3(0, 0, chase * press), dir = V3(0, 0, -1), vel = V3(0, 0, -chase) }
	if chase > 0 then p0 += V3(0, 0, chase * press) end
	W.d = { fig = H.D, pos = H.O + p0, vel = v0, dir = v0.Magnitude > 0 and v0.Unit or V3(0, 0, 1), state = "free", y = 0, hp = 100 }
	H.D.bar.Size = UDim2.fromScale(1, 1)
	function W.damage(n) W.d.hp -= n H.D.rig.Humanoid.Health = W.d.hp H.D.bar.Size = UDim2.fromScale(W.d.hp / 100, 1) end
	-- the real test: is a part of the dummy inside this box now?
	function W.touch(cf, size)
		W.poseDummy()
		local q = OverlapParams.new()
		q.FilterType, q.FilterDescendantsInstances = Enum.RaycastFilterType.Include, { H.D.rig }
		local hit = workspace:GetPartBoundsInBox(cf, size, q)
		return #hit > 0, hit
	end
	function W.note(s) table.insert(W.log, ("%.2f %s"):format(W.t - press, s)) end
	function W.poseDummy()
		local d = W.d
		if d.pose then d.pose(W.t) return end
			if d.guard then H.pose(H.D, H.guard, d.pos, d.dir, 1) return end
		if d.vel.Magnitude > 1 then H.pose(H.D, H.clip("sprint", W.t, true), d.pos, d.vel, 0) else H.pose(H.D, H.clip("combatidle", W.t, true), d.pos, d.dir, 0) end
	end
	function W.poseCasterFree(t)
		return W.c.vel.Magnitude > 1 and H.clip("sprint", t, true) or H.clip("combatidle", t, true), 0
	end
	move.start(W)
	local camAt, camDir
	local function look(dt, shake)
		local to = H.flat(W.d.pos - W.c.pos)
		local dir = W.look or H.unit(to) -- a move that goes through the enemy keeps the view where it was
		if not camDir then camDir, camAt = dir, W.c.pos end
		camDir = W.flick and H.turn(camDir, dir, 1 - math.exp(-W.flick * dt)) or H.unit(camDir:Lerp(dir, 1 - math.exp(-9 * dt))) -- W.flick: the player throws the view round
		camAt = camAt:Lerp(W.c.pos - V3(0, (W.c.pos.Y - H.O.Y) * (W.low or 0), 0), 1 - math.exp(-18 * dt)) -- W.low: part of a jump the view does not follow, because the player looks down
		local c = cam or {}
		local camDir = c.yaw and CFrame.Angles(0, rad(c.yaw), 0) * camDir or camDir -- c.yaw: the view from the side, to judge a pose or for the slow shot
		local right = camDir:Cross(Vector3.yAxis)
		local eye = camAt - camDir * (c.back or 12) + right * (c.right or 4.4) + V3(0, c.up or 7.2, 0)
		local aim = camAt + camDir * (c.ahead or 14) + right * (c.aside or 1.2) + V3(0, c.aim or 4.2, 0)
		local k = shake or 0
		workspace.CurrentCamera.FieldOfView = c.fov or 62
		if c.fixed then eye, aim = H.O + c.fixed[1], H.O + c.fixed[2] end -- a camera that stands still in the yard
		workspace.CurrentCamera.CFrame = CFrame.lookAt(eye, aim) * CF(math.noise(W.t * 30, 1) * k, math.noise(W.t * 30, 7) * k, 0)
	end
	local real0 = os.clock()
	local began = DateTime.now().UnixTimestampMillis
	local steps, last = 0, 0
	local stop = test.stop -- for a still picture: hold the test at this moment
	while W.t < test.length do
		local now = (os.clock() - real0) / H.slow
		if stop then now = math.min(now, stop) end
		while steps * STEP < now do
			steps += 1 W.t = steps * STEP
			-- test.react = "stop" | "turn" | "dash" | "block" | "jump" (Roblox jump, 6.4 studs); test.tell = another first thing it can see: the dummy answers 0.25 s after the first thing it can see (move.LOCK)
			if test.react and W.d.state == "free" and not W.reacted and W.t - press >= (test.tell or move.TELL or move.LOCK) + .25 then W.reacted = true if test.react == "jump" then W.d.vy = 50 elseif test.react == "block" then W.d.guard = true W.d.dir = H.unit(H.flat(W.c.pos - W.d.pos)) W.note("the dummy blocks") end W.d.vel = test.react == "block" and Vector3.zero or test.react == "jump" and W.d.vel or test.react == "stop" and Vector3.zero or test.react == "turn" and -W.d.vel or test.react == "step" and H.unit(H.flat(W.c.pos - W.d.pos)):Cross(V3(0, 1, 0)) * H.DASH or H.unit(W.d.vel.Magnitude > 0 and -W.d.vel or V3(1, 0, 0)) * H.DASH end
			if W.d.state == "free" then
					W.d.pos += W.d.vel * STEP
					if W.d.vy then W.d.pos += V3(0, W.d.vy * STEP, 0) W.d.vy -= 196.2 * STEP if W.d.pos.Y <= H.O.Y then W.d.pos, W.d.vy = V3(W.d.pos.X, H.O.Y, W.d.pos.Z), nil end end
				end
			move.step(W, W.t - press, STEP)
		end
		W.poseDummy()
		move.draw(W, W.t - press)
		look(W.t - last, move.shake and move.shake(W, W.t - press) or 0)
		last = W.t
		if stop and W.t >= stop - STEP then for _, e in H.fx:GetDescendants() do if e:IsA("ParticleEmitter") then e.TimeScale = 0 end end break end
		task.wait()
	end
	return { began = began, log = W.log, hit = W.hit == true, dist = test.dist, kind = test.kind }
end

---------------------------------------------------------------- set up and put back
function H.open(look)
	local L, c, g = game.Lighting, workspace.CurrentCamera, game.StarterGui
	H.old = H.old or { c.CFrame, c.FieldOfView, L.ClockTime, g.ShowDevelopmentGui }
	H.yard()
	local f = H.folder()
	for _, n in { "PvpCaster", "PvpDummy" } do if f:FindFirstChild(n) then f[n]:Destroy() end end
	H.C, H.D = H.caster(look), H.dummy()
	g.ShowDevelopmentGui, L.ClockTime = false, 15.2
end
function H.load(list)
	local t = {}
	for _, d in H.folder():GetDescendants() do if d:IsA("MeshPart") or d:IsA("Shirt") or d:IsA("Pants") or d:IsA("SurfaceAppearance") or d:IsA("Decal") then t[#t + 1] = d end end
	for _, id in list or {} do local d = Instance.new("Decal") d.Texture = id t[#t + 1] = d end
	game:GetService("ContentProvider"):PreloadAsync(t)
end
function H.close()
	local L, c, g = game.Lighting, workspace.CurrentCamera, game.StarterGui
	if H.old then c.CFrame, c.FieldOfView, L.ClockTime, g.ShowDevelopmentGui = table.unpack(H.old) H.old = nil end
	local f = workspace:FindFirstChild("KuraiPvpTest") if f then f:Destroy() end
	H.fx = nil
end
return H
