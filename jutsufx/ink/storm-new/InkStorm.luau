-- KuraiStorm 2026-12-25 (SmexyWaffles): what the PvP moves THUNDER STEP and NEEDLE RAIN look like, in the look of Thunderbolt and its family: the same pictures (white core, bright blue edge),
-- another shape per flash, short crackles after. A test: NOT in the game. Same shape as the other Ink modules, so it can be named in InkView's list behind InkLightning. Server side: Moves.luau.
return function(View)
	local FX, Kit = View.FX, View.Kit
	local V3, C = Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local AIR = C(150, 184, 255)
	local GRID1, GRID2 = Enum.ParticleFlipbookLayout.None, Enum.ParticleFlipbookLayout.Grid2x2
	local HOT = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(255, 255, 255)), ColorSequenceKeypoint.new(0.2, C(196, 218, 255)), ColorSequenceKeypoint.new(0.5, C(84, 134, 255)), ColorSequenceKeypoint.new(1, C(30, 50, 140)) })
	local BEAT = 0.045 -- seconds a shape stands

	local function key(...)
		local list = {}
		for _, k in { ... } do table.insert(list, NumberSequenceKeypoint.new(k[1], k[2])) end
		return NumberSequence.new(list)
	end
	---------------------------------------------------------------- the tools of InkLightning, only what is needed here
	local function shape(host, kind, wide, life, z)
		local e = FX.dust(host, kind, { fire = 1, life = { life, life }, speed = { 0, 0 }, size = { wide / 2, wide / 2 }, turn = 0, roll = 0, drag = 0, spread = Vector2.zero, z = z })
		e.LightEmission, e.Brightness, e.Transparency, e.LockedToPart = 0, 1.5, NumberSequence.new(0), true
		e.Size, e.FlipbookBlendFrames, e.Orientation = NumberSequence.new(wide / 2), false, Enum.ParticleOrientation.FacingCameraWorldUp
		return e
	end
	-- tufts of small arcs
	local function knots(host, wide, rate)
		local e = shape(host, "rcrown", wide, 1, 2)
		e.Lifetime, e.LightEmission, e.Rotation = NumberRange.new(0.05, 0.09), 0.2, NumberRange.new(-180, 180)
		if rate then e.Rate, e.Enabled = rate, true end
		return e
	end
	local function glow(host, size, life, z)
		local e = shape(host, "f9glow", 1, life, z)
		e.FlipbookLayout, e.Color, e.LightEmission, e.Size = GRID1, ColorSequence.new(C(178, 206, 255)), 1, size
		return e
	end
	local function lamp(host, range)
		local l = Instance.new("PointLight")
		l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = AIR, range, 0, false, host
		return l
	end
	local function strip(host, name, w0, w1, z)
		local a, b, x = Instance.new("Attachment"), Instance.new("Attachment"), Instance.new("Beam")
		a.Parent, b.Parent = host, host
		x.Texture, x.TextureMode, x.TextureLength, x.TextureSpeed = FX.Sheet[name], Enum.TextureMode.Stretch, 1, 0
		x.LightInfluence, x.LightEmission, x.Brightness, x.Color = 0, 0.15, 1.6, ColorSequence.new(Color3.new(1, 1, 1))
		x.Attachment0, x.Attachment1, x.FaceCamera, x.Segments, x.ZOffset = a, b, true, 10, z or 1.5
		x.Width0, x.Width1, x.Parent = w0, w1, host
		return x, a, b
	end
	-- the discharge that creeps over the ground, flat on it
	local function creep(at, wide, life)
		local lie, ground = Kit.flatOn(at)
		local up = lie.UpVector
		local tilt = up.Y < 0.9998 and up.Y > 0.3 and CFrame.fromAxisAngle(Vector3.yAxis:Cross(up).Unit, math.acos(up.Y)) or CFrame.identity
		local e = shape(FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.16, 0), Vector3.one * 0.2, life + 0.3), "rground", wide, life, 0.2)
		e.FlipbookLayout, e.FlipbookBlendFrames, e.Orientation, e.Speed, e.EmissionDirection = GRID2, true, Enum.ParticleOrientation.VelocityPerpendicular, NumberRange.new(0.01), Enum.NormalId.Top
		e.Brightness, e.LightEmission, e.Rotation, e.Transparency = 1.9, 0.3, NumberRange.new(-180, 180), key({ 0, 0.1 }, { 0.7, 0.3 }, { 1, 1 })
		e:Emit(1)
		return ground, tilt
	end
	local function sparks(at, n, speed)
		local e = FX.flecks(FX.host(CFrame.new(at), Vector3.one * 0.2, 1), { life = { 0.3, 0.7 }, speed = { speed * 0.4, speed }, size = 0.3, spread = Vector2.new(180, 180), drag = 2, pull = V3(0, -34, 0) })
		e.Texture, e.FlipbookLayout, e.FlipbookMode = FX.Sheet.zspark, Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
		e.Rotation, e.Squash, e.LightEmission, e.Brightness, e.ZOffset, e.Color = NumberRange.new(-90), NumberSequence.new(0), 1, 4, 2, HOT
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.3, 0.12), NumberSequenceKeypoint.new(1, 0.2, 0.08) })
		e:Emit(n)
	end
	-- a bolt between two places that may move: three shapes, its bare core, what glows after. ends() -> from, to
	local FLASHES = { { 0, 0.05 }, { 0.06, 0.1 }, { 0.115, 0.19 }, { 0.19, 0.31 }, { 0.31, 0.5 } }
	local function bolt(ends, wide, thin, bow)
		local p = ends()
		local host = FX.host(CFrame.new(p), Vector3.one * 0.2, 0.8)
		local x, a, b = strip(host, "rfork", wide, wide * thin)
		local core, now, swing = rng:NextInteger(0, 2), nil, 0
		FX.run(FLASHES[5][2], 0, function(_, t)
			local k
			for i, f in FLASHES do if t >= f[1] and t < f[2] then k = i end end
			x.Enabled = k ~= nil
			if not k then return end
			local from, to = ends()
			local run = to - from
			local long = math.max(run.Magnitude, 0.5)
			run = run.Unit
			local side = run:Cross(math.abs(run.Y) > 0.95 and Vector3.xAxis or Vector3.yAxis).Unit
			if k ~= now then
				now = k
				if k < 4 then swing = r(-1, 1) * (bow or 0) end
				local jag = k < 4
				x.Texture, x.TextureMode, x.TextureLength = FX.Sheet[jag and "rfork" or (k == 4 and "rcore" or "rember") .. core % 2], jag and Enum.TextureMode.Wrap or Enum.TextureMode.Stretch, jag and long * 3 or 1
				x:SetTextureOffset(jag and (core + k) % 3 / 3 or 0)
				local w = math.min(long * 0.62, wide) * (jag and 1 or 0.8)
				x.Width0, x.Width1 = w, w * thin
			end
			x.Transparency = NumberSequence.new(k == 5 and FX.ss(FLASHES[5][1], FLASHES[5][2], t) or k == 4 and 0.35 * FX.ss(FLASHES[4][1], FLASHES[4][2], t) or 0)
			a.WorldCFrame, b.WorldCFrame = CFrame.fromMatrix(from, (run + side * swing).Unit, Vector3.yAxis:Cross(run)), CFrame.fromMatrix(to, (run - side * swing).Unit, Vector3.yAxis:Cross(run))
			x.CurveSize0, x.CurveSize1 = long * 0.3, long * 0.3
		end, function() host:Destroy() end)
	end
	local function middle(char)
		local root = char and char:FindFirstChild("HumanoidRootPart")
		return root and root.Position
	end
	local function hand(char)
		local arm = char and (char:FindFirstChild("Right Arm") or char:FindFirstChild("RightHand"))
		return arm and arm.CFrame * V3(0, -arm.Size.Y / 2 - 0.3, 0) or middle(char)
	end
	local function dust(at, n)
		if not View.Stones then return end
		local _, ground, rock = Kit.flatOn(at)
		View.Stones.dust(FX.host(CFrame.new(ground + V3(0, 0.2, 0)), V3(1.6, 0.2, 1.6), 1.4), rock, { life = { 0.35, 0.7 }, speed = { 6, 13 }, size = { 0.7, 1.5 }, spread = Vector2.new(75, 75), clear = 0.4 }):Emit(n)
	end

	---------------------------------------------------------------- THUNDER STEP: he turns to lightning, passes through them, and it strikes a beat later
	View.Charge.Pvp_ThunderStep = function(d)
		if not middle(d.char) then return end
		local function at() return CFrame.new((middle(d.char) or Vector3.zero) - V3(0, 1.6, 0)) end
		local host = FX.host(at(), V3(1.6, 2, 1.2), d.time + 0.4)
		local e = knots(host, 2.8, 14)
		e.Shape, e.ShapeStyle = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
		local l = lamp(host, 11)
		FX.crackle(host.Position, d.time, 0.4, 2.4)
		FX.sound(host.Position, "boltCoil", 1.2, 1.4, 0.13, d.time, 0.4, d.time * 0.5)
		FX.run(d.time, 0, function(q)
			host.CFrame = at()
			e.Rate, l.Brightness = 14 + 34 * q, 1.8 * q * r(0.4, 1)
		end, function() e.Enabled, l.Brightness = false, 0 end)
	end
	-- d: char, from, to (the middle of the body), time
	View.Fly.Pvp_ThunderStep = function(d)
		-- while he is lightning nobody sees the body
		local body = {}
		for _, p in d.char and d.char:GetDescendants() or {} do if p:IsA("BasePart") or p:IsA("Decal") then table.insert(body, p) end end
		FX.run(d.time + 0.05, 0, function() for _, p in body do p.LocalTransparencyModifier = 1 end end, function() for _, p in body do p.LocalTransparencyModifier = 0 end end)
		local head, foot = V3(0, 1.1, 0), V3(0, -1.9, 0)
		bolt(function() return d.from, d.to end, 6.5, 0.9, 0.05)
		bolt(function() return d.from + head, d.to + head * 0.4 end, 3.4, 0.6, 0.16)
		bolt(function() return d.from + foot, d.to + foot * 0.8 end, 3.4, 0.6, 0.16)
		creep(d.from, 7, 0.32)
		dust(d.from, 5)
		sparks(d.from, 5, 20)
		task.delay(d.time, function()
			creep(d.to, 6, 0.3)
			dust(d.to, 6)
			sparks(d.to, 7, 24)
			glow(FX.host(CFrame.new(d.to), Vector3.one * 0.2, 0.4), key({ 0, 2.6 }, { 0.4, 1.6 }, { 1, 0 }), 0.16, 3):Emit(1)
		end)
		local mid = d.from:Lerp(d.to, 0.5)
		FX.flash(mid, AIR, 26, 2.6, 0.2)
		FX.shake(d.to, 0.28, 0.18)
		FX.sound(d.from, "boltSnap", 2.4, 1, 0, 0.06, 0.12, nil, 3)
		FX.sound(mid, "boltZap", 1.5, 1.2, 0.362, 0.16, 0.2, nil, 3)
		return { stop = function() end }
	end
	-- whoever was passed: it crawls over them and grows until it strikes. d: char, time
	View.Hit.Pvp_ThunderStep = function(d)
		if not middle(d.char) then return end
		local host = FX.host(CFrame.new(middle(d.char)), V3(1.8, 3.6, 1.2), d.time + 0.3)
		local e = knots(host, 2.4, 12)
		e.Shape, e.ShapeStyle = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
		local l = lamp(host, 10)
		FX.crackle(host.Position, d.time, 0.05, 2)
		FX.run(d.time, 0, function(q)
			host.CFrame = CFrame.new(middle(d.char) or host.Position)
			e.Rate, l.Brightness = 12 + 40 * q * q, 1.8 * q * r(0.3, 1)
		end, function() e.Enabled, l.Brightness = false, 0 end)
	end
	-- the second beat: it leaps from him to them. d: by (the caster), char (whom), broken = they got away, it falls short
	View.Strike.Pvp_ThunderStep = function(d)
		local from, to = hand(d.by), middle(d.char)
		if not from or not to then return end
		if d.broken then
			local short = from + (to - from).Unit * math.min((to - from).Magnitude, 20) * 0.6 - V3(0, 1.5, 0)
			bolt(function() return hand(d.by) or from, short end, 3.2, 0.1, 0.3)
			sparks(short, 5, 16)
			FX.sound(from, "boltZap", 1, 1.6, 0.362, 0.08, 0.1)
			return
		end
		local function heart() return middle(d.char) or to end
		bolt(function() return hand(d.by) or from, heart() end, 5.5, 0.85, 0.22)
		bolt(function() return hand(d.by) or from, heart() + V3(0, 0.8, 0) end, 3, 0.5, 0.5)
		creep(to, 8, 0.36)
		dust(to, 6)
		sparks(to, 12, 32)
		local host = FX.host(CFrame.new(to), Vector3.one * 0.2, 0.9)
		glow(host, key({ 0, 3.6 }, { 0.35, 2.4 }, { 1, 0 }), 0.2, 3.2):Emit(1)
		local tuft = knots(host, 5.4)
		tuft.ZOffset = 3
		for _, k in { 0, 0.06, 0.115, 0.24, 0.4, 0.52 } do
			task.delay(k, function()
				if not tuft.Parent then return end
				host.CFrame = CFrame.new(heart())
				tuft.Size = NumberSequence.new(k < 0.2 and 2.7 or 1.5)
				tuft:Emit(k < 0.2 and 2 or 1)
			end)
		end
		FX.flash(to, AIR, 24, 3, 0.24)
		FX.shake(to, 0.45, 0.24)
		FX.sound(to, "boltBurst", 0.9, 0.8, 0.13, 0.1, 0.25, nil, 5)
		FX.sound(to, "boltThunder", 1.6, 0.75, 0.574, 0.25, 0.9, nil, 8)
	end

	---------------------------------------------------------------- NEEDLE RAIN: five needles of light, one after the other, each on a spot that crackles first
	View.Charge.Pvp_NeedleRain = function(d)
		if View.Charge.Lightning_Needle then View.Charge.Lightning_Needle(d) end
	end
	local HIGH, LONG, DROP = 34, 11, 0.075 -- studs it comes from, how long a needle is, seconds it takes to come down
	-- d: at (on the ground), wait, radius, dir (the way the rain leans)
	View.Strike.Pvp_NeedleRain = function(d)
		local lie, ground = Kit.flatOn(d.at)
		local W, s = d.wait, d.radius
		local lean = (V3(0, 1, 0) - (d.dir or Vector3.zero) * 0.22).Unit -- it comes from a little behind, so its way can be read
		local up = ground + lean * HIGH
		-- the warning: small arcs over just the spot that it hits, more and more, and a thin glimmer above
		local spot = FX.host(CFrame.new(ground + V3(0, 0.7, 0)), V3(s * 1.3, 0.2, s * 1.3), W + 1)
		local tell = knots(spot, 1.9, 10)
		tell.LockedToPart, tell.Shape, tell.ShapeStyle = false, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
		local l = lamp(spot, s * 2.6)
		local host = FX.host(CFrame.new(up), Vector3.one * 0.2, W + 1)
		local pin, tail, tip = strip(host, "rneedle", 1.6, 1.6, 1.8)
		pin.TextureMode, pin.TextureLength, pin.Segments, pin.LightEmission, pin.Brightness, pin.Enabled = Enum.TextureMode.Wrap, LONG * 2, 1, 0.2, 1.9, false
		FX.crackle(ground, W - 0.05, 0.05, 1.1)
		local off, half, next = false, 0, 0
		FX.run(W + 0.17, 0, function(_, t)
			if off then return end
			local g = t - W
			if t >= next then
				next = t + BEAT
				half = 0.5 - half
				pin:SetTextureOffset(half)
			end
			if g < 0 then
				local q = t / W
				tell.Rate, l.Brightness = 8 + 34 * q * q, 2 * q * q * r(0.4, 1)
				if g < -DROP then
					-- it draws together up there
					local a = FX.ss(0.55, 1, q)
					pin.Enabled = a > 0.02
					pin.Transparency, pin.Width0, pin.Width1 = NumberSequence.new(1 - 0.5 * a), 0.8, 0.8
					tip.WorldPosition, tail.WorldPosition = up, up + lean * LONG * (0.3 + 0.7 * a)
				else
					local at = up:Lerp(ground, 1 + g / DROP)
					pin.Transparency, pin.Width0, pin.Width1 = NumberSequence.new(0), 2, 2
					tip.WorldPosition, tail.WorldPosition = at, at + lean * LONG * 1.5
				end
				return
			end
			-- it stands in the ground for a moment and burns away from the top
			local x = g / 0.17
			tip.WorldPosition, tail.WorldPosition = ground - lean * 0.6, ground + lean * LONG * (1 - FX.ss(0.25, 1, x))
			pin.Transparency, pin.Width0, pin.Width1 = NumberSequence.new(FX.ss(0.4, 1, x)), 2.2, 2.2
		end, function() pin:Destroy() end)
		task.delay(W, function()
			if off then return end
			tell.Enabled = false
			creep(ground, s * 2.1, 0.3) -- no wider than what it hits
			dust(ground, 4)
			sparks(ground + V3(0, 0.4, 0), 8, 28)
			local at = FX.host(CFrame.new(ground + V3(0, 1.1, 0)), Vector3.one * 0.2, 0.7)
			glow(at, key({ 0, 2.6 }, { 0.35, 1.6 }, { 1, 0 }), 0.16, 2.6):Emit(1)
			local tuft = knots(at, 3.8)
			tuft.Rotation = NumberRange.new(-25, 25)
			for _, k in { 0, 0.06, 0.2 } do task.delay(k, function() if tuft.Parent then tuft:Emit(1) end end) end
			l.Brightness = 3.2
			FX.Tween(l, 0.2, { Brightness = 0 })
			FX.shake(ground, 0.2, 0.14)
			FX.sound(ground, "boltSnap", 2, r(1.15, 1.35), 0, 0.05, 0.1, nil, 3)
			FX.sound(ground, "boltThunder", 1.1, r(0.95, 1.1), 0.574, 0.1, 0.45, nil, 7)
		end)
		return { stop = function()
			off, tell.Enabled, pin.Enabled = true, false, false
			l.Brightness = 0
		end }
	end
end
