-- KuraiInkJutsu 2026-12-23: LIGHTNING, after the owner's own clips (Kurai.mp4, Skyfang.mp4): a white core, hard jagged arcs with a
-- glow, a new shape every few hundredths. Bright and short. No marks, cracks, rings or stones on the floor.
-- KuraiBlueBolt 2026-12-25: blue instead of yellow (owner). Colours only. Pictures: vfx-models/elemental-3d/bolt_src.py blue
return function(View)
	local FX, Kit = View.FX, View.Kit
	local V3, C = Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	-- KuraiBlueBolt: core and body are what you see on the screen; the pictures carry them already, the needle and the lamps take them from here
	local BLUE = { core = C(226, 241, 255), body = C(20, 88, 255), edge = C(8, 38, 190), light = C(110, 165, 255) }
	local HIGH, BROAD = 64, 16 -- studs that a bolt picture shows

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
	---------------------------------------------------------------- THUNDERBOLT: it gathers in the hand, a faint feeler comes down, then it strikes
	-- KuraiRealLightning 2026-12-25 (owner: "a bit of both", real and anime): the paths, fine branches and the discharge over the ground come from a simulated
	-- discharge, with bold anime strokes over them: vfx-models/elemental-3d/real-lightning/both.py. Every flash is another bolt; the last one cools down.
	for name, id in { rbolt0 = "rbxassetid://83273988809908", rbolt1 = "rbxassetid://123965779966984", rbolt2 = "rbxassetid://77176908231786", rcore0 = "rbxassetid://136319944088477", rcore1 = "rbxassetid://115427687280455", rember0 = "rbxassetid://117946637950122", rember1 = "rbxassetid://109897813716501", rground = "rbxassetid://110261162381426", rcrown = "rbxassetid://111850123282574" } do FX.Sheet[name] = id end
	FX.Sheet.zspark, FX.Sheet.zfog = "rbxassetid://16879603071", "rbxassetid://16509877465" -- ZonitoVisuals, see vfx-textures/zonito/used.md
	local AIR = C(150, 184, 255) -- what its light does to the world
	-- KuraiThunderAfter 2026-12-25 (owner: "make it smaller"): BIG scales bolt, crown, flash, lamp, splinters and smoke together. The discharge flat on the
	-- ground keeps its width, that is the hit area. The top thins out, so from far away it does not start as if cut off.
	local BIG = 0.65
	local TALL = HIGH * BIG

	-- the feet of the arcs stand at four fifths of their picture
	local function knots(host, wide, rate)
		local e = shape(host, "rcrown", wide, 1, 0, 1.6)
		e.Lifetime, e.LightEmission = NumberRange.new(0.05, 0.09), 0.2
		if rate then e.Rate, e.Enabled = rate, true end
		return e
	end

	View.Charge.Lightning_Spark = function(d)
		local hand = d.char:FindFirstChild("Right Arm") or d.char:FindFirstChild("RightHand")
		if not hand then return end
		local function at() return hand.CFrame * CFrame.new(0, -hand.Size.Y / 2 - 0.25, 0) end
		local host = FX.host(at(), Vector3.one * 0.2, d.time + 0.6)
		local e = knots(host, 2.6, 0)
		e.Enabled, e.LockedToPart, e.Rotation = true, true, NumberRange.new(-180, 180)
		local heart = shape(host, "f9glow", 1, d.time, nil, 1.2)
		heart.FlipbookLayout, heart.Color, heart.LightEmission = Enum.ParticleFlipbookLayout.None, ColorSequence.new(C(170, 200, 255)), 1
		heart.Size = key({ 0, 0.1 }, { 0.9, 0.9 }, { 1, 0 })
		heart:Emit(1)
		local l = light(host, 9, 0)
		l.Color = AIR
		FX.sound(host.Position, "boltCoil", 1.6, 0.9, 0.13, d.time, 0.5, d.time * 0.6) -- KuraiSparks 2026-12-25: swells, and rings on after the strike
		FX.crackle(host.Position, d.time, 0.6, 2.2)
		FX.run(d.time, 0, function(q)
			host.CFrame = at()
			e.Rate = 10 + 26 * q
			l.Brightness = 1.4 * q * r(0.4, 1)
		end, function()
			e.Enabled = false
			l:Destroy()
		end)
	end

	-- when the channel lights up again, and how bright: { seconds after the strike, 0..1 }
	local STROKES = { { 0, 1 }, { 0.08, 0.7 }, { 0.15, 1 } }
	local function power(t)
		local p = 0
		for _, s in STROKES do
			if t >= s[1] then p = math.max(p, s[2] * math.exp(-math.max(t - s[1] - 0.02, 0) / 0.032)) end
		end
		return p
	end

	-- What stays after the strike (owner's video "for lightning"): arcs that still leap over the ground, fewer and thinner every time, and a few stones that
	-- fly out with a blue thread behind them. One entry in the loop the bolt uses already; everything is gone 1.35 s after the strike.
	-- { seconds after the strike, how long it stays, how big }
	local LEAPS = { { 0.2, 0.06, 1 }, { 0.26, 0.05, 1 }, { 0.32, 0.06, 0.92 }, { 0.4, 0.05, 0.9 }, { 0.46, 0.14, 0.85 }, { 0.56, 0.05, 0.78 }, { 0.66, 0.06, 0.7 }, { 0.78, 0.13, 0.62 }, { 0.93, 0.05, 0.52 }, { 1.1, 0.06, 0.42 } }
	local STONES = { "chip0", "chip1", "chip3", "rubble0", "rubble3" }
	local THREAD = ColorSequence.new(C(96, 156, 255), C(28, 84, 255))
	local FALL = 44
	-- KuraiThunderSlope 2026-12-25: tilt = how the ground leans at the strike (nothing at all on level ground). Discharge and arcs lie along it, the stones
	-- come down on it.
	local function after(ground, s, rock, stopped, tilt)
		local up = tilt.UpVector
		local host = FX.host(CFrame.new(ground) * tilt, Vector3.one * 0.2, 1.5)
		local lamp = light(host, 11 * s, 0)
		lamp.Color = AIR
		local hops = {}
		for k = 1, 3 do
			local b, a0, a1 = Instance.new("Beam"), Instance.new("Attachment"), Instance.new("Attachment")
			a0.Parent, a1.Parent = host, host
			b.Texture, b.TextureMode, b.TextureSpeed, b.FaceCamera, b.Segments, b.ZOffset = FX.Sheet["rcore" .. k % 2], Enum.TextureMode.Wrap, 0, true, 10, 0.7
			b.LightInfluence, b.LightEmission, b.Brightness, b.Transparency = 0, 0.15, 1.6, key({ 0, 1 }, { 0.14, 0 }, { 0.8, 0.05 }, { 1, 1 })
			b.Attachment0, b.Attachment1, b.Enabled, b.Parent = a0, a1, false, host
			hops[k] = { beam = b, from = a0, to = a1, till = 0 }
		end
		local tuft = FX.host(CFrame.new(ground), Vector3.one * 0.2, 1.5)
		local tufts = knots(tuft, 1)
		tufts.LockedToPart = false
		-- from one place in the hit area to another one near it, in a low bow
		local function leap(h, big, bush)
			local a, far = r(0, 6.283), r(1.2, 4.6) * s
			local p = V3(math.cos(a), 0, math.sin(a)) * far
			local turn = a + 1.57 + r(-0.9, 0.9) * (far > 3 * s and -1 or 1)
			local d = V3(math.cos(turn), 0, math.sin(turn))
			local q = p + d * r(3, 4.6) * s * big
			if q.Magnitude > 6 * s then q = q.Unit * 6 * s end
			d = (q - p).Unit
			local long, side, rise = (q - p).Magnitude, d:Cross(Vector3.yAxis), Vector3.yAxis * r(0.7, 1.3)
			h.from.CFrame, h.to.CFrame = CFrame.fromMatrix(p, (d + rise).Unit, side), CFrame.fromMatrix(q, (d - rise).Unit, side)
			local b, wide = h.beam, 8.5 * s * big
			b.CurveSize0, b.CurveSize1, b.Width0, b.Width1, b.TextureLength = long * 0.4, long * 0.4, wide, wide * 0.7, wide * 2
			b:SetTextureOffset(r(0, 1))
			b.Enabled = true
			if not bush then return end
			local w = 3.4 * s * big
			tuft.CFrame = CFrame.new(ground + tilt * (p + V3(0, 0.3 * w, 0)))
			tufts.Size = NumberSequence.new(w / 2)
			tufts:Emit(1)
		end
		local stones, first = {}, r(0, 6.283)
		for k = 1, 4 do
			local a = first + (k + r(-0.3, 0.3)) * 1.571
			local out, p = V3(math.cos(a), 0, math.sin(a)), FX.stone(STONES[rng:NextInteger(1, #STONES)])
			p.Size *= r(0.24, 0.36) * math.min(s, 1.5)
			p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
			FX.skin(p, rock)
			local it = { part = p, full = p.Size, at = ground + tilt * (out * 0.7 * s + V3(0, 0.4, 0)), go = tilt * (out * r(4.5, 7) * s) + V3(0, r(12, 17), 0), axis = rng:NextUnitVector(), spin = r(8, 15) }
			-- where it comes down: a look at the ground there from well above the slope, a small hop, then it lies still. Something high in the way
			-- (a wall, a step): it stays short of it
			local rise, pull = it.go:Dot(up), FALL * up.Y
			local rough, step = rise * 2 / pull, 0
			for try = 1, 2 do
				local near = it.at + it.go * rough - V3(0, FALL / 2 * rough * rough, 0)
				local _, land = Kit.flatOn(near, 6)
				step = (land - ground):Dot(up) / up.Y
				if step <= 1.5 then break end
				step = 0
				if try == 1 then it.go = up * rise + (it.go - up * rise) * 0.3 end
			end
			local drop = (it.at - ground):Dot(up) - step * up.Y - p.Size.Y * 0.3
			it.t1 = (rise + math.sqrt(math.max(rise ^ 2 + 2 * pull * drop, 0))) / pull
			it.up = 0.26 * (pull * it.t1 - rise)
			it.t2 = 2 * it.up / pull
			it.slide = (it.go - up * rise - V3(0, FALL, 0) * it.t1 + up * pull * it.t1) * 0.4
			p.CFrame = CFrame.new(it.at)
			local t0, t1, trail = Instance.new("Attachment"), Instance.new("Attachment"), Instance.new("Trail")
			t0.Position, t1.Position, t0.Parent, t1.Parent = V3(0, 0.065, 0), V3(0, -0.065, 0), p, p
			trail.Attachment0, trail.Attachment1, trail.FaceCamera, trail.Lifetime, trail.MinLength = t0, t1, true, 0.22, 0.05
			trail.Color, trail.Transparency, trail.WidthScale = THREAD, key({ 0, 0.15 }, { 0.5, 0.45 }, { 1, 1 }), key({ 0, 1 }, { 1, 0.2 })
			trail.LightInfluence, trail.LightEmission, trail.Brightness, trail.Parent = 0, 0.1, 1.5, p
			it.trail = trail
			table.insert(stones, it)
		end
		local n = 1
		FX.run(1.35, 0, function(_, t)
			local dead = stopped()
			for _, h in hops do
				if h.beam.Enabled and (t >= h.till or dead) then h.beam.Enabled, lamp.Brightness = false, 0 end
			end
			local x = LEAPS[n]
			if x and t >= x[1] and not dead then
				local h = hops[(n - 1) % 3 + 1]
				h.till = t + x[2]
				leap(h, x[3], n % 2 == 1)
				lamp.Brightness = 1.3 * x[3]
				n += 1
			end
			for _, it in stones do
				local b = math.min(t, it.t1)
				local pos = it.at + it.go * b - V3(0, FALL / 2 * b * b, 0)
				local e = math.clamp(t - it.t1, 0, it.t2)
				if e > 0 then
					pos += it.slide * e + up * (it.up * e - FALL * up.Y / 2 * e * e)
					it.trail.Enabled = false
				end
				if t > 1.1 then it.part.Size = it.full * math.max(0.02, 1 - (t - 1.1) / 0.22) end
				it.part.CFrame = CFrame.new(pos) * CFrame.fromAxisAngle(it.axis, it.spin * (b + 0.5 * e))
			end
		end, function() for _, it in stones do it.part:Destroy() end end)
	end

	View.Strike.Lightning_Spark = function(d)
		local lie, ground, rock = Kit.flatOn(d.at)
		local up = lie.UpVector
		local tilt = up.Y < 0.9998 and up.Y > 0.3 and CFrame.fromAxisAngle(Vector3.yAxis:Cross(up).Unit, math.acos(up.Y)) or CFrame.identity
		local W, s = d.wait, d.radius / 7
		-- small arcs over the spot, more and more of them
		local spot = FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.9 * s * BIG, 0), V3(5, 0.2, 5) * s, W + 1.6)
		local tell = knots(spot, 3 * s * BIG, 8)
		tell.LockedToPart, tell.Shape, tell.ShapeStyle = false, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
		local glow = light(spot, 12 * s * BIG, 0)
		glow.Color = AIR

		local host = FX.host(CFrame.new(ground), Vector3.one * 0.2, W + 1.6)
		local function point(y)
			local a = Instance.new("Attachment")
			a.Position, a.Parent = V3(0, y, 0), host
			return a
		end
		local foot, top, tip = point(-0.3), point(TALL), point(TALL - 1)
		local last = rng:NextInteger(0, 1) -- the bolt that stays
		local first, second = 2, 1 - last
		if rng:NextInteger(1, 2) == 1 then first, second = second, first end
		local function beam(name, to, z)
			local b = Instance.new("Beam")
			b.Texture, b.TextureMode, b.TextureLength, b.TextureSpeed = FX.Sheet[name], Enum.TextureMode.Stretch, 1, 0
			b.LightInfluence, b.LightEmission, b.Brightness, b.Color = 0, 0.15, 1.6, ColorSequence.new(Color3.new(1, 1, 1))
			b.Attachment0, b.Attachment1, b.FaceCamera, b.Segments, b.ZOffset = top, to, true, 12, z
			b.Width0, b.Width1, b.Transparency, b.Enabled, b.Parent = TALL / 2, TALL / 2, NumberSequence.new(1), false, host
			return b
		end
		local feel, core, ember = beam("rcore" .. last, tip, 1.4), beam("rcore" .. last, foot, 1.6), beam("rember" .. last, foot, 1.55)
		-- { from, till, beam }
		local PLAN = { { 0, 0.062, beam("rbolt" .. first, foot, 1.5) }, { 0.08, 0.13, beam("rbolt" .. second, foot, 1.5) }, { 0.15, 0.245, beam("rbolt" .. last, foot, 1.5) } }
		feel.TextureMode, feel.TextureLength, feel.Brightness = Enum.TextureMode.Wrap, TALL, 0.8
		local beams = { feel, core, ember, PLAN[1][3], PLAN[2][3], PLAN[3][3] }
		local function show(b, much, long)
			b.Enabled = much > 0.01
			if not b.Enabled then return end
			local c, thin = 1 - math.min(much, 1), math.min(0.3 * TALL / (long or TALL), 0.9)
			b.Transparency = key({ 0, 1 }, { thin / 2, 1 - 0.4 * (1 - c) }, { thin, c }, { 1, c })
		end
		local off
		FX.run(W + 0.75, 0, function(_, t)
			if off then return end
			local g = t - W
			if g < 0 then
				tell.Rate, glow.Brightness = 8 + 26 * t / W, 1.6 * (t / W) ^ 2 * r(0.4, 1)
				-- the feeler: grows down from the sky in a tenth of a second
				local q = (g + 0.1) / 0.1
				if q > 0 then
					q = math.max(q, 0.03)
					tip.Position = V3(0, TALL * (1 - q), 0)
					show(feel, 0.55 * r(0.6, 1), TALL * q)
				end
				return
			end
			show(feel, 0)
			local p = power(g)
			for k, x in PLAN do show(x[3], g >= x[1] and g < x[2] and (k == 3 and 1 - FX.ss(0.2, 0.245, g) or 1) or 0) end
			show(core, g > 0.2 and 1 - FX.ss(0.3, 0.44, g) or 0)
			show(ember, FX.ss(0.3, 0.38, g) * (1 - FX.ss(0.44, 0.74, g)))
			glow.Brightness = 3.6 * p
		end, function() for _, b in beams do b:Destroy() end end)

		task.delay(W, function()
			if off then return end
			tell.Enabled = false
			glow.Range = 58 * BIG
			-- the discharge that creeps over the ground, flat on it, no wider than what it hits; lighter than the bolt
			local wide = 15.4 * s
			local flat = shape(FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.16, 0), Vector3.one * 0.2, 1.4), "rground", wide, 0.4, nil, 0.2)
			flat.FlipbookLayout, flat.FlipbookBlendFrames = Enum.ParticleFlipbookLayout.Grid2x2, true
			flat.Orientation, flat.Speed, flat.EmissionDirection = Enum.ParticleOrientation.VelocityPerpendicular, NumberRange.new(0.01), Enum.NormalId.Top
			flat.Brightness = 1.9
			flat.LightEmission, flat.Rotation, flat.Transparency = 0.3, NumberRange.new(-180, 180), key({ 0, 0.2 }, { 0.7, 0.3 }, { 1, 1 })
			flat:Emit(1)
			-- arcs that leap up round the foot, new ones with every stroke
			local arc = 15 * s * BIG
			local up = knots(FX.host(CFrame.new(ground + V3(0, arc * 0.3, 0)), Vector3.one * 0.2, 1.4), arc)
			for k, x in STROKES do task.delay(x[1], function() if up.Parent then up:Emit(2) end end) end
			-- the white heart where it stands
			local host2 = FX.host(CFrame.new(ground + V3(0, 1.1 * s * BIG, 0)), Vector3.one * 0.2, 1.6)
			local heart = shape(host2, "f9glow", 1, 0.3, nil, 2.4)
			heart.FlipbookLayout, heart.Color, heart.LightEmission, heart.Brightness = Enum.ParticleFlipbookLayout.None, ColorSequence.new(C(186, 210, 255)), 1, 2
			heart.Size, heart.Transparency = key({ 0, 5.5 * s * BIG }, { 0.3, 4 * s * BIG }, { 1, 1.5 * s * BIG }), key({ 0, 0 }, { 0.5, 0.35 }, { 1, 1 })
			heart:Emit(1)
			-- hot splinters that fly off and break up
			local bits = FX.flecks(host2, { life = { 0.5, 1.15 }, speed = { 16 * BIG, 40 * BIG }, size = 0.34, spread = Vector2.new(75, 75), drag = 1.6, pull = V3(0, -46 * BIG, 0) })
			bits.Texture, bits.FlipbookLayout, bits.FlipbookMode = FX.Sheet.zspark, Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
			bits.Rotation, bits.Squash, bits.LightEmission, bits.Brightness, bits.ZOffset = NumberRange.new(-90), NumberSequence.new(0), 1, 4, 1
			bits.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(255, 255, 255)), ColorSequenceKeypoint.new(0.2, C(196, 218, 255)), ColorSequenceKeypoint.new(0.5, C(84, 134, 255)), ColorSequenceKeypoint.new(1, C(30, 50, 140)) })
			bits.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.5 * BIG, 0.24 * BIG), NumberSequenceKeypoint.new(1, 0.36 * BIG, 0.14 * BIG) })
			bits:Emit(14)
			-- a little thin dark smoke that stays low
			task.delay(0.12, function()
				if off then return end
				local fog = shape(FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 1.2 * s, 0), V3(4.6 * s, 0.4, 4.6 * s), 1.46), "zfog", 1, 1.4, nil, 0.4)
				fog.Shape, fog.ShapeStyle = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
				fog.Color, fog.LightInfluence, fog.Brightness = ColorSequence.new(C(66, 62, 60)), 1, 1
				fog.Size, fog.Transparency = key({ 0, 1.4 * s }, { 0.25, 2.6 * s }, { 1, 3.6 * s }), key({ 0, 0.8 }, { 0.2, 0.25 }, { 0.6, 0.45 }, { 1, 1 })
				fog.Rotation, fog.Acceleration, fog.LockedToPart = NumberRange.new(-180, 180), V3(0, 1, 0), false
				fog:Emit(3)
			end)
			after(ground, s, rock, function() return off end, tilt)
			FX.shake(ground, 0.8, 0.32)
			-- KuraiThunderSound: a dry crack, thunder under it, then a faint coil for the arcs that still leap
			-- KuraiBoom 2026-12-25 (SmexyWaffles: "more boomier and loud"): deeper, longer, louder, and a very low layer under it
			FX.sound(ground, "boltCrack", 1.2, 0.65, 0.03, 0.07, 0.18, nil, 4)
			FX.sound(ground, "boltThunder", 1.5, 0.65, 0.574, 0.5, 1.7, nil, 8)
			FX.sound(ground, "boltThunder", 1.3, 0.42, 0.574, 0.35, 1.9, nil, 10)
			task.delay(0.2, function()
				if not off then FX.sound(ground, "boltCoil", 0.26, 1, 0.95, 0.4, 0.55, 0.05) end
			end)
		end)
		return { stop = function()
			off, tell.Enabled = true, false
			for _, b in beams do b.Enabled = false end
			FX.Tween(glow, 0.15, { Brightness = 0 })
		end }
	end

	---------------------------------------------------------------- KuraiLightningFamily 2026-12-25: the three small ones in the look of Thunderbolt: its own pictures
	-- (white core, bright blue edge, fine branches), another shape per flash, a short crackle where they land. Needs the part of Thunderbolt above it.
	-- rpearl, rneedle, rfork: vfx-models/elemental-3d/real-lightning/family.py
	for name, id in { rpearl = "rbxassetid://121595515131306", rneedle = "rbxassetid://107076269355221", rfork = "rbxassetid://77486470023454" } do FX.Sheet[name] = id end
	local GRID1, GRID2 = Enum.ParticleFlipbookLayout.None, Enum.ParticleFlipbookLayout.Grid2x2
	local HOT = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(255, 255, 255)), ColorSequenceKeypoint.new(0.2, C(196, 218, 255)), ColorSequenceKeypoint.new(0.5, C(84, 134, 255)), ColorSequenceKeypoint.new(1, C(30, 50, 140)) })

	-- a strip of lightning between two points of a host; wide at its first and at its second end
	local function strip(host, a, b, name, w0, w1, z)
		local x = Instance.new("Beam")
		x.Texture, x.TextureMode, x.TextureLength, x.TextureSpeed = FX.Sheet[name], Enum.TextureMode.Stretch, 1, 0
		x.LightInfluence, x.LightEmission, x.Brightness, x.Color = 0, 0.15, 1.6, ColorSequence.new(Color3.new(1, 1, 1))
		x.Attachment0, x.Attachment1, x.FaceCamera, x.Segments, x.ZOffset = a, b, true, 10, z or 1.5
		x.Width0, x.Width1, x.Transparency, x.Parent = w0, w1, NumberSequence.new(0), host
		return x
	end
	local function spot(host, at)
		local a = Instance.new("Attachment")
		a.Parent = host
		if at then a.WorldPosition = at end
		return a
	end
	-- a Beam bends along the x axis of its two ends
	local function facing(at, x)
		return CFrame.fromMatrix(at, x, x:Cross(math.abs(x.Y) > 0.95 and Vector3.xAxis or Vector3.yAxis).Unit)
	end
	local function glow(host, size, life, z)
		local e = shape(host, "f9glow", 1, life, nil, z)
		e.FlipbookLayout, e.Color, e.LightEmission = GRID1, ColorSequence.new(C(178, 206, 255)), 1
		e.Size = size
		return e
	end

	-- in the hand, while it gathers. hum: { sound, volume, speed, from, fade } (KuraiThunderSound), swells, and rings on after it is let go. each(cframe of the palm, share of the time) moves what belongs to the move itself
	local function palm(d, hum, lamp, make)
		local hand = d.char:FindFirstChild("Right Arm") or d.char:FindFirstChild("RightHand")
		if not hand then return end
		local function at() return hand.CFrame * CFrame.new(0, -hand.Size.Y / 2 - 0.3, 0) end
		local host = FX.host(at(), Vector3.one * 0.2, d.time + 0.4)
		local each = make(host)
		local l = light(host, 8, 0)
		l.Color = AIR
		FX.sound(host.Position, hum[1], hum[2], hum[3], hum[4], d.time, hum[5], d.time * 0.6)
		FX.crackle(host.Position, d.time, 0.5, 2) -- KuraiSparks 2026-12-25
		FX.run(d.time, 0, function(q)
			host.CFrame = at()
			l.Brightness = lamp * q * r(0.4, 1)
			each(q)
		end, function()
			l:Destroy()
			each(nil)
		end)
	end

	-- where one lands. o: star (studs, the discharge seen head on), life, sparks, speed, hops { seconds after it, how long, studs }
	local function land(at, o)
		local host = FX.host(CFrame.new(at), Vector3.one * 0.2, 1.1)
		if o.star then
			local star = shape(host, "rground", o.star, o.life, nil, 3)
			star.FlipbookLayout, star.FlipbookBlendFrames, star.LightEmission, star.Brightness = GRID2, true, 0.3, 1.8
			star.Rotation, star.Transparency = NumberRange.new(-180, 180), key({ 0, 0 }, { 0.65, 0.1 }, { 1, 1 })
			star:Emit(1)
		end
		local bits = FX.flecks(host, { life = { 0.3, 0.7 }, speed = { o.speed * 0.4, o.speed }, size = 0.3, spread = Vector2.new(180, 180), drag = 2, pull = V3(0, -34, 0) })
		bits.Texture, bits.FlipbookLayout, bits.FlipbookMode = FX.Sheet.zspark, Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
		bits.Rotation, bits.Squash, bits.LightEmission, bits.Brightness, bits.ZOffset, bits.Color = NumberRange.new(-90), NumberSequence.new(0), 1, 4, 2, HOT
		bits.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.28, 0.12), NumberSequenceKeypoint.new(1, 0.2, 0.08) })
		bits:Emit(o.sparks)
		local a, b = spot(host), spot(host)
		local hop = strip(host, a, b, "rcore0", 1, 1, 2)
		hop.TextureMode, hop.Transparency, hop.Enabled = Enum.TextureMode.Wrap, key({ 0, 1 }, { 0.16, 0 }, { 0.8, 0.05 }, { 1, 1 }), false
		local n, till = 1, 0
		local last = o.hops[#o.hops]
		FX.run(last[1] + last[2] + 0.03, 0, function(_, t)
			if hop.Enabled and t >= till then hop.Enabled = false end
			local x = o.hops[n]
			if not x or t < x[1] then return end
			-- from one side of the place to the other, in a bow round it
			local cam = workspace.CurrentCamera.CFrame
			local turn, long = r(0, 6.283), x[3]
			local along = cam.RightVector * math.cos(turn) + cam.UpVector * math.sin(turn)
			local out = along:Cross(cam.LookVector) * (rng:NextInteger(0, 1) * 2 - 1)
			local side = cam.LookVector
			local p, q = out * long * 0.12 - along * long / 2, out * long * 0.12 + along * long / 2
			a.CFrame, b.CFrame = CFrame.fromMatrix(p, (along + out * 0.8).Unit, side), CFrame.fromMatrix(q, (along - out * 0.8).Unit, side)
			hop.Texture = FX.Sheet["rcore" .. n % 2]
			hop.CurveSize0, hop.CurveSize1, hop.Width0, hop.Width1, hop.TextureLength = long * 0.35, long * 0.35, long * 1.9, long * 1.4, long * 3.2
			hop:SetTextureOffset(r(0, 1))
			hop.Enabled, till, n = true, t + x[2], n + 1
		end, function() hop:Destroy() end)
		return host
	end

	---------------------------------------------------------------- FORKED BOLT: one thin bolt from the hand that splits; three shapes, then its core cools down
	View.Charge.Lightning_Fork = function(d)
		palm(d, { "boltCoil", 1.4, 1.1, 0.13, 0.45 }, 1.1, function(host)
			local e = knots(host, 1.9, 0)
			e.Enabled, e.LockedToPart, e.Rotation = true, true, NumberRange.new(-180, 180)
			local heart = glow(host, key({ 0, 0.1 }, { 0.9, 0.6 }, { 1, 0 }), d.time, 1.2)
			heart:Emit(1)
			return function(q)
				if q then e.Rate = 8 + 22 * q else e.Enabled = false end
			end
		end)
	end

	-- { from, till }, seconds after it is let go: three shapes, then the thin core, then what glows after
	local FLASHES = { { 0, 0.05 }, { 0.065, 0.105 }, { 0.125, 0.205 }, { 0.205, 0.33 }, { 0.33, 0.52 } }
	View.Hit.Lightning_Fork = function(d)
		local hand = d.char and (d.char:FindFirstChild("Right Arm") or d.char:FindFirstChild("RightHand"))
		local from = hand and hand.CFrame * V3(0, -hand.Size.Y / 2 - 0.35, 0) or d.from
		local near, way = math.huge, Vector3.zero
		for _, e in d.ends do
			near = math.min(near, (e.at - from).Magnitude)
			way += (e.at - from).Unit
		end
		way = way.Unit
		local split = from + way * near * 0.42 + V3(0, near * 0.02, 0)
		local host = FX.host(CFrame.new(split), Vector3.one * 0.2, 1)
		local lines = {}
		local function line(p, q, most, thin, leave)
			local long = (q - p).Magnitude
			local a, b = spot(host, p), spot(host, q)
			local x = strip(host, a, b, "rfork", 1, 1)
			-- a branch leaves the way the bolt was going and then bends to its own end
			local run = (q - p).Unit
			a.WorldCFrame, b.WorldCFrame = facing(p, leave and (way * 0.8 + run * 0.2).Unit or run), facing(q, run)
			x.CurveSize0, x.CurveSize1 = long * 0.3, long * 0.3
			table.insert(lines, { beam = x, long = long, most = most, thin = thin })
		end
		-- the branches are thinner than the bolt they come from
		local stem = math.clamp((split - from).Magnitude * 0.62, 2, 5.5)
		line(from, split, stem, 1)
		for _, e in d.ends do line(split, e.at, stem * 0.72, e.hit and 0.8 or 0.12, true) end
		local core, now = rng:NextInteger(0, 1), nil
		FX.run(FLASHES[5][2], 0, function(_, t)
			local k, f
			for i, x in FLASHES do if t >= x[1] and t < x[2] then k, f = i, x end end
			if k ~= now then
				now = k
				for i, l in lines do
					local x = l.beam
					x.Enabled = k ~= nil
					if not k then continue end
					-- rfork holds three bolts under each other, each as long as this piece
					local bolt = k < 4
					local wide = math.min(l.long * 0.62, l.most) * (bolt and 1 or 0.8)
					x.Texture, x.TextureMode, x.TextureLength = FX.Sheet[bolt and "rfork" or (k == 4 and "rcore" or "rember") .. (core + i) % 2], bolt and Enum.TextureMode.Wrap or Enum.TextureMode.Stretch, bolt and l.long * 3 or 1
					x.Width0, x.Width1 = wide, wide * l.thin
					x:SetTextureOffset(bolt and (core + k + i) % 3 / 3 or 0)
				end
			end
			if k and k >= 3 then
				local clear = k == 5 and FX.ss(f[1], f[2], t) or k == 4 and 0.35 * FX.ss(f[1], f[2], t) or 0
				for _, l in lines do l.beam.Transparency = NumberSequence.new(clear) end
			end
		end, function() for _, l in lines do l.beam:Destroy() end end)
		for _, e in d.ends do
			if e.hit then
				local on = land(e.at, { sparks = 5, speed = 20, hops = { { 0.24, 0.06, 2.6 }, { 0.42, 0.05, 1.9 } } })
				local tuft = knots(on, 3.6)
				tuft.Rotation, tuft.ZOffset = NumberRange.new(-180, 180), 3
				for _, k in { 0, 0.065, 0.125 } do task.delay(k, function() if tuft.Parent then tuft:Emit(1) end end) end
			end
		end
		FX.flash(split, AIR, 18, 2, 0.2)
		FX.shake(d.ends[1].at, 0.3, 0.2)
		FX.sound(split, "boltZap", 1.2, 1.35, 0.362, 0.19, 0.12, nil, 3)
		-- one deep thump, however many bodies it finds (KuraiBoom 2026-12-25)
		for _, e in d.ends do
			if e.hit then
				FX.sound(e.at, "boltThunder", 1.5, 0.8, 0.574, 0.18, 0.8, nil, 8)
				break
			end
		end
	end

	---------------------------------------------------------------- THUNDER NEEDLE: one straight, thin needle of light with tiny barbs, gone almost as soon as it is thrown
	-- KuraiNeedle 2026-12-24. No jagged arcs in flight (that is Forked Bolt) and no knot (Storm Pearl).
	-- the picture holds two needles above each other: half a picture further is the other one
	local function pin(host, wide)
		local tail, tip = spot(host), spot(host)
		local b = strip(host, tail, tip, "rneedle", wide, wide, 1.6)
		b.TextureMode, b.Segments, b.LightEmission, b.Brightness = Enum.TextureMode.Wrap, 1, 0.2, 1.8
		local half = 0
		return b, function(back, front)
			tail.WorldPosition, tip.WorldPosition = back, front
			local long = math.max((front - back).Magnitude, 0.1)
			b.TextureLength = long * 2
			-- a short one is thin as well: always a needle, never a stub
			b.Width0, b.Width1 = wide * math.min(long / 4, 1), wide * math.min(long / 4, 1)
		end, function()
			half = 0.5 - half
			b:SetTextureOffset(half)
		end
	end
	View.Charge.Lightning_Needle = function(d)
		palm(d, { "boltCoil", 1.2, 1.3, 0.13, 0.45 }, 0.7, function(host)
			-- it draws out to both sides of the fist, along the way he looks
			local root = d.char:FindFirstChild("HumanoidRootPart")
			local b, put = pin(host, 1)
			return function(q)
				if not q then return b:Destroy() end
				local way = root and root.CFrame.LookVector or Vector3.zAxis
				local long = 2.4 * FX.out(q, 2)
				put(host.Position - way * long * 0.45, host.Position + way * long * 0.55)
			end
		end)
	end

	View.Fly.Lightning_Needle = function(d)
		local life, long = d.range / d.speed + 1, 9
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 1)
		local b, put, other = pin(host, d.size * 1.7)
		put(d.from - d.dir * 2, d.from)
		local next = 0
		FX.sound(d.from, "boltSnap", 2.4, 1.2, 0, 0.05, 0.1, nil, 3)
		return Kit.flight(d, life, function(at, t)
			put(at - d.dir * math.min(long, (at - d.from).Magnitude + 2), at)
			if t >= next then
				next = t + 0.045
				other()
			end
		end, function(at)
			-- it runs into the body, then one tiny star
			local left = math.min(long, (at - d.from).Magnitude + 2)
			FX.run(0.05, 0, function(q) put(at - d.dir * left * (1 - q), at) end, function()
				host:Destroy()
				land(at, { star = 2.7, life = 0.14, sparks = 5, speed = 24, hops = { { 0.2, 0.05, 1.7 } } })
				FX.shake(at, 0.12, 0.12)
				FX.sound(at, "boltThunder", 1.2, 0.95, 0.574, 0.12, 0.5, nil, 8) -- KuraiBoom 2026-12-25: a short thump where it lands
			end)
		end)
	end

	---------------------------------------------------------------- STORM PEARL: a knot of lightning, thrown by hand
	-- the ball itself fills half of its picture
	local function ball(host, size, life)
		local e = shape(host, "rpearl", size * 2, life, 24, 2)
		e.LightEmission, e.Brightness = 0.15, 1.6
		return e
	end
	View.Charge.Lightning_Pearl = function(d)
		palm(d, { "boltBuzz", 1.4, 0.8, 0.1, 0.45 }, 1.4, function(host)
			local e = ball(host, 1, d.time)
			e.Size = key({ 0, 0.1 }, { 0.7, 1.5 }, { 0.93, 2 }, { 1, 0 })
			e:Emit(1)
			return function() end
		end)
	end

	View.Fly.Lightning_Pearl = function(d)
		local life, size = d.range / d.speed + 1, d.size * 0.9 -- a little smaller than what it hits
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 1)
		local heart = glow(host, NumberSequence.new(size * 0.55), life, 1.9)
		heart.Transparency = NumberSequence.new(0.25)
		heart:Emit(1)
		local e = ball(host, size, life)
		e:Emit(1)
		-- two torn arcs drag behind it, others all the time
		local tails = {}
		for k = 1, 2 do
			local a, b = spot(host), spot(host)
			local x = strip(host, a, b, "rcore" .. k - 1, size * 1.5, size * 0.2, 1.4)
			x.TextureMode, x.TextureLength, x.Segments = Enum.TextureMode.Wrap, size * 3.2, 4
			x.Transparency = key({ 0, 0 }, { 0.6, 0.15 }, { 1, 1 })
			tails[k] = { beam = x, from = a, to = b }
		end
		local l = light(host, 10, 0.8)
		l.Color = AIR
		local next = 0
		local hum = Instance.new("Sound") -- KuraiThunderSound: flies along with the ball and ends in the hit
		hum.SoundId, hum.Looped, hum.Volume, hum.PlaybackSpeed, hum.TimePosition = "rbxassetid://" .. FX.Sound.boltBuzz, true, 0.6, 0.8, 0.5
		hum.RollOffMinDistance, hum.RollOffMaxDistance, hum.RollOffMode, hum.Parent = 18, 220, Enum.RollOffMode.InverseTapered, host
		hum:Play()
		return Kit.flight(d, life, function(at, t)
			host.CFrame = CFrame.new(at)
			l.Brightness = r(0.5, 0.9)
			if t < next then return end
			next = t + 0.045
			local far = math.min((at - d.from).Magnitude, size * 3)
			for _, x in tails do
				local off = rng:NextUnitVector() * size * 0.3
				x.from.Position, x.to.Position = off, off * 1.5 - d.dir * far * r(0.7, 1)
				x.beam:SetTextureOffset(r(0, 1))
			end
		end, function(pos)
			host:Destroy()
			land(pos, { star = size * 2.7, life = 0.3, sparks = 10, speed = 30, hops = { { 0.24, 0.06, size * 1.5 }, { 0.36, 0.05, size * 1.2 }, { 0.54, 0.06, size * 0.8 } } })
			local at = FX.host(CFrame.new(pos), Vector3.one * 0.2, 0.6)
			glow(at, key({ 0, size * 0.9 }, { 0.4, size * 0.6 }, { 1, 0 }), 0.2, 3.2):Emit(1)
			FX.flash(pos, AIR, 18, 2.4, 0.2)
			FX.shake(pos, 0.3, 0.2)
			FX.sound(pos, "boltBurst", 0.9, 0.7, 0.13, 0.1, 0.3, nil, 5) -- KuraiBoom 2026-12-25
			FX.sound(pos, "boltThunder", 1.7, 0.7, 0.574, 0.3, 1.1, nil, 9)
		end)
	end
	---------------------------------------------------------------- KuraiOldThree 2026-12-25 (SmexyWaffles): Live Wire, Storm Lance and Breaking Sky in the look of Thunderbolt. Server: Moves Wire, Lance, Sky in InkJutsu.
	-- LIVE WIRE: a line of current from the hand that holds on to whom it touches: another shape every few hundredths, it bows as they move
	View.Charge.Lightning_Wire = View.Charge.Lightning_Fork
	local sight = RaycastParams.new()
	sight.FilterType = Enum.RaycastFilterType.Exclude
	local function palmOf(char)
		local hand = char and (char:FindFirstChild("Right Arm") or char:FindFirstChild("RightHand"))
		return hand and hand.CFrame * V3(0, -hand.Size.Y / 2 - 0.35, 0)
	end
	-- KuraiSmoothBolt 2026-12-25 (SmexyWaffles: "more like the other lightning moves and smoother"): a bolt that stays. Its white core never goes out and sways; over it two jagged shapes
	-- come and go, the one fades in while the other fades out, so nothing jumps. most: studs wide at most
	local LIFE = 0.17
	local function living(host, most, z)
		local me, parts = { gone = 0 }, {}
		for k = 1, 3 do
			local a, b = spot(host), spot(host)
			local x = strip(host, a, b, k == 1 and "rcore0" or "rfork", 1, 1, z + k * 0.05)
			if k > 1 then x.TextureMode = Enum.TextureMode.Wrap end
			parts[k] = { beam = x, from = a, to = b, seed = r(0, 90), turn = -1, third = k - 1 }
		end
		-- p, q: its two ends; clear 0..1; soft: its first end thins out
		function me.draw(p, q, t, clear, soft)
			local run = q - p
			local long = math.max(run.Magnitude, 0.3)
			run = long > 0.3 and run.Unit or Vector3.xAxis
			local side = run:Cross(math.abs(run.Y) > 0.95 and Vector3.xAxis or Vector3.yAxis).Unit
			local up = side:Cross(run)
			for k, x in parts do
				local much = 0.92
				if k > 1 then
					local at = t / LIFE + (k - 2) * 0.5
					local n = math.floor(at)
					if n ~= x.turn then
						x.turn, x.seed, x.third = n, r(0, 90), (x.third + 1) % 3
						x.beam:SetTextureOffset(x.third / 3)
					end
					much = math.sin((at - n) * math.pi) ^ 0.6
				end
				local bend = side * math.noise(t * 2.4, x.seed) * 0.7 + up * math.noise(t * 2.4, x.seed, 7) * 0.5
				x.from.WorldCFrame, x.to.WorldCFrame = facing(p, (run + bend).Unit), facing(q, (run - bend).Unit)
				local w = math.min(long * 0.62, most) * (k == 1 and 0.75 or 1)
				x.beam.CurveSize0, x.beam.CurveSize1, x.beam.Width0, x.beam.Width1 = long * 0.33, long * 0.33, w, w
				if k > 1 then x.beam.TextureLength = long * 3 end
				local c = 1 - (1 - clear) * much
				x.beam.Transparency = soft and key({ 0, 1 }, { 0.35, c }, { 1, c }) or NumberSequence.new(c)
			end
		end
		-- it lets go: the core melts into what glows after. ends() -> p, q
		function me.melt(time, ends, soft)
			local a, b = spot(host), spot(host)
			local glowing = strip(host, a, b, "rember0", 1, 1, z)
			for k = 2, 3 do parts[k].beam.Enabled = false end
			FX.run(time, 0, function(x)
				local p, q = ends()
				local run, long = (q - p).Unit, math.max((q - p).Magnitude, 0.3)
				local core = parts[1]
				core.from.WorldCFrame, core.to.WorldCFrame, a.WorldCFrame, b.WorldCFrame = facing(p, run), facing(q, run), facing(p, run), facing(q, run)
				core.beam.CurveSize0, core.beam.CurveSize1 = 0, 0
				local w = math.min(long * 0.62, most) * 0.75
				glowing.Width0, glowing.Width1 = w, w
				local c, e = FX.ss(0, 0.55, x), 1 - FX.ss(0.1, 0.4, x) * (1 - FX.ss(0.5, 1, x))
				core.beam.Transparency = soft and key({ 0, 1 }, { 0.35, c }, { 1, c }) or NumberSequence.new(c)
				glowing.Transparency = soft and key({ 0, 1 }, { 0.35, e }, { 1, e }) or NumberSequence.new(e)
			end, function() host:Destroy() end)
		end
		return me
	end

	-- d: char, target (or nil), from, dir, range, time
	View.Fly.Lightning_Wire = function(d)
		sight.FilterDescendantsInstances = { FX.Home, workspace:FindFirstChild("Alive"), workspace:FindFirstChild("Projectiles"), workspace:FindFirstChild("KuraiJutsu") }
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, d.time + 1.4)
		local bolt = living(host, 5.4, 1.4)
		local far = FX.host(CFrame.new(d.from), V3(1.6, 3, 1.2), d.time + 1)
		local on = knots(far, 2.8, 0)
		on.LockedToPart, on.Shape, on.ShapeStyle, on.Rotation, on.ZOffset = false, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume, NumberRange.new(-180, 180), 2.6
		on.Enabled = true
		local grip = knots(host, 1.9, 22)
		grip.Rotation = NumberRange.new(-180, 180)
		local l, l2 = light(far, 13, 0), light(host, 9, 0)
		l.Color, l2.Color = AIR, AIR
		local hum = Instance.new("Sound")
		hum.SoundId, hum.Looped, hum.Volume, hum.PlaybackSpeed, hum.TimePosition = "rbxassetid://" .. FX.Sound.boltBuzz, true, 1.1, 1.25, 0.5
		hum.RollOffMinDistance, hum.RollOffMaxDistance, hum.RollOffMode, hum.Parent = 18, 220, Enum.RollOffMode.InverseTapered, host
		hum:Play()
		FX.sound(d.from, "boltSnap", 2, 1.1, 0, 0.05, 0.1, nil, 3)
		FX.crackle(d.from, d.time, 0.25, 2)
		local over, touched, goal = nil, false, nil
		local function ends()
			local p = palmOf(d.char) or d.from
			local root = d.target and d.target:FindFirstChild("HumanoidRootPart")
			local q = root and root.Position or p + d.dir * d.range * 0.8
			local wall = workspace:Raycast(p, q - p, sight)
			if wall then q = wall.Position end
			return p, q, root ~= nil and not wall
		end
		local function draw(t)
			local p, q, body = ends()
			goal = goal and goal:Lerp(q, 0.45) or q -- it follows, it does not jump
			local reach = FX.ss(0, 0.09, t)
			q = p:Lerp(goal, math.max(reach, 0.05))
			bolt.draw(p, q, t, 0)
			host.CFrame, far.CFrame = CFrame.new(p), CFrame.new(q)
			on.Rate = reach == 1 and (body and 34 or 12) or 0
			local beat = 0.8 + 0.4 * math.noise(t * 9, 3)
			l.Brightness, l2.Brightness = 2 * beat * reach, 1.2 * beat
			if body and reach == 1 and not touched then
				touched = true
				land(q, { sparks = 8, speed = 24, hops = { { 0.1, 0.05, 2.4 }, { 0.3, 0.05, 2 }, { 0.5, 0.05, 1.8 } } })
				glow(FX.host(CFrame.new(q), Vector3.one * 0.2, 0.4), key({ 0, 2.4 }, { 0.4, 1.5 }, { 1, 0 }), 0.2, 2.8):Emit(1)
				FX.shake(q, 0.18, 0.2)
			end
		end
		local run
		local function let()
			if over then return end
			over = true
			FX.stop(run)
			grip.Enabled, on.Enabled = false, false
			for _, x in { l, l2 } do FX.Tween(x, 0.2, { Brightness = 0 }) end
			FX.Tween(hum, 0.18, { Volume = 0 })
			bolt.melt(0.42, function() local p, q = ends() goal = goal and goal:Lerp(q, 0.45) or q return p, goal end)
		end
		run = FX.run(d.time + 0.1, 0, function(_, t) draw(t) end, let)
		return { stop = let }
	end

	-- STORM LANCE: it grows out of the fist for more than a second, longer and louder, then it goes straight through everything on its way
	View.Charge.Lightning_Lance = function(d)
		palm(d, { "boltCoil", 1.6, 0.85, 0.13, 0.5 }, 2.4, function(host)
			local root = d.char:FindFirstChild("HumanoidRootPart")
			local b, put, other = pin(host, 2.6)
			local e = knots(host, 2.4, 0)
			e.Enabled, e.LockedToPart, e.Rotation = true, false, NumberRange.new(-180, 180)
			local heart = glow(host, key({ 0, 0.2 }, { 0.9, 1.3 }, { 1, 0 }), d.time, 1.2)
			heart:Emit(1)
			-- the ground under him answers
			local feet = FX.host(CFrame.new(host.Position), V3(5, 0.2, 5), d.time + 0.3)
			local low = knots(feet, 1.8, 0)
			low.Enabled, low.LockedToPart, low.Shape, low.ShapeStyle = true, false, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
			local last = 0
			return function(q)
				if not q then
					e.Enabled, low.Enabled = false, false
					return b:Destroy()
				end
				local way = root and root.CFrame.LookVector or Vector3.zAxis
				local long = 1 + 9.5 * FX.ss(0, 0.92, q)
				put(host.Position - way * long * 0.45, host.Position + way * long * 0.55)
				if q - last > 0.09 then last = q other() end
				e.Rate, low.Rate = 8 + 34 * q, 26 * FX.ss(0.3, 1, q)
				if root then feet.CFrame = CFrame.new(root.Position - V3(0, 2.6, 0)) end
			end
		end)
	end
	View.Fly.Lightning_Lance = function(d)
		local life, long = d.range / d.speed + 1, 17
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 1.5)
		local b, put, other = pin(host, 4.4)
		put(d.from - d.dir * 6, d.from)
		-- what hangs in the air behind it, and one more that winds round it
		local trail = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 1.5)
		local way, round = living(trail, 4.2, 1.2), living(host, 2.6, 1.9)
		local hand = palmOf(d.char)
		local shift = hand and (hand - d.from).Magnitude < 9 and hand - d.from or Vector3.zero -- it leaves the hand and glides on to its way
		local l = light(host, 20, 2)
		l.Color = AIR
		local next = 0
		FX.sound(d.from, "boltSnap", 3, 0.8, 0, 0.07, 0.15, nil, 4)
		FX.sound(d.from, "boltZap", 1.6, 0.9, 0.362, 0.2, 0.25, nil, 5)
		FX.flash(d.from, AIR, 20, 2.6, 0.2)
		FX.shake(d.from, 0.3, 0.2)
		local function from() return d.from + shift end
		return Kit.flight(d, life, function(at, t)
			local far = (at - d.from).Magnitude
			at += shift * (1 - FX.ss(0, 0.1, t))
			local tail = at - d.dir * math.min(long, far + 3)
			put(tail, at)
			host.CFrame = CFrame.new(at)
			l.Brightness = 2 + 0.6 * math.noise(t * 14, 5)
			way.draw(far > 44 and at - d.dir * 44 or from(), at - d.dir * math.min(3, far * 0.5), t, 0, far > 44)
			round.draw(tail, at, t, 0.1)
			if t < next then return end
			next = t + 0.08
			other()
		end, function(at)
			local far = (at - d.from).Magnitude
			local tail = far > 44 and at - d.dir * 44 or from()
			way.melt(0.5, function() return tail, at end, far > 44)
			b.Transparency = NumberSequence.new(0)
			FX.run(0.12, 0, function(x) b.Transparency = NumberSequence.new(x) l.Brightness = 2 * (1 - x) round.draw(at - d.dir * long * (1 - x), at, 1 + x * 0.12, x) end, function() host:Destroy() end)
			land(at, { star = 6, life = 0.24, sparks = 14, speed = 38, hops = { { 0.2, 0.06, 4 }, { 0.34, 0.05, 3 }, { 0.5, 0.05, 2.2 } } })
			FX.flash(at, AIR, 24, 3, 0.24)
			FX.shake(at, 0.5, 0.25)
			FX.sound(at, "boltBurst", 1, 0.7, 0.13, 0.12, 0.3, nil, 5)
			FX.sound(at, "boltThunder", 1.7, 0.65, 0.574, 0.35, 1.3, nil, 9)
		end)
	end
	-- through somebody and on
	View.Hit.Lightning_Lance = function(d)
		land(d.at, { star = 5, life = 0.2, sparks = 12, speed = 34, hops = { { 0.16, 0.06, 3.4 }, { 0.3, 0.05, 2.6 }, { 0.46, 0.05, 2 } } })
		FX.flash(d.at, AIR, 20, 2.8, 0.2)
		FX.shake(d.at, 0.4, 0.22)
		FX.sound(d.at, "boltThunder", 1.5, 0.8, 0.574, 0.2, 0.8, nil, 8)
	end

	-- BREAKING SKY: one short strike after the other over a wide area; every spot crackles for a moment first
	View.Charge.Lightning_Sky = View.Charge.Lightning_Spark
	-- d: at, wait, radius
	View.Strike.Lightning_Sky = function(d)
		local lie, ground = Kit.flatOn(d.at)
		local up = lie.UpVector
		local tilt = up.Y < 0.9998 and up.Y > 0.3 and CFrame.fromAxisAngle(Vector3.yAxis:Cross(up).Unit, math.acos(up.Y)) or CFrame.identity
		local W, s, high = d.wait, d.radius, 36
		local host = FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.8, 0), V3(s, 0.2, s), W + 1.3)
		local tell = knots(host, 2.6, 16)
		tell.LockedToPart, tell.Shape, tell.ShapeStyle = false, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
		local l = light(host, 11, 0)
		l.Color = AIR
		local slant = V3(r(-0.12, 0.12), 1, r(-0.12, 0.12)).Unit * high
		local top, foot = spot(host, ground + slant), spot(host, ground - V3(0, 0.3, 0))
		local pick = rng:NextInteger(0, 1)
		-- { comes from, is there, goes from, is gone, picture }: every one melts into the next
		local PLAN = { { -0.01, 0, 0.05, 0.085, "rbolt" .. 1 - pick }, { 0.045, 0.075, 0.13, 0.2, "rbolt" .. pick }, { 0.12, 0.16, 0.22, 0.36, "rcore" .. pick }, { 0.24, 0.32, 0.36, 0.62, "rember" .. pick } }
		local x = {}
		for k, p in PLAN do
			x[k] = strip(host, top, foot, p[5], high / 2, high / 2, 1.6 - k * 0.05)
			x[k].Enabled, x[k].Segments = false, 12
		end
		local off = false
		FX.run(W + 0.63, 0, function(_, t)
			if off then return end
			local g = t - W
			if g < 0 then
				tell.Rate, l.Brightness = 12 + 40 * t / W, 1.6 * t / W
				return
			end
			l.Brightness = 3 * math.exp(-g / 0.11)
			for k, p in PLAN do
				local much = FX.ss(p[1], p[2], g) * (1 - FX.ss(p[3], p[4], g))
				x[k].Enabled = much > 0.02
				if x[k].Enabled then x[k].Transparency = key({ 0, 1 }, { 0.3, 1 - much }, { 1, 1 - much }) end
			end
		end, function() for _, b in x do b:Destroy() end end)
		task.delay(W, function()
			if off then return end
			tell.Enabled = false
			l.Range = 26
			local flat = shape(FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.16, 0), Vector3.one * 0.2, 0.7), "rground", s * 2.1, 0.34, nil, 0.2)
			flat.FlipbookLayout, flat.FlipbookBlendFrames = GRID2, true
			flat.Orientation, flat.Speed, flat.EmissionDirection = Enum.ParticleOrientation.VelocityPerpendicular, NumberRange.new(0.01), Enum.NormalId.Top
			flat.Brightness, flat.LightEmission, flat.Rotation, flat.Transparency = 1.9, 0.3, NumberRange.new(-180, 180), key({ 0, 0.15 }, { 0.7, 0.3 }, { 1, 1 })
			flat:Emit(1)
			local on = land(ground + V3(0, 1, 0), { sparks = 7, speed = 30, hops = { { 0.24, 0.05, 2.6 }, { 0.4, 0.05, 2 } } })
			glow(on, key({ 0, 2.8 }, { 0.35, 1.8 }, { 1, 0 }), 0.18, 2.4):Emit(1)
			local tuft = knots(on, 5)
			for _, q in { 0, 0.065 } do task.delay(q, function() if tuft.Parent then tuft:Emit(1) end end) end
			FX.shake(ground, 0.32, 0.18)
			FX.sound(ground, "boltCrack", 0.9, r(0.75, 1), 0.03, 0.06, 0.14, nil, 3)
			FX.sound(ground, "boltThunder", 0.95, r(0.65, 0.9), 0.574, 0.18, 0.8, nil, 6)
		end)
		return { stop = function()
			off, tell.Enabled = true, false
			for _, b in x do b.Enabled = false end
			l.Brightness = 0
		end }
	end
	-- KuraiOldForms 2026-12-25: the same tools for InkBolts, InkDragon and InkSeals
	View.Bolt = { key = key, light = light, shape = shape, knots = knots, after = after, strip = strip, spot = spot, facing = facing, glow = glow, palm = palm, land = land, pin = pin, ball = ball, palmOf = palmOf, living = living, AIR = AIR, HOT = HOT }
end
