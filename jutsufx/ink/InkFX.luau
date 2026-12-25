-- KuraiInkJutsu 2026-12-23: plays the painted pieces made in Blender. Client only.
-- One loop for everything on screen, only while something plays. Rings are kept and used again.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local FX = {}

local Parts = script.Parent:WaitForChild("InkParts")
local AWAY = CFrame.new(0, -5000, 0)
local free, active = {}, {}
local conn

local home = workspace:FindFirstChild("KuraiInkFX")
if not home then
	home = Instance.new("Folder")
	home.Name = "KuraiInkFX"
	home.Parent = workspace
end
FX.Home, FX.Parts = home, Parts

function FX.ss(a, b, x)
	x = math.clamp((x - a) / (b - a), 0, 1)
	return x * x * (3 - 2 * x)
end
function FX.out(x, p) return 1 - (1 - math.clamp(x, 0, 1)) ^ (p or 3) end

local function step(dt)
	local now = os.clock()
	for i = #active, 1, -1 do
		local a = active[i]
		local t = now - a.t0
		if t < 0 then continue end
		if a.stop or t >= a.time then
			table.remove(active, i)
			a.finish(a)
		else
			a.step(t / a.time, t, dt)
		end
	end
	if #active == 0 and conn then
		conn:Disconnect()
		conn = nil
	end
end

-- calls fn(share of its life, seconds, dt) every frame for a while; done() once at the end
function FX.run(time, delay, fn, done)
	local a = { t0 = os.clock() + (delay or 0), time = time, step = fn, finish = done or function() end }
	table.insert(active, a)
	if not conn then conn = RunService.RenderStepped:Connect(step) end
	return a
end
function FX.stop(a) if a then a.stop = true end end

-- a ring shape (wave, crown) whose picture strip has twelve moments under each other
-- o: cf, time, delay, color, glow, at(q) -> size, [offset CFrame], [clear 0..1]
-- each side of the ring shows its own quarter of the picture, so one picture runs all the way round
local QUARTER = { Front = 0, Left = 1, Back = 2, Right = 3 }
local WIDE = 0.25
local UV = Vector2.new(WIDE, 0.94 / 12)

function FX.shell(name, o)
	return FX.run(o.time, o.delay, function(q)
		local it = o.it
		if not it then
			it = free[name] and table.remove(free[name])
			if not it then
				local p = Parts[name]:Clone()
				p.Parent = home
				it = { Part = p, Base = p.Size, Mid = p:GetAttribute("Mid"), Decals = p:GetChildren(), Side = {} }
				for _, d in it.Decals do
					d.UVScale = UV
					it.Side[d] = QUARTER[d.Face.Name] / 4
				end
			end
			for _, d in it.Decals do
				d.Color3 = o.color or Color3.new(1, 1, 1)
				d.EmissiveStrength = o.glow or 0
			end
			o.it = it
		end
		local size, offset, clear = o.at(q)
		it.Part.Size = it.Base * size
		it.Part.CFrame = o.cf * (offset or CFrame.identity) * CFrame.new(it.Mid * size)
		local row = (math.min(11, math.floor(q * 12)) + 0.03) / 12
		clear = clear or 0
		for _, d in it.Decals do
			d.UVOffset, d.Transparency = Vector2.new(it.Side[d], row), clear
		end
	end, function()
		if not o.it then return end
		for _, d in o.it.Decals do d.Transparency = 1 end
		o.it.Part.CFrame = AWAY
		free[name] = free[name] or {}
		table.insert(free[name], o.it)
	end)
end

-- a pale blade of wind along a curve, thin at both ends. path(x, q) -> place at share x of the way, at moment q. One smooth
-- curve of beams, so it is as round at 20 frames as at 200.
local NODES, THICK = 6, { 0, 0.55, 0.85, 1, 0.8, 0 }
local PALE = ColorSequence.new(Color3.fromRGB(246, 236, 218))
function FX.ribbon(o)
	local it
	FX.run(o.time, o.delay, function(q)
		if not it then
			local p = FX.host(CFrame.new(o.path(0, 0)), Vector3.one * 0.2, o.time + 0.5)
			it = { at = {}, beams = {} }
			for k = 1, NODES do
				it.at[k] = Instance.new("Attachment")
				it.at[k].Parent = p
				if k > 1 then
					local b = Instance.new("Beam")
					b.Attachment0, b.Attachment1 = it.at[k - 1], it.at[k]
					b.Width0, b.Width1 = o.width * THICK[k - 1], o.width * THICK[k]
					b.Color, b.Transparency, b.Segments, b.FaceCamera = o.color or PALE, NumberSequence.new(0), 14, true
					b.LightEmission, b.LightInfluence, b.Brightness = 0, 0.7, 1
					b.Parent = p
					it.beams[k - 1] = b
				end
			end
		end
		local head, tail = FX.out(q / 0.75, 1.9), FX.ss(0.22, 1, q)
		local reach = math.max(head - tail, 0.001)
		local wide = o.width * FX.ss(0, 0.3, reach)
		for k = 1, NODES do
			local x = tail + reach * (k - 1) / (NODES - 1)
			local run = (o.path(x + 0.004, q) - o.path(x - 0.004, q)) / 0.008
			local pos = o.path(x, q)
			local pull = run.Magnitude * reach / (NODES - 1) / 3
			it.at[k].WorldCFrame = CFrame.lookAt(pos, pos + run) * CFrame.Angles(0, math.pi / 2, 0)
			local b = it.beams[k - 1]
			if b then b.CurveSize1, b.Width0, b.Width1 = pull, wide * THICK[k - 1], wide * THICK[k] end
			if it.beams[k] then it.beams[k].CurveSize0 = pull end
		end
	end, function()
		if it then it.at[1].Parent:Destroy() end -- KuraiRibbonEnd 2026-12-24: its last bit used to hang in the air for half a second
	end)
end
-- painted dust and flecks: sixteen painted moments per picture, played once over a life
local SHEET = {
	puffA = "rbxassetid://15483343964", puffB = "rbxassetid://11866794293", billow = "rbxassetid://11866794293", -- KuraiZonito 2026-12-25: torn dust; where it comes from: vfx-textures/zonito/used.md
	curlA = "rbxassetid://16867399811",
	fleck = "rbxassetid://95510019226843", stones = "rbxassetid://14305019062", drops = "rbxassetid://16866015361",
	wpuffA = "rbxassetid://112980764706358", wpuffB = "rbxassetid://137497953512040", wcurlA = "rbxassetid://93263289997518", wcurlB = "rbxassetid://132557230303721",
	fpuffA = "rbxassetid://124665543742935", fpuffB = "rbxassetid://91500128441902", fcurlA = "rbxassetid://75340109759373", fcurlB = "rbxassetid://129673057197360", tongue = "rbxassetid://129503789931066",
	fireBurst = "rbxassetid://97150024825910", fireFront = "rbxassetid://102686263715372", fireQuarter = "rbxassetid://106347432393267", fireSide = "rbxassetid://83657390077478",
	dustA = "rbxassetid://134729335600254", dustB = "rbxassetid://97405628378841", zapA = "rbxassetid://112016170637286", zapB = "rbxassetid://100867385646100",
	wspray = "rbxassetid://123800418329938", wcrash = "rbxassetid://101273933880263",
}
FX.Sheet = SHEET
-- KuraiZonito 2026-12-25: these pictures fill less of their field (grow) and fade by themselves, so the clock only closes the very end
local LATE = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.04), NumberSequenceKeypoint.new(0.85, 0.04), NumberSequenceKeypoint.new(1, 1) })
-- the last pictures of puffB and billow turn dark: gone before that
local EARLY = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.04), NumberSequenceKeypoint.new(0.42, 0.04), NumberSequenceKeypoint.new(0.66, 1), NumberSequenceKeypoint.new(1, 1) })
-- the pale puff thins out from its middle, else many of them close into one flat patch
local THIN = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.1), NumberSequenceKeypoint.new(0.3, 0.2), NumberSequenceKeypoint.new(0.75, 0.62), NumberSequenceKeypoint.new(1, 1) })
local LOOK = {
	puffA = { grow = 1.45, z = -0.4, mute = 0.5, clear = THIN }, puffB = { grow = 1.45, z = 0.8, mute = 0.5, clear = EARLY }, billow = { grow = 1.45, z = 0.4, mute = 0.5, clear = EARLY },
	curlA = { grow = 1.3, mute = 0.5 },
}
local STONEY = Color3.fromRGB(124, 116, 106)

-- fetch every picture before the first cast needs it
function FX.load()
	local list = { Parts }
	for _, id in SHEET do table.insert(list, id) end
	game:GetService("ContentProvider"):PreloadAsync(list)
end
local HOLD = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.04), NumberSequenceKeypoint.new(0.66, 0.04), NumberSequenceKeypoint.new(1, 1) })

-- o: life {a,b}, speed {a,b}, size {a,b}, turn degrees either way, drag, pull Vector3, color, z
function FX.dust(parent, kind, o)
	local e = Instance.new("ParticleEmitter")
	e.Texture = SHEET[kind]
	e.FlipbookLayout, e.FlipbookMode = Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
	e.Lifetime, e.Speed = NumberRange.new(o.life[1], o.life[2]), NumberRange.new(o.speed[1], o.speed[2])
	local look = LOOK[kind]
	local grow = look and look.grow or 1
	local m, spread = (o.size[1] + o.size[2]) / 2 * grow, (o.size[2] - o.size[1]) / 2 * grow
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, m * 0.8, spread * 0.8), NumberSequenceKeypoint.new(0.3, m, spread), NumberSequenceKeypoint.new(1, m * 1.08, spread) })
	e.Rotation = NumberRange.new(-(o.turn or 25), o.turn or 25)
	e.RotSpeed = NumberRange.new(-(o.roll or 20), o.roll or 20)
	e.Transparency = look and (look.clear or LATE) or HOLD
	local color = o.color or Color3.new(1, 1, 1)
	if look and look.mute then color = color:Lerp(STONEY, look.mute) end
	e.Color = ColorSequence.new(color)
	e.LightInfluence, e.LightEmission, e.Brightness = 1, 0, o.bright or 1.15
	if o.fire then e.LightInfluence, e.LightEmission, e.Brightness = 0, 0.06, o.fire * 0.72 end
	e.Drag, e.Acceleration, e.ZOffset = o.drag or 4, o.pull or Vector3.zero, (o.z or 0) + (look and look.z or 0)
	e.SpreadAngle = o.spread or Vector2.new(12, 12)
	e.Shape, e.ShapeStyle, e.ShapeInOut = o.shape or Enum.ParticleEmitterShape.Disc, Enum.ParticleEmitterShapeStyle.Surface, Enum.ParticleEmitterShapeInOut.Outward
	e.ShapePartial = o.partial or 1
	e.Rate, e.Enabled = 0, false
	e.Parent = parent
	return e
end

-- KuraiZonito 2026-12-25: o.kind of FX.flecks. crumb: sixteen small stones, each piece keeps one and tumbles. drop: water that tears apart. Without kind: the plain fleck
local ROUND, G4 = NumberRange.new(-180, 180), Enum.ParticleFlipbookLayout.Grid4x4
local GRAIN = {
	crumb = function(e, size, o)
		local c = o.color.Keypoints[1].Value:Lerp(Color3.fromRGB(134, 128, 122), 0.75) -- the picture is grey already and darkens what it is given
		e.Color = ColorSequence.new(c, c:Lerp(Color3.new(), 0.25))
		e.Texture, e.FlipbookLayout, e.FlipbookMode = SHEET.stones, G4, Enum.ParticleFlipbookMode.Loop
		e.FlipbookStartRandom, e.FlipbookFramerate = true, NumberRange.new(0)
		e.Orientation, e.Rotation, e.RotSpeed, e.Squash = Enum.ParticleOrientation.FacingCamera, ROUND, NumberRange.new(-320, 320), NumberSequence.new(0)
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, size * 1.35, size * 0.7), NumberSequenceKeypoint.new(0.8, size * 1.2, size * 0.55), NumberSequenceKeypoint.new(1, 0) })
	end,
	drop = function(e, size)
		e.Texture, e.FlipbookLayout, e.FlipbookMode = SHEET.drops, G4, Enum.ParticleFlipbookMode.OneShot
		e.Squash = NumberSequence.new(0)
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, size * 2.2, size * 0.7), NumberSequenceKeypoint.new(1, size * 1.5, size * 0.5) })
	end,
}
local FLECK = ColorSequence.new({ ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 244, 214)), ColorSequenceKeypoint.new(0.35, Color3.fromRGB(255, 190, 92)), ColorSequenceKeypoint.new(0.7, Color3.fromRGB(240, 122, 44)), ColorSequenceKeypoint.new(1, Color3.fromRGB(138, 52, 26)) })
function FX.flecks(parent, o)
	local e = Instance.new("ParticleEmitter")
	e.Texture = SHEET.fleck
	e.Lifetime, e.Speed = NumberRange.new(o.life[1], o.life[2]), NumberRange.new(o.speed[1], o.speed[2])
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, o.size, o.size * 0.4), NumberSequenceKeypoint.new(1, o.size * 0.3) })
	e.Squash = NumberSequence.new(0.6)
	e.Color = o.color or FLECK
	if o.color then e.LightInfluence, e.LightEmission, e.Brightness = 1, 0, 1 else e.LightInfluence, e.LightEmission, e.Brightness = 0, 0.6, 2.4 end
	e.Orientation = Enum.ParticleOrientation.VelocityParallel
	e.Drag, e.Acceleration = o.drag or 2.4, o.pull or Vector3.new(0, -26, 0)
	e.SpreadAngle = o.spread or Vector2.new(38, 38)
	e.EmissionDirection = Enum.NormalId.Top
	if GRAIN[o.kind] then GRAIN[o.kind](e, o.size, o) end
	e.Shape, e.ShapeStyle = o.shape or Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
	e.Rate, e.Enabled = 0, false
	e.Parent = parent
	return e
end

-- an unseen box that emitters sit in
function FX.host(cf, size, time)
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
	p.Transparency, p.Size, p.CFrame, p.Parent = 1, size, cf, home
	Debris:AddItem(p, time or 4)
	return p
end

function FX.stone(name)
	local p = Parts[name]:Clone()
	p.Parent = home
	return p
end

-- what is under a point: place, normal, and the rock it gives. Bare ground gives rock of its very own material and colour;
-- laid floors (cobble, brick, concrete) give plain rock in their colour; grass, wood, cloth and the like hold plain earth.
local M = Enum.Material
local EARTH, WHITE = Color3.fromRGB(134, 110, 90), Color3.new(1, 1, 1)
local PAVE = Color3.fromRGB(128, 114, 96) -- KuraiLaidTint 2026-12-24: our own paving pictures are warm stone, the part colour only tints them
local BARE, LAID = {}, {}
for dust, list in {
	earth = { "Ground", "Mud", "CrackedLava" },
	sand = { "Sand", "Sandstone", "Salt", "Limestone" },
	grey = { "Rock", "Slate", "Basalt", "Granite", "Pebble", "Marble", "Snow", "Ice", "Glacier" },
} do
	for _, n in list do BARE[M[n]] = dust end
end
for _, n in { "Concrete", "Pavement", "Cobblestone", "Asphalt", "Brick", "Plaster", "CeramicTiles", "ClayRoofTiles" } do LAID[M[n]] = true end
local ray = RaycastParams.new()
ray.FilterType = Enum.RaycastFilterType.Exclude
function FX.ground(pos, up)
	ray.FilterDescendantsInstances = { home, workspace:FindFirstChild("Alive"), workspace:FindFirstChild("Projectiles"), workspace:FindFirstChild("KuraiJutsu") }
	local hit = workspace:Raycast(pos + Vector3.new(0, up or 6, 0), Vector3.new(0, -60, 0), ray)
	local rock = { Material = M.Ground, Variant = "", Color = EARTH, Dust = "earth" }
	if not hit then return pos, Vector3.yAxis, rock end
	local mat, part = hit.Material, hit.Instance
	local soil = part:IsA("Terrain")
	local c = soil and part:GetMaterialColor(mat) or part.Color
	local green = c.G > c.R * 1.02 and c.G > c.B * 1.05
	if BARE[mat] and not green then
		rock.Material, rock.Variant, rock.Color, rock.Dust = mat, soil and "" or part.MaterialVariant, c, BARE[mat]
	elseif LAID[mat] and not green then
		if not soil and part.MaterialVariant ~= "" then c = Color3.new(c.R * PAVE.R, c.G * PAVE.G, c.B * PAVE.B) end
		rock.Material, rock.Color, rock.Dust = M.Slate, c, "grey"
	end
	return hit.Position, hit.Normal, rock
end

-- gives a stone that rock: freshly broken, so a little paler than the trodden ground, and no two quite the same (owner approved)
function FX.skin(p, rock)
	p.Material, p.MaterialVariant, p.Color = rock.Material, rock.Variant, rock.Color:Lerp(WHITE, 0.16 + math.random() * 0.2)
end
local SOUND = {
	earthUp = 5618365929, earthHit = 180299920, earthDown = 168514932,
	waterIn = 1201103772, waterGo = 2846734837, waterHit = 5564174993,
	-- KuraiThunderSound 2026-12-25: real recordings (Pro Sound Effects), settings: sfx/lightning/sounds.json
	boltCoil = 9119992547, boltBuzz = 9119993024, boltCrack = 9116279146, boltZap = 9116275293, boltSnap = 9116279339, boltBurst = 9116274241, boltThunder = 9120016241,
	gustIn = 1228181736, gustGo = 4580495407, gustHit = 220834000,
	fireIn = 4282884353, fireGo = 632831227, fireHit = 632919727,
}
FX.Sound = SOUND
-- KuraiFireReal 2026-12-25: from = the second in the recording where it starts; hold = seconds at full volume, then gone in fade seconds. Without them as before
-- KuraiThunderSound 2026-12-25: rise = it swells from nothing in that many seconds
-- KuraiBoom 2026-12-25: low = decibels of extra bass (0 to 10); the highs step back a little with it
function FX.sound(pos, name, volume, speed, from, hold, fade, rise, low)
	local a = Instance.new("Attachment")
	a.WorldPosition = pos
	a.Parent = workspace.Terrain
	local s = Instance.new("Sound")
	s.SoundId = "rbxassetid://" .. SOUND[name]
	s.Volume, s.PlaybackSpeed = volume, (speed or 1) * (0.95 + math.random() * 0.1)
	s.RollOffMinDistance, s.RollOffMaxDistance, s.RollOffMode = 18, 220, Enum.RollOffMode.InverseTapered
	if low then
		local eq = Instance.new("EqualizerSoundEffect")
		eq.LowGain, eq.MidGain, eq.HighGain, eq.Parent = low, 0, -low / 2, s
	end
	s.Parent = a
	if from then s.TimePosition = from end
	if rise then s.Volume = 0 end
	s:Play()
	if rise then FX.Tween(s, rise, { Volume = volume }, Enum.EasingStyle.Linear) end
	if hold then
		task.delay(hold, function()
			if s.Parent then FX.Tween(s, fade, { Volume = 0 }, Enum.EasingStyle.Linear) end
		end)
	end
	Debris:AddItem(a, hold and hold + fade + 0.1 or 7)
end

-- KuraiSparks 2026-12-25 (SmexyWaffles: "sparkier and longer"): electricity that spits and snaps. One recording that keeps jumping to another
-- spark at another pitch, so it is a single Sound however long it runs. Grows for time seconds, then dies down over tail seconds.
function FX.crackle(pos, time, tail, volume)
	local a = Instance.new("Attachment")
	a.WorldPosition = pos
	a.Parent = workspace.Terrain
	local s = Instance.new("Sound")
	s.SoundId, s.Looped, s.Volume = "rbxassetid://" .. SOUND.boltZap, true, 0
	s.RollOffMinDistance, s.RollOffMaxDistance, s.RollOffMode = 18, 220, Enum.RollOffMode.InverseTapered
	local eq = Instance.new("EqualizerSoundEffect")
	eq.LowGain, eq.MidGain, eq.HighGain, eq.Parent = -8, 0, 6, s
	s.Parent = a
	s:Play()
	local all, next = time + tail, 0
	FX.run(all, 0, function(q)
		local t = q * all
		if t < next then return end
		next = t + 0.03 + math.random() * 0.07
		local power = t < time and 0.5 + 0.5 * t / time or 1 - (t - time) / tail
		s.TimePosition = math.random() * 0.8
		s.PlaybackSpeed = 1.3 + math.random() * 1.1
		s.Volume = math.random() < 0.2 and 0 or volume * power * (0.5 + math.random() * 0.5)
	end, function() a:Destroy() end)
	Debris:AddItem(a, all + 1)
end

-- a light that is there for a moment
function FX.flash(pos, color, range, bright, time)
	local a = Instance.new("Attachment")
	a.WorldPosition = pos
	a.Parent = workspace.Terrain
	local l = Instance.new("PointLight")
	l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = color, range, bright, false, a
	FX.Tween(l, time, { Brightness = 0 })
	Debris:AddItem(a, time + 0.1)
end

function FX.shake(pos, power, time, delay)
	local cam = workspace.CurrentCamera
	FX.run(time, delay, function(q)
		local k = power * math.clamp(1 - (cam.CFrame.Position - pos).Magnitude / 90, 0, 1) * (1 - q) * (1 - q)
		local n = os.clock() * 38
		cam.CFrame *= CFrame.new(math.noise(n, 1) * k, math.noise(n, 7) * k, 0) * CFrame.Angles(0, 0, math.noise(n, 13) * k * 0.02)
	end)
end

FX.Tween = function(obj, t, props, style, dir)
	local tw = TweenService:Create(obj, TweenInfo.new(t, style or Enum.EasingStyle.Quad, dir or Enum.EasingDirection.Out), props)
	tw:Play()
	return tw
end

return FX
