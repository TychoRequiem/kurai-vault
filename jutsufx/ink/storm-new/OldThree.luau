
	---------------------------------------------------------------- KuraiOldThree 2026-12-25 (SmexyWaffles): Live Wire, Storm Lance and Breaking Sky in the look of Thunderbolt. Server: Moves Wire, Lance, Sky in InkJutsu.
	-- LIVE WIRE: a line of current from the hand that holds on to whom it touches: another shape every few hundredths, it bows as they move
	View.Charge.Lightning_Wire = View.Charge.Lightning_Fork
	local sight = RaycastParams.new()
	sight.FilterType = Enum.RaycastFilterType.Exclude
	local function palmOf(char)
		local hand = char and (char:FindFirstChild("Right Arm") or char:FindFirstChild("RightHand"))
		return hand and hand.CFrame * V3(0, -hand.Size.Y / 2 - 0.35, 0)
	end
	-- d: char, target (or nil), from, dir, range, time
	View.Fly.Lightning_Wire = function(d)
		sight.FilterDescendantsInstances = { FX.Home, workspace:FindFirstChild("Alive"), workspace:FindFirstChild("Projectiles"), workspace:FindFirstChild("KuraiJutsu") }
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, d.time + 1.4)
		local lines = {}
		for k, w in { 4.6, 2.6 } do
			local a, b = spot(host), spot(host)
			local x = strip(host, a, b, "rfork", w, w * 0.8, 1.4 + k * 0.1)
			x.TextureMode = Enum.TextureMode.Wrap
			lines[k] = { beam = x, from = a, to = b, wide = w, bow = V3(), piece = k }
		end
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
		local over, next, touched = nil, 0, false
		local function ends()
			local p = palmOf(d.char) or d.from
			local root = d.target and d.target:FindFirstChild("HumanoidRootPart")
			local q = root and root.Position or p + d.dir * d.range * 0.8
			local wall = workspace:Raycast(p, q - p, sight)
			if wall then q = wall.Position end
			return p, q, root ~= nil and not wall
		end
		local function draw(t, clear, dead)
			local p, q, body = ends()
			local reach = math.min(1, 0.1 + t / 0.06)
			q = p:Lerp(q, reach)
			local run = q - p
			local long = math.max(run.Magnitude, 0.5)
			run = run.Unit
			local fresh = t >= next and not dead
			if fresh then next = t + 0.05 end
			for k, x in lines do
				if fresh then
					x.bow = rng:NextUnitVector() * r(0.1, k == 1 and 0.3 or 0.7)
					x.beam:SetTextureOffset(rng:NextInteger(0, 2) / 3)
				end
				x.from.WorldCFrame, x.to.WorldCFrame = facing(p, (run + x.bow).Unit), facing(q, (run - x.bow).Unit)
				x.beam.CurveSize0, x.beam.CurveSize1, x.beam.TextureLength = long * 0.33, long * 0.33, long * 3
				local w = math.min(long * 0.62, x.wide)
				x.beam.Width0, x.beam.Width1, x.beam.Transparency = w * 0.6, w, NumberSequence.new(clear)
			end
			host.CFrame, far.CFrame = CFrame.new(p), CFrame.new(q)
			on.Rate = not dead and reach == 1 and (body and 34 or 12) or 0
			l.Brightness, l2.Brightness = dead and 0 or 2 * r(0.4, 1), dead and 0 or 1.2 * r(0.4, 1)
			if body and reach == 1 and not touched then
				touched = true
				land(q, { sparks = 8, speed = 24, hops = { { 0.1, 0.05, 2.4 }, { 0.3, 0.05, 2 }, { 0.5, 0.05, 1.8 } } })
				FX.shake(q, 0.18, 0.2)
			end
		end
		local run
		local function let(t0)
			if over then return end
			over = true
			FX.stop(run)
			grip.Enabled = false
			FX.Tween(hum, 0.12, { Volume = 0 })
			-- it lets go: only the thin core stays, then what glows after
			for k, x in lines do x.beam.TextureMode, x.beam.TextureLength = Enum.TextureMode.Stretch, 1 end
			FX.run(0.32, 0, function(x)
				for k, s in lines do s.beam.Texture = FX.Sheet[(x < 0.35 and "rcore" or "rember") .. k % 2] end
				draw(t0, x < 0.35 and 0.1 or FX.ss(0.35, 1, x), true)
			end, function() host:Destroy() end)
		end
		local now = 0
		run = FX.run(d.time + 0.1, 0, function(_, t) now = t draw(t, 0) end, function() let(now) end)
		return { stop = function() let(math.max(now, 0.07)) end }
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
				local long = 1 + 9.5 * FX.out(q, 1.6)
				put(host.Position - way * long * 0.5, host.Position + way * long * 0.5)
				if q - last > 0.05 then last = q other() end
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
		-- the way it went stands in the air behind it, as a bolt that keeps changing
		local a0, a1 = spot(host, d.from), spot(host, d.from)
		local way = strip(host, a0, a1, "rfork", 3.4, 3.4, 1.3)
		way.TextureMode = Enum.TextureMode.Wrap
		-- arcs that hang on to it
		local arcs = {}
		for k = 1, 2 do
			local p, q = spot(host), spot(host)
			local x = strip(host, p, q, "rcore" .. k - 1, 3.4, 1, 1.9)
			x.TextureMode, x.TextureLength, x.Segments, x.Transparency = Enum.TextureMode.Wrap, 9, 4, key({ 0, 0 }, { 0.6, 0.15 }, { 1, 1 })
			arcs[k] = { from = p, to = q, beam = x }
		end
		local l = light(host, 20, 2)
		l.Color = AIR
		local next = 0
		FX.sound(d.from, "boltSnap", 3, 0.8, 0, 0.07, 0.15, nil, 4)
		FX.sound(d.from, "boltZap", 1.6, 0.9, 0.362, 0.2, 0.25, nil, 5)
		FX.flash(d.from, AIR, 20, 2.6, 0.2)
		FX.shake(d.from, 0.3, 0.2)
		return Kit.flight(d, life, function(at, t)
			local far = (at - d.from).Magnitude
			local tail = at - d.dir * math.min(long, far + 3)
			put(tail, at)
			host.CFrame = CFrame.new(at)
			a0.WorldPosition, a1.WorldPosition = d.from, far > 4 and at - d.dir * math.min(long * 0.6, far) or d.from + d.dir * 0.2
			if t < next then return end
			next = t + 0.045
			other()
			way.TextureLength = 48
			way:SetTextureOffset(r(0, 1))
			l.Brightness = r(1.4, 2.4)
			for _, x in arcs do
				local off = rng:NextUnitVector() * 0.9
				x.from.WorldPosition, x.to.WorldPosition = at - d.dir * r(1, 4) + off, tail + d.dir * r(0, 4) - off
				x.beam:SetTextureOffset(r(0, 1))
			end
		end, function(at)
			b.Enabled, l.Enabled = false, false
			for _, x in arcs do x.beam.Enabled = false end
			host.CFrame = CFrame.new(at)
			a0.WorldPosition, a1.WorldPosition = d.from, at
			way.TextureMode, way.TextureLength = Enum.TextureMode.Stretch, 1
			FX.run(0.45, 0, function(x)
				way.Texture = FX.Sheet[x < 0.4 and "rcore0" or "rember0"]
				way.Transparency = NumberSequence.new(x < 0.4 and 0.1 or FX.ss(0.4, 1, x))
			end, function() host:Destroy() end)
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
		-- { from, till, picture, how clear at its end }
		local PLAN = { { 0, 0.05, "rbolt" .. 1 - pick, 0 }, { 0.065, 0.13, "rbolt" .. pick, 0 }, { 0.13, 0.22, "rcore" .. pick, 0.35 }, { 0.22, 0.42, "rember" .. pick, 1 } }
		local x = strip(host, top, foot, PLAN[1][3], high / 2, high / 2, 1.5)
		x.Enabled, x.Segments = false, 12
		local off, now = false, nil
		FX.run(W + 0.43, 0, function(_, t)
			if off then return end
			local g = t - W
			if g < 0 then
				tell.Rate, l.Brightness = 12 + 40 * t / W, 1.6 * t / W * r(0.4, 1)
				return
			end
			local k
			for i, p in PLAN do if g >= p[1] and g < p[2] then k = i end end
			x.Enabled = k ~= nil
			l.Brightness = 3 * math.exp(-g / 0.09)
			if not k then return end
			local p = PLAN[k]
			if k ~= now then now, x.Texture = k, FX.Sheet[p[3]] end
			local c = p[4] * FX.ss(p[1], p[2], g)
			x.Transparency = key({ 0, 1 }, { 0.3, c }, { 1, c })
		end, function() x:Destroy() end)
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
			off, tell.Enabled, x.Enabled = true, false, false
			l.Brightness = 0
		end }
	end
