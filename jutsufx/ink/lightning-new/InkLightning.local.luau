-- KuraiInkJutsu 2026-12-23: LIGHTNING, after the owner's own clips (Kurai.mp4, Skyfang.mp4): a white core, hard jagged arcs with a
-- glow, a new shape every few hundredths. Bright and short. No marks, cracks, rings or stones on the floor.
-- KuraiBlueBolt 2026-12-25: blue instead of yellow (owner). Colours only. Pictures: vfx-models/elemental-3d/bolt_src.py blue
local Debris = game:GetService("Debris")
return function(View)
	local FX, Kit = View.FX, View.Kit
	local V3, C = Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	-- KuraiBlueBolt: core and body are what you see on the screen; the pictures carry them already, the needle and the lamps take them from here
	local BLUE = { core = C(226, 241, 255), body = C(20, 88, 255), edge = C(8, 38, 190), light = C(110, 165, 255) }
	local BOLTS = { "bolt0", "bolt1", "bolt2", "bolt3", "boltGhost" }
	local HIGH, BROAD = 64, 16 -- studs that a bolt picture shows

	-- the yellow ones, same order: 134266954717537 131582739821031 75747991706010 75176145060003, 132366851104563,
	-- 90127916397270 114247857393709 71366223943095, 84930839213828 114149274087285 76356637861113
	for name, id in {
		bolt0 = "rbxassetid://125996386044177", bolt1 = "rbxassetid://134554312765735", bolt2 = "rbxassetid://99980137482309", bolt3 = "rbxassetid://119344490780905",
		boltGhost = "rbxassetid://135237798150137",
		boltBurst = "rbxassetid://107978254736278", boltArc = "rbxassetid://118575445919458", boltPop = "rbxassetid://111702978959642",
		boltFront = "rbxassetid://95849816226535", boltSide = "rbxassetid://103981806571824", boltQuarter = "rbxassetid://116721335129441",
	} do
		FX.Sheet[name] = id
	end

	local function key(...)
		local list = {}
		for _, k in { ... } do table.insert(list, NumberSequenceKeypoint.new(k[1], k[2])) end
		return NumberSequence.new(list)
	end
	local function light(parent, range, bright)
		local l = Instance.new("PointLight")
		l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = BLUE.light, range, bright, false, parent
		return l
	end
	-- one picture: how wide it is, seconds, pictures a second (nil = the strip once over its life). The pictures carry their own colours,
	-- turned back for the game's grading: only right at Brightness 1.5, LightEmission 0. An emitter's Size is half the width it draws.
	local function shape(host, kind, wide, life, rate, z)
		local e = FX.dust(host, kind, { fire = 1, life = { life, life }, speed = { 0, 0 }, size = { wide / 2, wide / 2 }, turn = 0, roll = 0, drag = 0, spread = Vector2.zero, z = z })
		e.LightEmission, e.Brightness, e.Transparency, e.LockedToPart = 0, 1.5, NumberSequence.new(0), true
		e.Size, e.FlipbookBlendFrames = NumberSequence.new(wide / 2), false
		-- KuraiSolidLook 2026-12-24: with the usual way of facing the camera a picture goes see-through where it touches a body; upright it stays whole
		e.Orientation = Enum.ParticleOrientation.FacingCameraWorldUp
		if rate then e.FlipbookMode, e.FlipbookFramerate, e.FlipbookStartRandom = Enum.ParticleFlipbookMode.Loop, NumberRange.new(rate), true end
		return e
	end
	-- loose arcs that jump about, one stroke each
	local function arcs(host, wide, rate)
		local e = shape(host, "boltArc", wide, 1, 0, 1.5)
		e.Lifetime, e.Size = NumberRange.new(0.05, 0.1), NumberSequence.new(wide * 0.42, wide * 0.12)
		e.Rotation, e.LockedToPart = NumberRange.new(-180, 180), false
		e.Shape, e.ShapeStyle = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
		e.Rate, e.Enabled = rate, true
		return e
	end
	-- a knot of lightning in the raised hand
	local function gather(d, wide, sound, dark)
		local hand = d.char:FindFirstChild("Right Arm") or d.char:FindFirstChild("RightHand")
		if not hand then return end
		local function at() return hand.CFrame * CFrame.new(0, -hand.Size.Y / 2 - 0.35, 0) end
		local host = FX.host(at(), Vector3.one * 0.2, d.time + 0.6)
		local e = shape(host, "boltFront", wide, d.time, 28, 0.8)
		e.Size = key({ 0, wide * 0.08 }, { 0.6, wide * 0.4 }, { 0.92, wide * 0.5 }, { 1, 0 })
		e:Emit(1)
		local l = light(host, 8, 0)
		FX.sound(host.Position, "boltIn", 0.45, sound)
		FX.run(d.time, 0, function(q)
			host.CFrame = at()
			l.Brightness = dark and 0 or 0.8 * q * r(0.6, 1)
		end, function() l:Destroy() end)
	end

	---------------------------------------------------------------- THUNDERBOLT: it gathers in the hand, then one brush stroke of ink and light is slammed down out of the sky
	-- KuraiInkThunder 2026-12-25: new from the ground up (owner: "from scratch, bigger and flashier"). Bright first (owner: no storm
	-- cloud, less darkness): a brush stroke of blue light in three dimensions round a white-hot line, only its torn edge is ink; roots of light stand up and jump outward in two
	-- pulses, a few dark strokes splash behind them; the blue stroke hangs, sparks run along it, it breaks up.
	-- Pictures: vfx-models/elemental-3d/lightning-new/game_tex.py, meshes and corner points: game_geo.py. Put together by build.py: change thunder.part.luau, not this
	for k, id in { p0 = "rbxasset://n2r/ink/p0_11.png", p1 = "rbxasset://n2r/ink/p1_11.png", p2 = "rbxasset://n2r/ink/p2_11.png", f0 = "rbxasset://n2r/ink/f0_11.png", f1 = "rbxasset://n2r/ink/f1_11.png", f2 = "rbxasset://n2r/ink/f2_11.png", glow = "rbxasset://n2r/ink/glow_11.png" } do FX.Sheet["ink_" .. k] = id end
	-- KuraiZonito: small pictures from the ZonitoVisuals library (origin: vfx-textures/zonito/used.md)
	FX.Sheet.zspark, FX.Sheet.zfog, FX.Sheet.zarc = "rbxassetid://16879603071", "rbxassetid://16509877465", "rbxassetid://139406395271055"
	local function strip(e, pic, life, size)
		e.Texture, e.FlipbookLayout, e.FlipbookMode = FX.Sheet[pic], Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
		e.Lifetime, e.Squash = NumberRange.new(life[1], life[2]), NumberSequence.new(pic == "zspark" and -0.8 or 0) -- long thin streaks
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, size, size * 0.4), NumberSequenceKeypoint.new(1, size * 0.8, size * 0.3) })
		e.LightInfluence = 0
		if pic == "zspark" then e.Rotation = NumberRange.new(-90) else e.Orientation, e.Rotation = Enum.ParticleOrientation.FacingCamera, NumberRange.new(-180, 180) end
	end
	local MID = { -- middle and size of every mesh
		crack0c = { V3(0.321, 33.014, -1.392), V3(34.412, 66.084, 17.755) },
		crack0h = { V3(0.297, 32.962, -1.404), V3(34.741, 66.492, 18.215) },
		crack1c = { V3(-0.515, 33.022, 0.753), V3(31.033, 66.123, 9.23) },
		crack1h = { V3(-0.5, 32.976, 0.72), V3(31.396, 66.524, 9.808) },
		crack2c = { V3(1.353, 33.02, 1.514), V3(39.474, 66.099, 11.55) },
		crack2h = { V3(1.347, 32.97, 1.328), V3(39.959, 66.506, 11.991) },
		root0c = { V3(-0.805, 5.695, 0.035), V3(17.403, 12.177, 16.241) },
		root0h = { V3(-0.774, 5.694, 0.073), V3(17.926, 12.652, 16.504) },
		root1c = { V3(0.08, 2.755, -0.405), V3(24.901, 7.278, 26.482) },
		root1h = { V3(0.13, 2.753, -0.405), V3(25.197, 7.712, 26.633) },
		root2c = { V3(0.876, 2.642, 0.919), V3(36.699, 6.735, 39.463) },
		root2h = { V3(0.854, 2.622, 0.905), V3(37.03, 7.065, 39.767) },
		arc0c = { V3(-0.001, 1.183, -0.303), V3(4.625, 2.394, 0.876) },
		arc0h = { V3(0.017, 1.193, -0.315), V3(4.799, 2.641, 1.025) },
		arc1c = { V3(-0.002, 1.031, -0.018), V3(3.819, 2.217, 1.028) },
		arc1h = { V3(0.029, 1.072, -0.03), V3(4.014, 2.411, 1.155) },
	}
	local SHAPES = {
		{ at = { V3(-8, 66, -4), V3(5.2, 30.5, 3), V3(-4, 19, -3.2), V3(2.9, 14.2, 2.2), V3(0, 0, 0) }, wide = { 5.2, 4.4, 3.3, 4.6 }, pic = "pppp", over = { 0.1, 0.32, 0.46, 0.02 }, fork = { { 2, V3(11, -5.2, 4), 2.3 }, { 3, V3(-11.5, -2.6, -5), 2.6 }, { 4, V3(9.6, 0.4, -4), 2.1 } } },
		{ at = { V3(8, 66, 3), V3(-1.8, 31, -3), V3(2.9, 25.2, 2.6), V3(-4.6, 8.8, -2.6), V3(0, 0, 0) }, wide = { 5.0, 3.4, 5.2, 3.8 }, pic = "pppp", over = { 0.1, 0.48, 0.3, 0.02 }, fork = { { 2, V3(-11, -3, 4), 2.4 }, { 3, V3(10.8, -5, -4.2), 2.4 }, { 4, V3(-10.2, 0.6, 4), 2.4 } } },
		{ at = { V3(-2, 66, -3), V3(-5.4, 28, 3), V3(4.7, 15.4, -3), V3(0.6, 11.2, 2.8), V3(0, 0, 0) }, wide = { 5.0, 5.0, 3.3, 4.2 }, pic = "pppp", over = { 0.08, 0.3, 0.5, 0.02 }, fork = { { 2, V3(-10.4, -5.6, -4), 2.3 }, { 3, V3(12, -1.4, 4), 2.7 }, { 4, V3(-9.6, 1.4, 4), 2.1 } } },
	}
	local MESH = { crack0c = "rbxasset://n2r/ink/crack0c_11.mesh", crack0h = "rbxasset://n2r/ink/crack0h_11.mesh", crack1c = "rbxasset://n2r/ink/crack1c_11.mesh", crack1h = "rbxasset://n2r/ink/crack1h_11.mesh", crack2c = "rbxasset://n2r/ink/crack2c_11.mesh", crack2h = "rbxasset://n2r/ink/crack2h_11.mesh", root0c = "rbxasset://n2r/ink/root0c_11.mesh", root0h = "rbxasset://n2r/ink/root0h_11.mesh", root1c = "rbxasset://n2r/ink/root1c_11.mesh", root1h = "rbxasset://n2r/ink/root1h_11.mesh", root2c = "rbxasset://n2r/ink/root2c_11.mesh", root2h = "rbxasset://n2r/ink/root2h_11.mesh", arc0c = "rbxasset://n2r/ink/arc0c_11.mesh", arc0h = "rbxasset://n2r/ink/arc0h_11.mesh", arc1c = "rbxasset://n2r/ink/arc1c_11.mesh", arc1h = "rbxasset://n2r/ink/arc1h_11.mesh" }
	local WHITE, PALE, EDGE = C(255, 255, 255), C(196, 226, 255), C(10, 84, 255)
	local AWAY, TAU = CFrame.new(0, -5000, 0), math.pi * 2

	-- the meshes: from InkParts if they are put there ("thunder_" + name), otherwise made once from their ids. c = the core, h = the same turned inside out: a crisp blue edge
	local made = {}
	task.spawn(function()
		for name, id in MESH do
			local p = FX.Parts:FindFirstChild("thunder_" .. name)
			if p then
				p = p:Clone()
			else
				local ok, new = pcall(function() return game:GetService("AssetService"):CreateMeshPartAsync(Content.fromUri(id), { CollisionFidelity = Enum.CollisionFidelity.Box, RenderFidelity = Enum.RenderFidelity.Precise }) end)
				p = ok and new or nil
			end
			if p then
				p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow, p.DoubleSided = true, false, false, false, false, false
				p.Material, p.Color = Enum.Material.Neon, name:sub(-1) == "c" and WHITE or EDGE
				made[name] = p
			end
		end
	end)
	-- core and edge as one thing. put(place, size) shows it, put() hides it
	local function line(name, parent)
		local two = {}
		for _, k in { "c", "h" } do
			local t = made[name .. k]
			if not t then return function() end, function() end end
			local p = t:Clone()
			p.CFrame, p.Parent = AWAY, parent
			two[p] = MID[name .. k]
		end
		return function(cf, size, stretch)
			for p, m in two do
				if not cf then p.CFrame = AWAY continue end
				local k = Vector3.new(size, size * (stretch or 1), size)
				p.Size, p.CFrame = m[2] * k, cf * CFrame.new(m[1] * k)
			end
		end, function(color)
			for p, m in two do if m == MID[name .. "c"] then p.Color = color end end
		end
	end
	local function stroke(host, pic)
		local b = Instance.new("Beam")
		b.Texture, b.TextureMode, b.TextureLength, b.TextureSpeed = FX.Sheet["ink_" .. pic .. 0], Enum.TextureMode.Stretch, 1, 0
		b.LightInfluence, b.LightEmission, b.Brightness, b.Color, b.Transparency = 0, 0, 1.5, ColorSequence.new(WHITE), NumberSequence.new(1)
		b.FaceCamera, b.Segments, b.ZOffset = true, 1, -1.2 -- a little behind the light
		local a, z = Instance.new("Attachment"), Instance.new("Attachment")
		a.Parent, z.Parent, b.Attachment0, b.Attachment1, b.Parent = host, host, a, z, host
		return { b = b, a = a, z = z, pic = pic, wear = 0, clear = 1 }
	end
	local function wear(k, n, clear)
		if n ~= k.wear then k.wear, k.b.Texture = n, FX.Sheet["ink_" .. k.pic .. n] end
		if clear ~= k.clear then k.clear, k.b.Transparency = clear, NumberSequence.new(clear) end
	end
	local function small(home)
		local put, tint = line(rng:NextNumber() < 0.5 and "arc0" or "arc1", home)
		return { put = put, tint = tint, next = 0 }
	end

	View.Charge.Lightning_Spark = function(d)
		local hand = d.char:FindFirstChild("Right Arm") or d.char:FindFirstChild("RightHand")
		if not hand then return end
		local function at() return hand.CFrame * V3(0, -hand.Size.Y / 2 - 0.25, 0) end
		local host = FX.host(CFrame.new(at()), Vector3.one * 0.2, d.time + 0.6)
		local wisps = {}
		for k = 1, 3 do
			local w = stroke(host, "f")
			w.b.Segments, w.tilt = 8, CFrame.Angles(r(-0.5, 0.5), 0, k * TAU / 3 + r(-0.3, 0.3))
			wisps[k] = w
		end
		local three = { small(host), small(host), small(host) }
		local l = light(host, 10, 0)
		FX.sound(host.Position, "boltIn", 0.45, 1.1)
		FX.run(d.time, 0, function(q, t)
			local p = at()
			host.CFrame = CFrame.new(p)
			for k, x in three do
				if t >= x.next then x.next, x.cf = t + r(0.05, 0.08), CFrame.Angles(r(0, TAU), r(0, TAU), r(0, TAU)) * CFrame.new(0, 0.15 + 0.35 * q, 0) end
				x.put(CFrame.new(p) * x.cf, 0.38 + 0.34 * q)
			end
			for k, x in wisps do
				local size, a = 0.65 + 0.9 * q, t * 13 + k * 2.1
				local turned = x.tilt * CFrame.Angles(0, a, 0)
				x.a.CFrame = turned * CFrame.new(0, 0, size) -- both ends lie on a circle, the curve follows it
				x.z.CFrame = turned * CFrame.Angles(0, 2.1, 0) * CFrame.new(0, 0, size)
				x.b.CurveSize0, x.b.CurveSize1, x.b.Width0, x.b.Width1 = size * 0.75, size * 0.75, 1.5 * size, 1.5 * size
				wear(x, 0, 0)
			end
			l.Brightness = 1.2 * q
		end, function() l:Destroy() for _, x in three do x.put() end for _, x in wisps do x.b:Destroy() end end)
	end

	local turn, warm = rng:NextInteger(1, 3), false
	View.Strike.Lightning_Spark = function(d)
		local _, ground = Kit.flatOn(d.at)
		local W, s = d.wait, d.radius / 7
		turn = turn % #SHAPES + 1
		local shape3 = SHAPES[turn]
		-- everyone sees it from its best side: the bends lie across your own view, each time a little turned
		local see = (workspace.CurrentCamera.CFrame.Position - ground) * V3(1, 0, 1)
		local cf = CFrame.lookAt(ground, ground - (see.Magnitude > 1 and see or V3(0, 0, 1))) * CFrame.Angles(0, r(-0.3, 0.3) + (rng:NextNumber() < 0.5 and math.pi or 0), 0)
		local function out(v) return cf * (v * s) end
		local host = FX.host(CFrame.new(ground), Vector3.one * 0.2, W + 1.9)
		local lamp = FX.host(CFrame.new(ground + V3(0, 5 * s, 0)), Vector3.one * 0.2, W + 1.6)
		local glow = light(lamp, math.min(60, 48 * s), 0)

		-- the stroke: corners at different depths, every piece turns to whoever looks
		local ink = {}
		for i = 1, 4 do
			local a, b = shape3.at[i], shape3.at[i + 1]
			local k = stroke(host, shape3.pic:sub(i, i))
			k.from, k.to, k.wide, k.t0, k.dt = a - (b - a).Unit * 1.3, b + (b - a) * shape3.over[i], shape3.wide[i] * 3.03, ({ -0.05, -0.03, -0.018, -0.01 })[i], 0.02
			k.old, k.turned = (i - 1) * 0.045, i == 1 -- the first one shows its fat end at the bend
			k.link = i == 2 or i == 3
			ink[i] = k
		end
		for _, f in shape3.fork do
			local k = stroke(host, "f")
			k.from, k.to, k.wide, k.t0, k.dt, k.old = shape3.at[f[1]] - f[2] * 0.08, shape3.at[f[1]] + f[2], f[3] * 2.7, -0.01, 0.03, 0.03
			table.insert(ink, k)
		end
		-- the splash: out of the foot, up and away on every side
		local a0 = r(0, TAU)
		for i = 1, 7 do
			local a, low = a0 + (i + r(-0.25, 0.25)) / 7 * TAU, i % 2 == 0
			local way = V3(math.cos(a), low and r(0.25, 0.5) or r(0.9, 2), math.sin(a)).Unit
			local k = stroke(host, "f")
			local long = low and r(12, 16) or r(10, 14)
			k.from, k.to, k.wide, k.t0, k.dt, k.old, k.fly = way * 0.8 + V3(0, 0.3, 0), way * long + V3(0, 0.3, 0), (low and r(1.2, 1.7) or r(1.5, 2.1)) * 3, 0, 0.07, -0.24, way
			k.b.Color = ColorSequence.new(C(212, 224, 255)) -- a little deeper than the bolt
			table.insert(ink, k)
		end
		local heart = shape(lamp, "ink_glow", 24 * s, 0.13, nil, 3)
		heart.FlipbookLayout, heart.Size, heart.Transparency = Enum.ParticleFlipbookLayout.None, key({ 0, 9 * s }, { 0.3, 12 * s }, { 1, 9 * s }), key({ 0, 0.3 }, { 0.6, 0.4 }, { 1, 1 })
		for _, k in ink do k.b.Width0, k.b.Width1 = k.wide * s, k.wide * s end

		local crack, tint = line("crack" .. (turn - 1), host)
		local root = { line("root0", host), (line("root1", host)), (line("root2", host)) }
		local spin = { CFrame.new(ground) * CFrame.Angles(0, r(0, TAU), 0), CFrame.new(ground) * CFrame.Angles(0, r(0, TAU), 0) }
		local run = {}
		for i = 1, 6 do run[i] = small(host) end
		if not warm then -- Roblox gets a picture ready only once it is on the screen: the first time all of them are there, unseen, during the warning
			warm = true
			for _, n in { "p1", "p2", "f1", "f2" } do
				local k = stroke(host, n:sub(1, 1))
				k.a.Position, k.z.Position, k.b.Width0, k.b.Width1 = V3(0, 1, 0), V3(0, 2, 0), 0.2, 0.2
				wear(k, tonumber(n:sub(2)), 0.99)
				task.delay(W, function() k.b.Enabled = false end)
			end
		end
		-- a small arc that stands on the ground, or one that runs along the black stroke
		local function stand(x, far, size)
			local a, q = r(0, TAU), far * math.sqrt(r(0.05, 1))
			x.put(CFrame.new(ground + V3(math.cos(a) * q, 0, math.sin(a) * q) * s) * CFrame.Angles(0, r(0, TAU), 0), size * s, r(1, 1.7))
		end
		local function along(x, t)
			local i = rng:NextInteger(1, 4)
			local a, b = out(shape3.at[i + 1]), out(i == 1 and shape3.at[2]:Lerp(shape3.at[1], 0.4) or shape3.at[i])
			local dir, p = (b - a).Unit, a:Lerp(b, r(0.12, 0.88))
			local side = dir:Cross(workspace.CurrentCamera.CFrame.Position - p).Unit * (rng:NextNumber() < 0.5 and 1 or -1)
			x.put(CFrame.fromMatrix(p + (workspace.CurrentCamera.CFrame.Position - p).Unit * 1.2 * s + side * r(-0.8, 0.5) * s, dir, side), r(0.9, 1.5) * s)
		end

		local off, stage, wide = false, 0, false
		FX.run(W + 1.25, 0, function(_, t)
			if off then return end
			t -= W
			if t < -0.08 then
				-- warning: small arcs stand up on the spot, more and more
				local q = 1 + t / W
				for i = 1, math.min(4, 2 + q * 3 // 1) do
					local x = run[i]
					if t + W >= x.next then x.next = t + W + r(0.07, 0.11) stand(x, 5.5, 0.6 + 0.6 * q) end
				end
				glow.Brightness = 0.9 * q * q
				return
			end
			for _, k in ink do
				local q = math.clamp((t - k.t0) / k.dt, 0, 1)
				if q <= 0 then continue end
				local age = t - k.old
				if age < 0.95 then
					local to = k.from:Lerp(k.to, 1 - (1 - q) ^ 2)
					local from = k.from
					if k.link then to += (k.to - k.from) * (t < 0.12 and 0 or age < 0.36 and 0.1 or 0.24) end -- its dry tail gets shorter: keep the strokes joined
					if k.fly then
						local z = math.max(0, t - 0.07)
						to += k.fly * 5 * z - V3(0, 9 * z * z, 0)
						from += k.fly * 6 * z
					end
					if k.turned then from, to = to, from end
					k.a.WorldPosition, k.z.WorldPosition = out(from), out(to)
				end
				wear(k, t < 0.12 and 0 or age < 0.36 and 1 or 2, age < 0.6 and 0 or math.min(1, math.floor((age - 0.6) / 0.3 * 8) / 8))
			end
			local now = t < 0 and 0 or t < 0.1 and 1 or t < 0.16 and 2 or t < 0.29 and 3 or 4
			if now ~= stage then
				stage = now
				for _, x in run do x.put() x.next = 0 end
				if now == 1 or now == 3 then
					tint(now == 1 and WHITE or PALE)
					crack(cf, s)
				else
					crack()
				end
			end
			if now == 1 then root[1](spin[1], s * (0.72 + 0.28 * math.min(1, t / 0.05))) elseif now >= 2 then root[1]() end
			if now == 3 then
				if t > 0.215 then crack() end
				root[2](spin[2], s * (0.66 + 0.34 * math.min(1, (t - 0.16) / 0.08)), t > 0.24 and 0.7 or 1)
			elseif now == 4 then
				root[2]()
			end
			-- the third pulse: thin arcs jump far out over the ground
			if t > 0.27 and t < 0.41 then
				wide = true
				root[3](spin[1], s * (0.68 + 0.32 * math.min(1, (t - 0.27) / 0.09)), t > 0.36 and 0.6 or 1)
			elseif wide then
				wide = false
				root[3]()
			end
			if now >= 2 then
				-- blue sparks still run along the black shape, two or three jump over the ground
				local left = t < 0.8 and math.ceil(6 * (1 - (t - 0.1) / 0.75)) or 0
				for i, x in run do
					if i > left then
						if x.next >= 0 then x.next = -1 x.put() end
					elseif x.next >= 0 and t >= x.next then
						x.next = t + r(0.06, 0.1)
						if i % 3 == 0 then stand(x, 13, r(0.7, 1.2)) else along(x, t) end
					end
				end
			end
			glow.Brightness = t < 0 and 0.4 or t < 0.1 and 2.3 or t < 0.16 and 2.3 - 23 * (t - 0.1) or t < 0.26 and 1.4 or math.max(0, 1.1 * (1 - (t - 0.26) / 0.6))
		end, function() glow.Brightness = 0 end)

		task.delay(W, function()
			if off then return end
			heart:Emit(1)
			task.delay(0.16, function() if heart.Parent and not off then heart:Emit(1) end end)
			local low = FX.host(CFrame.new(ground + V3(0, 0.6, 0)), V3(5, 0.4, 5) * s, 2)
			local drop = FX.flecks(low, { life = { 0.4, 0.8 }, speed = { 20 * s, 44 * s }, size = 0.3 * s, pull = V3(0, -62, 0), drag = 0.6, spread = Vector2.new(62, 62), color = ColorSequence.new(C(24, 92, 235)) })
			drop.LightInfluence, drop.Squash = 0, NumberSequence.new(1.5)
			drop:Emit(12)
			local spark = FX.flecks(low, { life = { 0.25, 0.65 }, speed = { 22 * s, 46 * s }, size = 0.2 * s, pull = V3(0, -60, 0), drag = 0.8, spread = Vector2.new(74, 74), color = ColorSequence.new({ ColorSequenceKeypoint.new(0, BLUE.core), ColorSequenceKeypoint.new(0.5, C(118, 182, 255)), ColorSequenceKeypoint.new(1, BLUE.body) }) })
			strip(spark, "zspark", { 0.5, 1.2 }, 1.7 * s) -- half of the strip is empty: seen half as long
			spark.Brightness = 1.9
			spark:Emit(26)
			local lift = Instance.new("Attachment") -- so high that the ground does not cut the pictures
			lift.Position, lift.Parent = V3(0, 2.6 * s, 0), low
			local dust = FX.dust(lift, "zfog", { life = { 0.7, 1.2 }, speed = { 22 * s, 48 * s }, size = { 5 * s, 8 * s }, turn = 180, roll = 30, drag = 4, pull = V3(0, 4, 0), spread = Vector2.new(6, 180), color = C(142, 146, 158), bright = 1, z = 1 })
			dust.EmissionDirection, dust.Transparency = Enum.NormalId.Front, key({ 0, 0.3 }, { 0.6, 0.45 }, { 1, 1 })
			dust:Emit(10) -- a low ring that rolls outward
			-- the stroke breaks up from top to bottom, twice: small arcs and blue flakes along its pieces
			local whole = FX.host(CFrame.new(ground + V3(0, 15 * s, 0)), V3(7, 28, 6) * s, 2.4)
			local bits = {}
			for k, x in { { C(170, 216, 255), 0.7, 9 }, { C(24, 92, 235), 0.6, 4 } } do
				local e = FX.flecks(whole, { life = { 0.35, 0.75 }, speed = { 1, 6 }, size = x[2] * s, pull = V3(0, -14, 0), drag = 1, spread = Vector2.new(180, 180), color = ColorSequence.new(x[1], k == 1 and BLUE.body or x[1]) })
				strip(e, k == 1 and "zarc" or "zspark", k == 1 and { 0.3, 0.6 } or { 0.6, 1.2 }, (k == 1 and 2.3 or 1.6) * s)
				e.Brightness = k == 1 and 2.2 or 1.2
				bits[e] = x[3]
			end
			for i = 1, 8 do
				task.delay(0.2 + 0.065 * i, function()
					if off or not whole.Parent then return end
					local k = (i - 1) % 4 + 1
					local from, to = out(k == 1 and shape3.at[2]:Lerp(shape3.at[1], 0.6) or shape3.at[k]), out(shape3.at[k + 1])
					whole.Size, whole.CFrame = V3(3.4 * s, (to - from).Magnitude, 3.4 * s), CFrame.lookAt((from + to) / 2, to) * CFrame.Angles(math.pi / 2, 0, 0)
					for e, n in bits do e:Emit(n) end
				end)
			end
			FX.shake(ground, 0.8, 0.32)
			FX.sound(ground, "boltHit", 0.95, 1)
		end)
		return { stop = function()
			off, glow.Brightness = true, 0
			heart:Clear()
			for _, k in ink do k.b.Enabled = false end
			for _, x in run do x.put() end
			crack() root[1]() root[2]() root[3]()
		end }
	end

	---------------------------------------------------------------- FORKED BOLT: one thin bolt from the hand that splits; four shapes, then its core fades
	View.Charge.Lightning_Fork = function(d) gather(d, 3, 1.3) end

	View.Hit.Lightning_Fork = function(d)
		local hand = d.char and (d.char:FindFirstChild("Right Arm") or d.char:FindFirstChild("RightHand"))
		local from = hand and hand.CFrame * V3(0, -hand.Size.Y / 2 - 0.35, 0) or d.from
		local near, way = math.huge, Vector3.zero
		for _, e in d.ends do
			near = math.min(near, (e.at - from).Magnitude)
			way += (e.at - from).Unit
		end
		local split = from + way.Unit * near * 0.42 + V3(0, near * 0.02, 0)
		local host = FX.host(CFrame.new(split), Vector3.one * 0.2, 1.2)
		local function point(at)
			local a = Instance.new("Attachment")
			a.Parent, a.WorldPosition = host, at
			return a
		end
		local fork, beams = point(split), {}
		local function line(a, b, wide, thin)
			local x = Instance.new("Beam")
			x.TextureMode, x.TextureLength, x.TextureSpeed = Enum.TextureMode.Stretch, 1, 0
			x.LightInfluence, x.LightEmission, x.Brightness, x.Color = 0, 0, 1.5, ColorSequence.new(Color3.new(1, 1, 1))
			x.Attachment0, x.Attachment1, x.FaceCamera, x.Segments, x.ZOffset = a, b, true, 1, 1.5
			x.Width0, x.Width1, x.Parent = wide, thin, host
			table.insert(beams, x)
		end
		-- a picture is faint at its first end and bright at its second: the bright ends meet in the fork, under a small knot
		line(point(from:Lerp(split, -0.12)), fork, 5, 5)
		for _, e in d.ends do line(point(e.hit and split:Lerp(e.at, 1.1) or e.at), fork, e.hit and 4.4 or 1.5, 4.4) end
		shape(host, "boltFront", 2.4, 0.26, 28, 2.5):Emit(1)
		local last
		FX.run(0.36, 0, function(_, t)
			local now = math.min(5, math.floor(t / 0.06) + 1)
			if now ~= last then
				last = now
				for i, x in beams do x.Texture = FX.Sheet[now == 5 and "boltGhost" or BOLTS[(now + i) % 4 + 1]] end
			end
			if now == 5 then
				local clear = NumberSequence.new(math.clamp((t - 0.24) / 0.12, 0, 1))
				for _, x in beams do x.Transparency = clear end
			end
		end, function() for _, x in beams do x:Destroy() end end)
		for _, e in d.ends do
			if e.hit then shape(FX.host(CFrame.new(e.at), Vector3.one * 0.2, 1), "boltPop", 6, 0.4, nil, 3):Emit(1) end
		end
		FX.flash(split, BLUE.light, 18, 2, 0.2)
		FX.shake(d.ends[1].at, 0.3, 0.2)
		FX.sound(split, "boltHit", 0.65, 1.7)
	end

	---------------------------------------------------------------- THUNDER NEEDLE: one straight, thin needle of light, gone almost as soon as it is thrown
	-- KuraiNeedle 2026-12-24. No jagged arcs in flight (that is Forked Bolt) and no knot (Storm Pearl). No light on the floor.
	View.Charge.Lightning_Needle = function(d) gather(d, 2, 1.7, true) end

	View.Fly.Lightning_Needle = function(d)
		local life, long = d.range / d.speed + 1, 11
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 1)
		local tail, tip = Instance.new("Attachment"), Instance.new("Attachment")
		tail.Parent, tip.Parent = host, host
		for n, o in { { 1.6, ColorSequence.new(BLUE.edge, BLUE.body), 0, 0 }, { 0.6, ColorSequence.new(BLUE.core), 0, 0.3 } } do
			local b = Instance.new("Beam")
			b.Texture, b.TextureMode, b.TextureLength, b.TextureSpeed = FX.Sheet.fleck, Enum.TextureMode.Stretch, 1, 0
			b.LightInfluence, b.LightEmission, b.Brightness, b.Color, b.Transparency = 0, o[4], 1.8, o[2], NumberSequence.new(o[3])
			b.Attachment0, b.Attachment1, b.FaceCamera, b.Segments, b.ZOffset = tail, tip, true, 1, 1.5 + n * 0.1
			b.Width0, b.Width1, b.Parent = o[1] * 0.35, o[1], host
		end
		local far = 0
		local function put(at, back)
			tip.WorldPosition, tail.WorldPosition = at, at - d.dir * back
		end
		put(d.from, 0.5)
		FX.sound(d.from, "boltIn", 0.5, 2)
		return Kit.flight(d, life, function(at)
			far = (at - d.from).Magnitude
			put(at, math.min(long, far + 1))
		end, function(at)
			-- it runs into the body, then one tiny flash
			far = math.min(long, (at - d.from).Magnitude + 1)
			FX.run(0.05, 0, function(q) put(at, far * (1 - q)) end, function()
				host:Destroy()
				shape(FX.host(CFrame.new(at), Vector3.one * 0.2, 0.8), "boltPop", 4.2, 0.3, nil, 3):Emit(1)
				FX.shake(at, 0.12, 0.12)
				FX.sound(at, "boltHit", 0.45, 1.9)
			end)
		end)
	end

	---------------------------------------------------------------- STORM PEARL: a knot of lightning, thrown by hand
	View.Charge.Lightning_Pearl = function(d) gather(d, 4.4, 1.35) end

	local LAID = NumberRange.new(-90) -- pictures along the flight lie on their side
	View.Fly.Lightning_Pearl = function(d)
		local life, k = d.range / d.speed + 1, d.size / 2.6
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 2)
		-- from the side with arcs that trail, at an angle, and head on; only the one that fits the camera shows, turned to it
		local views = {}
		for n, o in { { "boltSide", 8, 1.9 }, { "boltQuarter", 8, 1.9 }, { "boltFront", 6.4, 0 } } do
			local at = Instance.new("Attachment")
			at.Parent = host
			local e = shape(at, o[1], o[2] * k, life, 30, 2 + n * 0.1)
			e.Orientation, e.Speed, e.Rotation = Enum.ParticleOrientation.VelocityParallel, NumberRange.new(0.02), LAID
			views[n] = { at = at, e = e, low = o[3] * k, clear = -1 }
		end
		local back = -d.dir
		local function face(pos)
			local see = pos - workspace.CurrentCamera.CFrame.Position
			see = see.Magnitude > 0.1 and see.Unit or d.dir
			local flat = -d.dir + see * d.dir:Dot(see)
			if flat.Magnitude > 0.12 then back = flat.Unit end
			local right, on = back:Cross(see), math.abs(d.dir:Dot(see))
			local best = on < 0.6 and 1 or on < 0.93 and 2 or 3
			for n, v in views do
				v.at.CFrame = CFrame.fromMatrix(back * v.low, right.Magnitude > 0.01 and right.Unit or Vector3.xAxis, back)
				local clear = n == best and 0 or 1
				if clear ~= v.clear then v.clear, v.e.Transparency = clear, NumberSequence.new(clear) end
			end
		end
		face(d.from)
		for _, v in views do v.e:Emit(1) end
		local l = light(host, 10, 0.8)
		FX.sound(d.from, "boltIn", 0.55, 1.5)
		return Kit.flight(d, life, function(at)
			host.CFrame = CFrame.new(at)
			face(at)
			l.Brightness = r(0.5, 0.9)
		end, function(pos)
			for _, v in views do v.e:Destroy() end
			l:Destroy()
			Debris:AddItem(host, 0.1)
			local at = FX.host(CFrame.new(pos), Vector3.one * 0.2, 1.2)
			shape(at, "boltPop", 11 * k, 0.5, nil, 3):Emit(1)
			FX.flash(pos, BLUE.light, 18, 2.4, 0.2)
			FX.shake(pos, 0.3, 0.2)
			FX.sound(pos, "boltHit", 0.55, 1.45)
		end)
	end
end
