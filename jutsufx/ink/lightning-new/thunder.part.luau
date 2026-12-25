	---------------------------------------------------------------- THUNDERBOLT: it gathers in the hand, then one brush stroke of ink and light is slammed down out of the sky
	-- KuraiInkThunder 2026-12-25: new from the ground up (owner: "from scratch, bigger and flashier"). Bright first (owner: no storm
	-- cloud, less darkness): a brush stroke of blue light in three dimensions round a white-hot line, only its torn edge is ink; roots of light stand up and jump outward in two
	-- pulses, a few dark strokes splash behind them; the blue stroke hangs, sparks run along it, it breaks up.
	-- Pictures: vfx-models/elemental-3d/lightning-new/game_tex.py, meshes and corner points: game_geo.py. Put together by build.py: change thunder.part.luau, not this
	for k, id in --[[PICTURES]] do FX.Sheet["ink_" .. k] = id end
	-- KuraiZonito: small pictures from the ZonitoVisuals library (origin: vfx-textures/zonito/used.md)
	FX.Sheet.zspark, FX.Sheet.zfog, FX.Sheet.zarc = "rbxassetid://16879603071", "rbxassetid://16509877465", "rbxassetid://139406395271055"
	local function strip(e, pic, life, size)
		e.Texture, e.FlipbookLayout, e.FlipbookMode = FX.Sheet[pic], Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
		e.Lifetime, e.Squash = NumberRange.new(life[1], life[2]), NumberSequence.new(pic == "zspark" and -0.8 or 0) -- long thin streaks
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, size, size * 0.4), NumberSequenceKeypoint.new(1, size * 0.8, size * 0.3) })
		e.LightInfluence = 0
		if pic == "zspark" then e.Rotation = NumberRange.new(-90) else e.Orientation, e.Rotation = Enum.ParticleOrientation.FacingCamera, NumberRange.new(-180, 180) end
	end
	--[[SHAPES]]
	local MESH = --[[MESHES]]
	local TURN = --[[TURN]]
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
				p.Size, p.CFrame = m[2] * k, cf * CFrame.new(m[1] * k) * TURN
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

