-- KuraiRVfx 2026-12-23: the look and sound of the R button, drawn on the client.
--   press(character)                                     R pressed (own client only)
--   dash(character, from, isLocal)                       chakra dash (Q within the R window)
--   sub(character, from, to, attackerPosition, sharp)    substitution
-- The server sends one message per event through KuraiCombatFX.Event; KuraiCombatFXClient passes it on.
-- Rigs are pooled and reused, nothing runs per frame.
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

---------------------------------------------------------------- numbers
local CFG = {
	maxDistance = 250,
	pool = 6, -- rigs per kind; when all are in use the oldest is taken

	deep = Color3.fromRGB(38, 88, 196), -- chakra: deep core
	mid = Color3.fromRGB(84, 140, 226),
	pale = Color3.fromRGB(196, 219, 245), -- chakra: pale edge

	dash = {
		ringSize = 5.4, ringTime = 0.36,
		dust = 5, flecks = 6, dustTime = 0.55,
		ribbonTime = 0.34, ribbonOn = 0.44, -- seconds a ribbon lives behind the body / keeps flowing
		wispRate = 26, wispOn = 0.24, wispTime = 0.5,
		ghostTime = 0.24, ghostFrom = 0.64,
	},
	-- side (+ right), height, back; width; how far it weaves and seconds per turn; colour; transparency at the body
	ribbons = {
		{ at = Vector3.new(-1, 0.6, 0.4), width = 3, weave = Vector3.new(0.7, 0.5, 0), turn = 0.17, color = "deep", see = 0 },
		{ at = Vector3.new(1, -0.3, 0.4), width = 3, weave = Vector3.new(-0.6, 0.4, 0), turn = 0.12, color = "deep", see = 0 },
		{ at = Vector3.new(0.4, -1.9, 0.3), width = 2, weave = Vector3.new(-0.7, 0.6, 0), turn = 0.14, color = "pale", see = 0.15 },
	},

	sub = {
		core = 8, skirt = 6, leaves = 7, splinters = 8, -- old spot
		smokeSize = 5.2, smokeTime = NumberRange.new(0.95, 1.35),
		smoke = Color3.fromRGB(150, 152, 158), smokeLate = Color3.fromRGB(104, 107, 114),
		wisps = 2, wispLeaves = 3, -- new spot
		landDust = 3,
		drop = 1.1, gravity = 120, bounce = 0.55, roll = 1.36, -- log: start height above the body, fall, bounce height, roll in studs
		rest = 0.4, fade = 0.7,
	},
	leafColors = ColorSequence.new(Color3.fromRGB(96, 104, 58), Color3.fromRGB(74, 66, 40)),
	woodColor = Color3.fromRGB(156, 138, 114),

	press = { time = 0.5, ringFrom = 5.6, ringTo = 2.6, ringSee = 0.66, motes = 7 },

	sounds = {
		press = { id = "rbxassetid://147722098", volume = 0.35, speed = 0.8 },
		dash = { id = "rbxassetid://6002235044", volume = 0.5, speed = 1.05 },
		sub = { id = "rbxassetid://147722165", volume = 0.6, speed = 0.88 },
		land = { id = "rbxassetid://614009996", volume = 2.2, speed = 0.7 },
	},
	tex = {
		smoke = "rbxassetid://120453137530035",
		wisp = "rbxassetid://137996832049832",
		leaf = "rbxassetid://76718527525236",
		splinter = "rbxassetid://119608564251448",
		ribbon = "rbxassetid://79208038021201", -- runs along the height of the picture: top = body, bottom = tail, which fades out
		ring = "rbxassetid://134820122403523",
	},
}
local M = { Config = CFG }

---------------------------------------------------------------- helpers
local rng = Random.new()
local home
local function folder()
	if not (home and home.Parent) then
		home = Instance.new("Folder")
		home.Name = "KuraiRVfx"
		home.Parent = workspace
	end
	return home
end

local function near(position)
	local camera = workspace.CurrentCamera
	return camera and (camera.CFrame.Position - position).Magnitude <= CFG.maxDistance
end

local function seq(...)
	local keys, n = {}, select("#", ...)
	local v = { ... }
	for i = 1, n, 2 do keys[#keys + 1] = NumberSequenceKeypoint.new(v[i], v[i + 1]) end
	return NumberSequence.new(keys)
end

local function plainPart(name)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Transparency = 1
	p.Size = Vector3.new(1, 0.2, 1)
	return p
end

local SHEET = { smoke = true, wisp = true, leaf = true, splinter = true }
local function emitter(parent, name, tex, props)
	local e = Instance.new("ParticleEmitter")
	e.Name = name
	e.Enabled = false
	e.Rate = 0
	e.Texture = CFG.tex[tex]
	e.LightEmission = 0
	e.LightInfluence = 1
	if SHEET[tex] then
		e.FlipbookLayout = Enum.ParticleFlipbookLayout.Grid4x4
		e.FlipbookMode = Enum.ParticleFlipbookMode.OneShot
	end
	for k, v in props do e[k] = v end
	e.Parent = parent
	return e
end

local pools = {}
local function take(kind, build, busy)
	local pool = pools[kind]
	if not pool then pool = {} pools[kind] = pool end
	local now, pick = os.clock(), nil
	for i = #pool, 1, -1 do
		if not pool[i].part.Parent then table.remove(pool, i) end
	end
	for _, r in pool do
		if r.free <= now then pick = r break end
	end
	if not pick and #pool >= CFG.pool then
		for _, r in pool do
			if not pick or r.free < pick.free then pick = r end
		end
	end
	if not pick then
		pick = build()
		pick.part.Parent = folder()
		pool[#pool + 1] = pick
	end
	pick.free = now + busy
	pick.use = (pick.use or 0) + 1
	return pick
end

local function sound(part, name)
	local c = CFG.sounds[name]
	local s = part:FindFirstChild("Snd_" .. name)
	if not s then
		s = Instance.new("Sound")
		s.Name = "Snd_" .. name
		s.SoundId = c.id
		s.RollOffMinDistance = 12
		s.RollOffMaxDistance = 160
		s.Parent = part
	end
	s.Volume = c.volume
	s.PlaybackSpeed = c.speed * rng:NextNumber(0.96, 1.04)
	s.TimePosition = 0
	s:Play()
end

local groundParams = RaycastParams.new()
groundParams.FilterType = Enum.RaycastFilterType.Exclude
groundParams.IgnoreWater = false
local function ground(position, down)
	local skip = { folder() }
	for _, n in { "Alive", "Projectiles", "Misc" } do
		local f = workspace:FindFirstChild(n)
		if f then skip[#skip + 1] = f end
	end
	for _, p in Players:GetPlayers() do
		if p.Character then skip[#skip + 1] = p.Character end
	end
	groundParams.FilterDescendantsInstances = skip
	return workspace:Raycast(position, Vector3.new(0, -down, 0), groundParams)
end

local function floorColor(hit)
	if not hit then return CFG.mid:Lerp(CFG.pale, 0.4), false end
	if hit.Material == Enum.Material.Water or hit.Instance.Name:lower():find("water") then
		return Color3.fromRGB(176, 196, 206), true
	end
	local c = hit.Instance:IsA("Terrain") and workspace.Terrain:GetMaterialColor(hit.Material) or hit.Instance.Color
	return c:Lerp(Color3.fromRGB(116, 121, 128), 0.86), false
end

local function flat(v)
	v = Vector3.new(v.X, 0, v.Z)
	return v.Magnitude > 0.05 and v.Unit or nil
end

---------------------------------------------------------------- chakra dash
local function buildDash()
	local c = CFG.dash
	local p = plainPart("Dash")
	local up = Instance.new("Attachment")
	up.Name = "Up"
	up.Parent = p
	local ring = {
		Orientation = Enum.ParticleOrientation.VelocityPerpendicular,
		Speed = NumberRange.new(0.02),
		SpreadAngle = Vector2.zero,
		Lifetime = NumberRange.new(c.ringTime),
		Rotation = NumberRange.new(0, 360),
		Size = seq(0, c.ringSize * 0.22, 0.25, c.ringSize * 0.66, 1, c.ringSize),
		Color = ColorSequence.new(CFG.pale, CFG.deep),
		Transparency = seq(0, 0.35, 0.3, 0.4, 0.62, 0.8, 0.85, 0.97, 1, 1),
		LightEmission = 0.35,
		LightInfluence = 0.3,
	}
	local rig = { part = p, up = up }
	rig.ring = emitter(up, "Ring", "ring", ring)
	rig.ring2 = emitter(up, "RingIn", "ring", ring)
	rig.ring2.Size = seq(0, c.ringSize * 0.12, 0.4, c.ringSize * 0.42, 1, c.ringSize * 0.6)
	rig.ring2.Transparency = seq(0, 0.6, 0.4, 0.62, 1, 1)
	rig.dust = emitter(p, "Dust", "smoke", {
		Lifetime = NumberRange.new(c.dustTime * 0.7, c.dustTime),
		Speed = NumberRange.new(3, 7),
		Drag = 6,
		SpreadAngle = Vector2.new(38, 38),
		EmissionDirection = Enum.NormalId.Front,
		Rotation = NumberRange.new(-25, 25),
		Size = seq(0, 0.9, 0.3, 2.3, 1, 3.4),
		Transparency = seq(0, 0.45, 0.35, 0.66, 0.62, 0.9, 0.85, 0.985, 1, 1),
		Acceleration = Vector3.new(0, 1.5, 0),
	})
	rig.flecks = emitter(p, "Flecks", "splinter", {
		Lifetime = NumberRange.new(0.28, 0.46),
		Speed = NumberRange.new(8, 15),
		SpreadAngle = Vector2.new(30, 30),
		EmissionDirection = Enum.NormalId.Front,
		Orientation = Enum.ParticleOrientation.VelocityParallel,
		Rotation = NumberRange.new(90),
		Size = seq(0, 0.42, 1, 0.12),
		Transparency = seq(0, 0.1, 0.7, 0.3, 1, 1),
		Acceleration = Vector3.new(0, -42, 0),
		FlipbookFramerate = NumberRange.new(0),
		FlipbookMode = Enum.ParticleFlipbookMode.Loop,
		FlipbookStartRandom = true,
	})
	return rig
end

-- ribbons and wisps sit on the root part and are kept for the next dash; they go with the character
local bodies = setmetatable({}, { __mode = "k" })
local function body(root)
	local b = bodies[root]
	if b and b.wisps.Parent then return b end
	b = { trails = {}, stamp = 0 }
	for i, r in CFG.ribbons do
		local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
		a0.Name, a1.Name = "KuraiRibbonA" .. i, "KuraiRibbonB" .. i
		a0.Parent, a1.Parent = root, root
		local t = Instance.new("Trail")
		t.Name = "KuraiRibbon" .. i
		t.Enabled = false
		t.Attachment0, t.Attachment1 = a0, a1
		t.Texture = CFG.tex.ribbon
		t.TextureMode = Enum.TextureMode.Stretch
		t.FaceCamera = true
		t.Lifetime = CFG.dash.ribbonTime
		t.MinLength = 0.08
		t.MaxLength = 40 -- a teleport during the dash must not draw a line across the map
		t.LightEmission = 0.3
		t.LightInfluence = 0.25
		t.Color = r.color == "pale" and ColorSequence.new(CFG.pale, CFG.mid) or ColorSequence.new(CFG.mid, CFG.deep)
		-- both run from the body (0) to the tail (1): full at the body, no gap
		t.WidthScale = seq(0, 0.8, 0.15, 1, 0.6, 0.6, 1, 0.04)
		t.Transparency = seq(0, r.see, 0.3, r.see + 0.08, 0.6, r.see + 0.35, 0.82, 0.86, 1, 1)
		t.Parent = root
		b.trails[i] = { trail = t, a0 = a0, a1 = a1, spec = r }
	end
	local at = Instance.new("Attachment")
	at.Name = "KuraiWisps"
	at.Position = Vector3.new(0, -0.6, 0)
	at.Parent = root
	b.wisps = emitter(at, "Wisps", "wisp", {
		Rate = CFG.dash.wispRate,
		Lifetime = NumberRange.new(CFG.dash.wispTime * 0.7, CFG.dash.wispTime),
		Speed = NumberRange.new(0.6, 2.2),
		SpreadAngle = Vector2.new(180, 180),
		Rotation = NumberRange.new(0, 360),
		RotSpeed = NumberRange.new(-40, 40),
		Size = seq(0, 0.7, 0.4, 1.5, 1, 1.9),
		Transparency = seq(0, 1, 0.12, 0.35, 0.45, 0.64, 0.7, 0.92, 0.88, 0.985, 1, 1),
		Color = ColorSequence.new(CFG.pale, CFG.deep),
		LightEmission = 0.3,
		LightInfluence = 0.3,
	})
	bodies[root] = b
	return b
end

local LIMBS = { "Head", "Torso", "Left Arm", "Right Arm", "Left Leg", "Right Leg" }
local function buildGhost()
	local p = plainPart("Ghost")
	local rig = { part = p, limbs = {} }
	for _, n in LIMBS do
		local l = plainPart(n)
		l.Material = Enum.Material.ForceField
		l.Color = CFG.mid
		l.Parent = p
		if n == "Head" then
			local m = Instance.new("SpecialMesh")
			m.MeshType = Enum.MeshType.Head
			m.Scale = Vector3.new(1.25, 1.25, 1.25)
			m.Parent = l
		end
		rig.limbs[n] = l
	end
	return rig
end

local function ghost(character)
	local g = take("ghost", buildGhost, CFG.dash.ghostTime + 0.05)
	for n, l in g.limbs do
		local src = character:FindFirstChild(n)
		if src and src:IsA("BasePart") then
			l.Size = src.Size * 0.99
			l.CFrame = src.CFrame
			l.Transparency = CFG.dash.ghostFrom
			TweenService:Create(l, TweenInfo.new(CFG.dash.ghostTime, Enum.EasingStyle.Sine, Enum.EasingDirection.In), { Transparency = 1 }):Play()
		end
	end
end

local lastLocal = -10
function M.dash(character, from, isLocal)
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then return end
	if isLocal then
		lastLocal = os.clock()
	elseif Players.LocalPlayer and character == Players.LocalPlayer.Character and os.clock() - lastLocal < 1.5 then
		return -- already shown at the key press
	end
	from = from or root.Position
	if not near(from) then return end

	local rig = take("dash", buildDash, 0.9)
	local hit = ground(from, 5)
	local foot = hit and hit.Position + hit.Normal * 0.08 or from - Vector3.new(0, 2.9, 0)
	local n = hit and hit.Normal or Vector3.yAxis
	local look = flat(root.CFrame.LookVector) or Vector3.zAxis
	local right = look:Cross(n)
	right = right.Magnitude > 0.01 and right.Unit or Vector3.xAxis
	rig.part.CFrame = CFrame.fromMatrix(foot, right, n)
	rig.ring:Emit(1)
	rig.ring2:Emit(1)
	sound(rig.part, "dash")
	ghost(character)

	local b = body(root)
	b.stamp += 1
	local stamp = b.stamp
	for _, r in b.trails do
		local s = r.spec
		local half = Vector3.new(0, s.width / 2, 0)
		r.a0.Position, r.a1.Position = s.at + half, s.at - half
		r.trail:Clear()
		r.trail.Enabled = M.ready == true
		local info = TweenInfo.new(s.turn, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, 2, true)
		TweenService:Create(r.a0, info, { Position = s.at + half + s.weave }):Play()
		TweenService:Create(r.a1, info, { Position = s.at - half + s.weave }):Play()
	end
	b.wisps.Enabled = true

	task.delay(0.05, function() -- by now the body shows which way it went
		if not root.Parent then return end
		local way = flat(root.Position - from) or flat(root.AssemblyLinearVelocity) or look
		rig.part.CFrame = CFrame.lookAt(foot + Vector3.new(0, 0.15, 0), foot + Vector3.new(0, 0.5, 0) - way)
		local color, wet = floorColor(hit)
		rig.dust.Color = ColorSequence.new(color)
		rig.dust.Texture = hit and CFG.tex.smoke or CFG.tex.wisp
		rig.dust.LightEmission = hit and 0 or 0.2
		rig.flecks.Color = ColorSequence.new(wet and Color3.fromRGB(206, 222, 230) or hit and color:Lerp(Color3.new(), 0.25) or CFG.pale)
		rig.dust:Emit((wet or not hit) and 2 or CFG.dash.dust)
		rig.flecks:Emit(wet and CFG.dash.flecks + 4 or CFG.dash.flecks)
	end)
	task.delay(CFG.dash.wispOn, function()
		if b.stamp == stamp then b.wisps.Enabled = false end
	end)
	task.delay(CFG.dash.ribbonOn, function()
		if b.stamp ~= stamp then return end
		for _, r in b.trails do r.trail.Enabled = false end
	end)
end

---------------------------------------------------------------- substitution
local function leaves(parent, name)
	return emitter(parent, name, "leaf", {
		Lifetime = NumberRange.new(0.9, 1.6),
		Speed = NumberRange.new(5, 12),
		Drag = 3.2,
		SpreadAngle = Vector2.new(75, 75),
		EmissionDirection = Enum.NormalId.Top,
		Rotation = NumberRange.new(0, 360),
		RotSpeed = NumberRange.new(-120, 120),
		Size = seq(0, 0.55, 0.8, 0.5, 1, 0.4),
		Transparency = seq(0, 0, 0.75, 0, 1, 1),
		Color = CFG.leafColors,
		Acceleration = Vector3.new(0, -11, 0),
		FlipbookMode = Enum.ParticleFlipbookMode.Loop,
		FlipbookFramerate = NumberRange.new(14, 24),
		FlipbookStartRandom = true,
	})
end

local function smokeProps(size, see)
	return {
		Lifetime = CFG.sub.smokeTime,
		Speed = NumberRange.new(2, 7),
		Drag = 5.5,
		SpreadAngle = Vector2.new(180, 180),
		Rotation = NumberRange.new(-24, 24),
		RotSpeed = NumberRange.new(-14, 14),
		Size = seq(0, size * 0.42, 0.1, size * 0.8, 0.35, size, 1, size * 1.16),
		-- the eye still sees a particle at 0.9, so the last third stays close to 1: that fades instead of popping
		Transparency = seq(0, see, 0.32, see + 0.06, 0.5, 0.36 + see * 0.6, 0.66, 0.74, 0.8, 0.93, 0.91, 0.985, 1, 1),
		Color = ColorSequence.new(CFG.sub.smoke, CFG.sub.smokeLate),
		Acceleration = Vector3.new(0, 1.6, 0),
		LightInfluence = 0.9,
	}
end

local function buildSub()
	local c = CFG.sub
	local p = plainPart("Sub")
	p.Size = Vector3.new(1.6, 3.4, 1.6)
	local rig = { part = p }
	rig.core = emitter(p, "Core", "smoke", smokeProps(c.smokeSize, 0.06))
	rig.leaves = leaves(p, "Leaves")
	rig.splinters = emitter(p, "Splinters", "splinter", {
		Lifetime = NumberRange.new(0.5, 0.85),
		Speed = NumberRange.new(10, 19),
		SpreadAngle = Vector2.new(70, 70),
		EmissionDirection = Enum.NormalId.Top,
		Rotation = NumberRange.new(0, 360),
		RotSpeed = NumberRange.new(-500, 500),
		Size = seq(0, 0.8, 1, 0.6),
		Transparency = seq(0, 0, 0.8, 0, 1, 1),
		Color = ColorSequence.new(CFG.woodColor),
		Acceleration = Vector3.new(0, -52, 0),
		FlipbookFramerate = NumberRange.new(0),
		FlipbookMode = Enum.ParticleFlipbookMode.Loop,
		FlipbookStartRandom = true,
		ZOffset = 0.5,
	})
	local low = Instance.new("Attachment")
	low.Name = "Low"
	low.Parent = p
	rig.low = low
	local skirt = smokeProps(c.smokeSize * 0.62, 0.16)
	skirt.SpreadAngle = Vector2.new(180, 8)
	skirt.EmissionDirection = Enum.NormalId.Front
	skirt.Speed = NumberRange.new(9, 15)
	rig.skirt = emitter(low, "Skirt", "smoke", skirt)
	return rig
end

local function buildArrive()
	local p = plainPart("Arrive")
	local rig = { part = p }
	local s = smokeProps(2.6, 0.45)
	s.Speed = NumberRange.new(1, 3)
	s.Lifetime = NumberRange.new(0.4, 0.6)
	rig.wisps = emitter(p, "Wisps", "wisp", s)
	rig.leaves = leaves(p, "Leaves")
	rig.leaves.Speed = NumberRange.new(3, 7)
	return rig
end

local function buildLog()
	local log = script.SubLog:Clone()
	local at = Instance.new("Attachment")
	at.Parent = log
	local d = smokeProps(2.4, 0.4)
	d.SpreadAngle = Vector2.new(180, 10)
	d.Speed = NumberRange.new(4, 8)
	d.Lifetime = NumberRange.new(0.45, 0.7)
	return { part = log, at = at, dust = emitter(at, "Dust", "smoke", d) }
end

local function dropLog(from, attacker, sharp)
	local c = CFG.sub
	local rig = take("log", buildLog, 4)
	local log, use = rig.part, rig.use
	local half, radius = log.Size.Y / 2, 0.72
	local start = from.Position + Vector3.new(0, c.drop, 0)
	-- the marked side looks at the attacker: the cut is on the front of the model, the dent on its back
	local toward = attacker and flat(attacker - from.Position) or -(flat(from.LookVector) or Vector3.zAxis)
	local face = CFrame.lookAt(Vector3.zero, sharp and toward or -toward)
	local lean = rng:NextInteger(0, 1) == 0 and -1 or 1
	local function pose(position, tilt, roll)
		-- tilt sideways in the plane facing the attacker, then roll away from the attacker round the lying axis
		local side = Vector3.yAxis:Cross(toward)
		return CFrame.new(position) * CFrame.fromAxisAngle(side, -roll) * CFrame.fromAxisAngle(toward, lean * tilt) * face
	end
	local hit = ground(start, 60)
	log.Transparency = 0
	log.CastShadow = true
	log.CFrame = pose(start, 0.12, 0)
	local function step(t, style, dir, cf)
		if rig.use ~= use then return false end
		TweenService:Create(log, TweenInfo.new(t, style, dir), { CFrame = cf }):Play()
		task.wait(t)
		return rig.use == use and log.Parent ~= nil
	end
	local Quad, In, Out = Enum.EasingStyle.Quad, Enum.EasingDirection.In, Enum.EasingDirection.Out
	local function fade(t)
		if rig.use ~= use then return end
		TweenService:Create(log, TweenInfo.new(t, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut), { Transparency = 1 }):Play()
		task.wait(t * 0.3)
		if rig.use == use then log.CastShadow = false end
	end
	if not hit then
		task.spawn(fade, 0.8)
		step(0.8, Quad, In, pose(start - Vector3.new(0, 38, 0), 1.3, 0.6))
		return
	end
	local away = -toward
	local floorY = hit.Position.Y
	local function at(distance, height)
		local q = start + away * distance
		local h = ground(q + Vector3.new(0, 0.5, 0), 60)
		local y = h and math.abs(h.Position.Y - floorY) < 1.5 and h.Position.Y or floorY
		return Vector3.new(q.X, y + height, q.Z)
	end
	-- first contact: the low end strikes at this tilt
	local tilt = 1.02
	local contact = at(0.25, half * math.cos(tilt) + radius * math.sin(tilt) - 0.08)
	local t = math.clamp(math.sqrt(2 * math.max(start.Y - contact.Y, 0.6) / c.gravity) + 0.1, 0.2, 0.9)
	if not step(t, Quad, In, pose(contact, tilt, 0)) then return end
	rig.at.WorldCFrame = CFrame.new(at(0.25, 0.3))
	rig.dust:Emit(c.landDust)
	sound(log, "land")
	if not step(0.11, Quad, Out, pose(at(0.45, radius + c.bounce), 1.42, 0.12)) then return end
	if not step(0.12, Quad, In, pose(at(0.65, radius - 0.03), math.pi / 2, 0.3)) then return end
	if not step(0.55, Quad, Out, pose(at(0.65 + c.roll, radius - 0.05), math.pi / 2, 0.3 + c.roll / radius)) then return end
	task.wait(c.rest)
	fade(c.fade)
end

function M.sub(character, from, to, attacker, sharp)
	if typeof(from) ~= "CFrame" then return end
	local c = CFG.sub
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local b = root and bodies[root]
	if b then -- dashing when it hit: no ribbon from the old spot to the new one
		b.wisps.Enabled = false
		for _, r in b.trails do r.trail.Enabled = false r.trail:Clear() end
	end
	if near(from.Position) then
		local rig = take("sub", buildSub, 1.9)
		rig.part.CFrame = CFrame.new(from.Position)
		local hit = ground(from.Position, 6)
		sound(rig.part, "sub")
		rig.core:Emit(c.core)
		rig.leaves:Emit(c.leaves)
		rig.splinters:Emit(c.splinters)
		if hit then
			rig.low.WorldCFrame = CFrame.new(hit.Position + Vector3.new(0, 1, 0))
			rig.skirt:Emit(c.skirt)
		end
		task.spawn(dropLog, from, attacker, sharp)
	end
	if typeof(to) == "Vector3" and near(to) then
		local rig = take("arrive", buildArrive, 1.8)
		rig.part.CFrame = CFrame.new(to - Vector3.new(0, 1.6, 0))
		rig.wisps:Emit(c.wisps)
		rig.leaves:Emit(c.wispLeaves)
	end
end

---------------------------------------------------------------- R pressed: only the player sees and hears this
local function buildPress()
	local c = CFG.press
	local p = plainPart("Press")
	local rig = { part = p }
	rig.ring = emitter(p, "Ring", "ring", {
		Orientation = Enum.ParticleOrientation.VelocityPerpendicular,
		Speed = NumberRange.new(0.02),
		SpreadAngle = Vector2.zero,
		LockedToPart = true,
		Lifetime = NumberRange.new(c.time),
		Rotation = NumberRange.new(0, 360),
		RotSpeed = NumberRange.new(50),
		Size = seq(0, c.ringFrom, 1, c.ringTo),
		Transparency = seq(0, 1, 0.3, c.ringSee, 0.8, c.ringSee, 1, 1),
		Color = ColorSequence.new(CFG.mid),
		LightEmission = 0.3,
		LightInfluence = 0.3,
	})
	rig.motes = emitter(p, "Motes", "wisp", {
		Shape = Enum.ParticleEmitterShape.Sphere,
		ShapeStyle = Enum.ParticleEmitterShapeStyle.Surface,
		ShapeInOut = Enum.ParticleEmitterShapeInOut.Inward,
		LockedToPart = true,
		Speed = NumberRange.new(4, 5.5),
		Lifetime = NumberRange.new(0.3, c.time),
		Rotation = NumberRange.new(0, 360),
		Size = seq(0, 0.9, 1, 0.3),
		Transparency = seq(0, 1, 0.35, 0.7, 1, 1),
		Color = ColorSequence.new(CFG.pale, CFG.mid),
		LightEmission = 0.3,
		LightInfluence = 0.3,
	})
	p.Anchored = false
	p.Massless = true
	local w = Instance.new("Weld")
	w.Parent = p
	rig.weld = w
	return rig
end

function M.press(character)
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then return end
	local rig = take("press", buildPress, CFG.press.time + 0.1)
	local use = rig.use
	rig.weld.Part0, rig.weld.Part1 = root, rig.part
	rig.weld.C0 = CFrame.new(0, -2.85, 0)
	rig.ring:Emit(1)
	rig.motes:Emit(CFG.press.motes)
	sound(rig.part, "press")
	task.delay(CFG.press.time + 0.1, function()
		if rig.use == use then rig.part:Destroy() end
	end)
end

-- A texture is only sent to the graphics card when something draws it. Without this the first ribbons are plain bands and
-- the first log is white, so every texture is drawn once, tiny and all but invisible, in front of the camera.
local function warm()
	local camera = workspace.CurrentCamera
	if not camera then return end
	local p = folder():FindFirstChild("Warm")
	if not p then
		p = plainPart("Warm")
		p.Size = Vector3.new(0.1, 0.1, 0.1)
		for name in CFG.tex do
			emitter(p, name, name, {
				Lifetime = NumberRange.new(2),
				Speed = NumberRange.new(0),
				LockedToPart = true,
				Size = NumberSequence.new(0.05),
				Transparency = NumberSequence.new(0.98),
			})
		end
		local log = script.SubLog:Clone()
		log.Name = "WarmLog"
		log.CastShadow = false
		log.Transparency = 0.98
		log.Parent = p
		p.Parent = folder()
	end
	p.CFrame = camera.CFrame * CFrame.new(0, 0, -6)
	p.WarmLog.CFrame = camera.CFrame * CFrame.new(0, -3, -60)
	p.WarmLog.Transparency = 0.98
	for _, e in p:GetChildren() do
		if e:IsA("ParticleEmitter") then e:Emit(1) end
	end
	task.delay(2, function()
		p.WarmLog.Transparency = 1
		M.ready = true
	end)
end

function M.preload()
	local list = {}
	for _, id in CFG.tex do list[#list + 1] = id end
	for _, s in CFG.sounds do list[#list + 1] = s.id end
	list[#list + 1] = script.SubLog
	pcall(function() game:GetService("ContentProvider"):PreloadAsync(list) end)
	warm()
	local player = Players.LocalPlayer
	if player then
		player.CharacterAdded:Connect(function() task.delay(1.5, warm) end)
	end
end

return M
