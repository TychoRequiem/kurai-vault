	---------------------------------------------------------------- KuraiLightningFamily 2026-12-25: the three small ones in the look of Thunderbolt: its own pictures
	-- (white core, bright blue edge, fine branches), another shape per flash, a short crackle where they land. Needs the part of Thunderbolt above it.
	-- rpearl, rneedle, rfork: vfx-models/elemental-3d/real-lightning/family.py
	for name, id in --[[OWN]] do FX.Sheet[name] = id end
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
end
