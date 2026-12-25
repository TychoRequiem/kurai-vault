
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
