	---------------------------------------------------------------- THUNDERBOLT: it gathers in the hand, a faint feeler comes down, then it strikes
	-- KuraiRealLightning 2026-12-25 (owner: "a bit of both", real and anime): the paths, fine branches and the discharge over the ground come from a simulated
	-- discharge, with bold anime strokes over them: vfx-models/elemental-3d/real-lightning/both.py. Every flash is another bolt; the last one cools down.
	for name, id in --[[PICTURES]] do FX.Sheet[name] = id end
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

