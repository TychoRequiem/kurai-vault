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

	---------------------------------------------------------------- THUNDERBOLT: it gathers in the hand, a thin feeler comes down, then it strikes
	-- KuraiBolt2 2026-12-25: the owner did not like the old pictures. The discharge as an event: arcs round the hand; a leader in two steps; a white column for
	-- two pictures; two thinner strokes; the last one breaks into pieces that stay where they are. At the foot blades and arcs flash on and off, never burning;
	-- torn dust in the colour of the ground carries the end. Pictures: vfx-models/elemental-3d/bolt_v2_hard.py
	for k, id in { leadA = 102708448775690, leadB = 94611516768307, hitA = 77653854515430, hitB = 122475953097004, hitC = 107453542436536, bitA = 89919842544502, bitB = 100645201600453, bitC = 111298210484222, foot = 91518851131495, arcs = 89103096060693, hand = 112818571132340, dust = 112269383464744 } do FX.Sheet["b2" .. k] = "rbxassetid://" .. id end
	-- { from, till, picture }, seconds from the strike
	local COLUMN = { { -0.12, -0.06, "leadA" }, { -0.06, -0.015, "leadB" }, { 0, 0.055, "hitA" }, { 0.06, 0.105, "hitB" }, { 0.16, 0.205, "hitC" }, { 0.205, 0.245, "bitA" }, { 0.245, 0.285, "bitB" }, { 0.285, 0.325, "bitC" } }
	local BEAT, STEP = { 1, 1, 0.6, 0.5, 0.5, 0.38, 0, 0.38, 0.26, 0, 0.27, 0.14, 0, 0.16, 0, 0 }, 0.03 -- how bright the foot is, picture by picture

	View.Charge.Lightning_Spark = function(d)
		local hand = d.char:FindFirstChild("Right Arm") or d.char:FindFirstChild("RightHand")
		if not hand then return end
		local function at() return CFrame.new(hand.CFrame * V3(0, -hand.Size.Y / 2 - 0.1, 0)) end
		local host = FX.host(at(), Vector3.one * 0.2, d.time + 0.6)
		local e = shape(host, "b2hand", 4.4, d.time, 24, 0.9)
		e.Size = key({ 0, 0.9 }, { 0.5, 1.9 }, { 0.95, 2.2 }, { 1, 0 })
		e:Emit(1)
		local l = light(host, 8, 0)
		FX.sound(host.Position, "boltIn", 0.45, 1.1)
		FX.run(d.time, 0, function(q)
			host.CFrame = at()
			l.Brightness = 0.9 * q * r(0.4, 1)
		end, function() l:Destroy() end)
	end

	-- stones that fly up and fall; the bigger, the slower
	local ROCKS = { "chip0", "chip1", "chip3", "rubble0", "rubble3" }
	local function stones(flat, s, rock)
		for k = 1, rng:NextInteger(5, 7) do
			local big, a = r(0, 1) ^ 1.7, (k + r(-0.4, 0.4)) / 6 * math.pi * 2
			local p = FX.stone(ROCKS[rng:NextInteger(1, #ROCKS)])
			p.Size *= (0.25 + 0.5 * big) * s
			FX.skin(p, rock)
			local from, out, up = flat * V3(math.cos(a) * 1.4 * s, 0, math.sin(a) * 1.4 * s), V3(math.cos(a), 0, math.sin(a)) * r(7, 15) * s, r(17, 27) - 7 * big
			local axis, turn, full, air = rng:NextUnitVector(), r(6, 16), p.Size, 2 * up / 62
			FX.run(air + 0.28, 0, function(_, t)
				local f = math.min(t, air) -- lies still once it is down
				if t > air + 0.12 then p.Size = full * math.max(0.02, 1 - (t - air - 0.12) / 0.16) end
				p.CFrame = CFrame.new(from + out * f + V3(0, up * f - 31 * f * f + full.Y * 0.3, 0)) * CFrame.fromAxisAngle(axis, turn * f)
			end, function() p:Destroy() end)
		end
	end

	local warm = false -- Roblox only gets a picture ready once it is on the screen: the very first strike shows them all, unseen, during the warning
	View.Strike.Lightning_Spark = function(d)
		local flat, ground, rock = Kit.flatOn(d.at)
		local W, s = d.wait, d.radius / 7
		local host = FX.host(CFrame.new(ground), Vector3.one * 0.2, W + 2)
		local up = flat.UpVector -- built by hand: with the CFrame of flatOn itself Roblox does not draw a lying picture
		local floor = FX.host(CFrame.fromMatrix(ground + up * 0.25, up:Cross(Vector3.zAxis).Unit, up), Vector3.one * 0.2, W + 2)
		local glow = light(host, 22 * s, 0)
		-- lies on the ground
		local function laid(wide, life, rate)
			local e = shape(floor, "b2arcs", wide, life, rate, 0.3)
			e.Orientation, e.Speed, e.EmissionDirection, e.Rotation = Enum.ParticleOrientation.VelocityPerpendicular, NumberRange.new(0.02), Enum.NormalId.Top, NumberRange.new(-180, 180)
			return e
		end
		local tell = laid(7 * s, W, 14)
		tell.Transparency = key({ 0, 0.75 }, { 0.7, 0.1 }, { 1, 0 })
		tell:Emit(1)

		-- a beam for every picture, one shown at a time: a beam that changes its picture shows the old one for a moment
		local top, foot = Instance.new("Attachment"), Instance.new("Attachment")
		top.Position, foot.Position = V3(0, HIGH + 1.1 * s, 0), V3(0, 1.1 * s, 0) -- its end lies inside the crown
		top.Parent, foot.Parent = host, host
		local beams = {}
		for i, x in COLUMN do
			local b = Instance.new("Beam")
			b.Texture, b.TextureMode, b.TextureLength, b.TextureSpeed = FX.Sheet["b2" .. x[3]], Enum.TextureMode.Stretch, 1, 0
			b.LightInfluence, b.LightEmission, b.Brightness, b.Color, b.Transparency = 0, 0, 1.5, ColorSequence.new(Color3.new(1, 1, 1)), NumberSequence.new(0)
			b.Attachment0, b.Attachment1, b.FaceCamera, b.Segments, b.ZOffset, b.Enabled = top, foot, true, 1, 0, false
			b.Width0, b.Width1, b.Parent = BROAD * s, BROAD * s, host
			beams[i] = b
		end
		local last, beat, off, warming = 0, 0, false, not warm
		if warming then
			warm = true
			for _, b in beams do b.Transparency, b.Enabled = NumberSequence.new(0.995), true end
			for _, k in { "b2foot", "b2dust", "b2arcs" } do shape(host, k, 0.1, W, nil, 0):Emit(1) end
		end
		FX.run(W + 0.55, 0, function(_, t)
			if off then return end
			t -= W
			if t < 0 then glow.Brightness = 0.8 * (1 + t / W) ^ 2 * r(0.3, 1) end
			if warming and t > -0.15 then
				warming = false
				for _, b in beams do b.Transparency, b.Enabled = NumberSequence.new(0), false end
			end
			local now = 0
			for k, x in COLUMN do if t >= x[1] and t < x[2] then now = k end end
			if now > 3 and last < 3 then now = 3 end -- the peak is never skipped, however slow the computer
			if now ~= last then
				if last > 0 then beams[last].Enabled = false end
				if now > 0 then beams[now].Enabled = true end
				last = now
			end
			local n = t < 0 and 0 or math.min(16, t // STEP + 1)
			if n ~= beat then
				beat = n
				glow.Brightness = 3.2 * BEAT[n]
			end
		end, function() for _, b in beams do b:Destroy() end end)

		task.delay(W, function()
			if off then return end
			tell:Clear()
			-- blades and arcs, 16 pictures in 0.48 s
			local crown = 22 * s
			shape(FX.host(CFrame.new(ground + V3(0, 8.4 / 22 * crown, 0)), Vector3.one * 0.2, 1), "b2foot", crown, 16 * STEP, nil, 3):Emit(1)
			laid(20 * s, 16 * STEP):Emit(1)
			-- the dust: the ground itself, lit blue only while the strike lasts
			local pale = Kit.tone(rock):Lerp(Color3.new(1, 1, 1), 0.18)
			local grey = (pale.R + pale.G + pale.B) / 3
			local wide, tone = 19 * s, pale:Lerp(Color3.new(grey, grey, grey), 0.7)
			local cloud = FX.host(CFrame.new(ground + V3(0, 7.5 / 25 * wide + 0.7 * s, 0)), Vector3.one * 0.2, 1.4)
			local m = shape(cloud, "b2dust", wide, 0.88, nil, 0.6)
			m.LightInfluence, m.Brightness, m.FlipbookBlendFrames, m.Transparency = 0.75, 1.15, true, NumberSequence.new(0.05)
			m.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(120, 165, 255)), ColorSequenceKeypoint.new(0.1, tone:Lerp(C(90, 140, 255), 0.6)), ColorSequenceKeypoint.new(0.24, tone), ColorSequenceKeypoint.new(1, tone) })
			m:Emit(1)
			local spark = FX.flecks(host, { life = { 0.25, 0.7 }, speed = { 12, 30 }, size = 0.13 * s, pull = V3(0, -60, 0), drag = 1, spread = Vector2.new(70, 70), color = ColorSequence.new({ ColorSequenceKeypoint.new(0, BLUE.core), ColorSequenceKeypoint.new(0.5, C(118, 182, 255)), ColorSequenceKeypoint.new(1, BLUE.body) }) })
			spark.LightInfluence, spark.Brightness, spark.Squash = 0, 1.5, NumberSequence.new(1.6)
			spark:Emit(10)
			stones(flat, s, rock)
			FX.flash(ground + V3(0, 6, 0), BLUE.light, 30 * s, 3, 0.16)
			FX.shake(ground, 0.7, 0.3)
			FX.sound(ground, "boltHit", 0.95, 1)
		end)
		return { stop = function()
			off, glow.Brightness = true, 0
			tell:Clear()
			for _, b in beams do b.Enabled = false end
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
