-- KuraiRealWind 2026-12-25 (SmexyWaffles: extremely realistic): WIND out of filmed smoke and scanned leaves. Air itself cannot be seen: it shows in the vapour it squeezes out, the dust it
-- takes along (in the colour of that ground) and leaves (green over grass, dry over soil, none over rock or sand). Pictures: vfx-models/elemental-3d/wind-new, vfx-textures/real-wind/SOURCE.md.
-- Cutting Gust and Passing Sickle: a crescent of beams; Coiled Wind: bands of air round a ball; Long Gale: a stream. Nothing stays on the floor. The server decides who is hit.
local Debris = game:GetService("Debris")
return function(View)
	local FX = View.FX
	local ss, out, V3 = FX.ss, FX.out, Vector3.new
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	FX.Sheet.wmist, FX.Sheet.wwisp, FX.Sheet.wstreak = "rbxassetid://77933336512306", "rbxassetid://127066687119348", "rbxassetid://108952643231456"
	FX.Sheet.leafA, FX.Sheet.leafB = "rbxassetid://85307876585745", "rbxassetid://99391360610070"
	FX.Sheet.leafC, FX.Sheet.leafD = "rbxassetid://135882364907235", "rbxassetid://131298563893274"
	-- Pro Sound Effects, Creator Store: a blustery wind with a low howl; a burst of air going by; a hissing burst; a rustle of dry leaves
	FX.Sound.airBed, FX.Sound.airGo, FX.Sound.airHit, FX.Sound.airLeaves = 9113286782, 9114157527, 9118883081, 9114576507
	local BALL, BOX, TAU, WIDE = Enum.ParticleEmitterShape.Sphere, Enum.ParticleEmitterShape.Box, math.pi * 2, Vector2.new(180, 180)
	local AIR = Color3.fromRGB(226, 233, 236)

	---------------------------------------------------------------- tools
	local function key(t, v) return NumberSequenceKeypoint.new(t, v) end
	-- filmed vapour. kind: wmist thick, wwisp threads. o as FX.dust; clear: how thin at its thickest
	local function vapour(host, kind, o)
		local e = FX.dust(host, kind, { life = o.life, speed = o.speed, size = o.size, color = AIR, turn = 180, roll = o.roll or 60, spread = o.spread or WIDE, shape = o.shape or BALL, drag = o.drag or 3, pull = o.pull or V3(0, 1, 0), z = o.z })
		local a, b = o.size[1], o.size[2]
		e.Size = NumberSequence.new({ key(0, a * 0.6), NumberSequenceKeypoint.new(0.3, (a + b) / 2, (b - a) / 2), NumberSequenceKeypoint.new(1, b * 1.3, (b - a) / 2) })
		local c = o.clear or 0.25
		e.Transparency = NumberSequence.new({ key(0, 1), key(0.1, c), key(0.5, c + 0.2), key(1, 1) })
		if o.rate then e.Rate, e.Enabled = o.rate, true end
		return e
	end
	-- leaves that tumble. kind: green, dry
	local LEAF = { green = { "leafC", "leafD" }, dry = { "leafA", "leafB" } }
	local function leaves(host, kind, n, o)
		local list = {}
		for i, name in LEAF[kind] or {} do
			local e = FX.dust(host, name, { life = o.life, speed = o.speed, size = { 0.3, 0.46 }, turn = 180, roll = 200, spread = o.spread or WIDE, shape = o.shape or BALL, drag = o.drag or 1.6, pull = o.pull or V3(0, -9, 0), bright = 1, z = 0.3 })
			e.FlipbookMode, e.FlipbookStartRandom, e.FlipbookFramerate = Enum.ParticleFlipbookMode.Loop, true, NumberRange.new(15, 30)
			e.Size, e.Transparency = NumberSequence.new(0.38, 0.1), NumberSequence.new({ key(0, 0), key(0.85, 0), key(1, 1) })
			if o.rate then e.Rate, e.Enabled = n / 2, true else e:Emit(n // 2 + (i == 1 and n % 2 or 0)) end
			list[i] = e
		end
		return list
	end
	-- the ground under a place: where, what it is made of, which leaves lie there. nil when it is too far below
	local ray = RaycastParams.new()
	ray.FilterType = Enum.RaycastFilterType.Exclude
	local GRASS, SOIL = { [Enum.Material.Grass] = true, [Enum.Material.LeafyGrass] = true }, { [Enum.Material.Ground] = true, [Enum.Material.Mud] = true }
	local function floor(at, deep)
		ray.FilterDescendantsInstances = { FX.Home, workspace:FindFirstChild("Alive"), workspace:FindFirstChild("Projectiles"), workspace:FindFirstChild("KuraiJutsu") }
		local hit = workspace:Raycast(at + V3(0, 2, 0), V3(0, -(deep or 8) - 2, 0), ray)
		if not hit or hit.Material == Enum.Material.Water then return end
		local c = hit.Instance:IsA("Terrain") and hit.Instance:GetMaterialColor(hit.Material) or hit.Instance.Color
		local _, _, rock = FX.ground(at, 2)
		local green = GRASS[hit.Material] or c.G > c.R * 1.02 and c.G > c.B * 1.05
		return { at = hit.Position, rock = rock, leaf = green and "green" or SOIL[hit.Material] and "dry" or nil }
	end

	-- one band of rushing air between two places on a host. A flat Beam is as wide as the Y axis of its ends and runs along their X; the sharp front of the picture lies on the +Y side
	local function band(host, o)
		local a, b, m = Instance.new("Attachment"), Instance.new("Attachment"), Instance.new("Beam")
		a.Parent, b.Parent = host, host
		m.Attachment0, m.Attachment1, m.FaceCamera, m.Segments, m.ZOffset = a, b, o.face or false, o.seg or 14, o.z or 0
		m.Texture, m.TextureMode, m.TextureLength, m.TextureSpeed = FX.Sheet.wstreak, Enum.TextureMode.Wrap, o.long or 9, o.speed or 3
		m.LightInfluence, m.LightEmission, m.Brightness, m.Color, m.Parent = 1, 0, 1.1, ColorSequence.new(AIR), host
		return { a = a, b = b, m = m, clear = o.clear, gone = -1 }
	end
	local function lay(it, p0, run0, front0, p1, run1, front1, w0, w1, c0, c1)
		it.a.CFrame, it.b.CFrame = CFrame.fromMatrix(p0, run0, front0), CFrame.fromMatrix(p1, run1, front1)
		it.m.Width0, it.m.Width1, it.m.CurveSize0, it.m.CurveSize1 = w0, w1, c0, c1
	end
	local function fade(list, gone)
		for _, it in list do
			if math.abs(gone - it.gone) > 0.03 or gone == 1 and it.gone < 1 then
				it.gone = gone
				local s = {}
				for i, k in it.clear do s[i] = key(k[1], 1 - (1 - k[2]) * (1 - gone)) end
				it.m.Transparency = NumberSequence.new(s)
			end
		end
	end
	-- a crescent, nose to -Z, flat in XZ: two halves, each in two layers (the sharp edge, and torn air behind it). reach: half its width; deep: how far its ends trail; w: how broad the air is
	local function crescent(host, reach, deep, w)
		local list, set = {}, {}
		for layer, o in { { 1, 0, 0.12, 5 }, { 2, 0.7, 0.45, 3.2 } } do
			for _, s in { -1, 1 } do
				local it = band(host, { speed = o[4], long = 9 + layer * 2, z = 0.2 / layer, clear = { { 0, o[3] }, { 0.55, o[3] + 0.08 }, { 0.85, 0.65 }, { 1, 1 } } })
				table.insert(list, it)
				table.insert(set, function(k)
					local run = V3(s * 0.32, 0, 1).Unit
					local front = V3(s, 0, -0.32).Unit
					local ww = w * o[1]
					lay(it, V3(0, 0, (o[2] + ww * 0.4) * k), V3(s, 0, 0), V3(0, 0, -1), V3(s * reach, 0, deep + o[2]) * k - front * ww * 0.12 * k, run, front, ww * k, ww * 0.25 * k, reach * 0.62 * k, deep * 0.6 * k)
				end)
			end
		end
		return list, function(k) for _, f in set do f(k) end end
	end
	-- a hoop of air round the Y axis, wide along it
	local function hoop(host, turn, clear, speed)
		local list = {}
		for i = 1, 2 do list[i] = band(host, { speed = speed, long = 7, seg = 16, clear = { { 0, clear }, { 0.5, clear + 0.12 }, { 1, clear } } }) end
		return list, function(spin, rad, w)
			for i, it in list do
				local c = turn * CFrame.Angles(0, spin + i * math.pi, 0)
				local x, y, z = c.XVector, c.YVector, c.ZVector
				lay(it, x * rad, -z, y, -x * rad, z, y, w, w, rad * 4 / 3, rad * 4 / 3)
			end
		end
	end

	-- what the wind tears off the ground on its way: dust, grit, leaves
	local function wake(dir, wide, o)
		local me, last, host = {}, -1, nil
		local up = (dir * (o.lean or 0.6) + V3(0, 0.6, 0)).Unit
		local list = {}
		function me.at(pos, t)
			if t - last < 0.06 then return end
			last = t
			local g = floor(pos, 7)
			if g and not host then
				local side = dir:Cross(Vector3.yAxis)
				side = side.Magnitude > 0.05 and side.Unit or Vector3.xAxis
				host = FX.host(CFrame.fromMatrix(g.at, side, up), V3(wide, 0.2, 1.4), 6)
				me.leaf = g.leaf
				if View.Stones then
					table.insert(list, View.Stones.dust(host, g.rock, { life = { 0.5, 1 }, speed = { 4, 13 }, size = o.size or { 0.9, 1.8 }, spread = Vector2.new(25, 25), shape = BOX, rate = o.dust, clear = 0.42, z = -0.4, pull = V3(0, 3, 0) }))
					table.insert(list, View.Stones.grit(host, g.rock, { life = { 0.4, 0.8 }, speed = { 10, 26 }, size = 0.14, spread = Vector2.new(30, 30), shape = BOX, rate = o.grit }))
				end
				if g.leaf then for _, e in leaves(host, g.leaf, o.leaves, { life = { 0.8, 1.5 }, speed = { 12, o.fast or 26 }, spread = Vector2.new(30, 30), shape = BOX, rate = true }) do table.insert(list, e) end end
			end
			if host then
				for _, e in list do e.Enabled = g ~= nil end
				if g then host.CFrame = host.CFrame.Rotation + g.at + V3(0, 0.15, 0) end
			end
		end
		function me.stop()
			for _, e in list do e.Enabled = false end
			if host then Debris:AddItem(host, 1.8) end
		end
		return me
	end

	-- the air comes apart against something. s: how big; dir: the way it flew
	local function burst(at, s, dir, o)
		o = o or {}
		local host = FX.host(CFrame.new(at), V3(1, 1, 1) * s, 2.2)
		vapour(host, "wmist", { life = { 0.35, 0.7 }, speed = { 6 * s, 15 * s }, size = { 1.1 * s, 2 * s }, clear = 0.2, drag = 5, roll = 140 }):Emit(o.mist or 6)
		vapour(host, "wwisp", { life = { 0.3, 0.6 }, speed = { 8 * s, 18 * s }, size = { 1.1 * s, 2.1 * s }, clear = 0.15, drag = 5, roll = 160, z = 0.5 }):Emit(o.wisp or 5)
		local g = floor(at, 6)
		if not g then return end
		if View.Stones then
			local low = FX.host(CFrame.new(g.at + V3(0, 0.3, 0)), V3(2 * s, 0.4, 2 * s), 2.2)
			View.Stones.dust(low, g.rock, { life = { 0.5, 1.1 }, speed = { 6 * s, 14 * s }, size = { 1 * s, 1.9 * s }, spread = Vector2.new(75, 75), shape = BOX, clear = 0.35 }):Emit(o.dust or 6)
			View.Stones.grit(low, g.rock, { life = { 0.5, 0.9 }, speed = { 14, 30 }, size = 0.16, spread = Vector2.new(65, 65), shape = BOX }):Emit(o.grit or 7)
		end
		if g.leaf then leaves(host, g.leaf, o.leaves or 5, { life = { 0.9, 1.7 }, speed = { 10, 24 }, drag = 2.4 }) end
	end

	---------------------------------------------------------------- before the cast: the air is drawn in to the hand, with what lies about
	local function gather(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local hand = d.char:FindFirstChild("Right Arm") or root
		local time = math.max(d.time, 0.25)
		local host = FX.host(CFrame.new(root.Position), V3(6.4, 5, 6.4), time + 1.2)
		local list = { vapour(host, "wwisp", { life = { 0.25, 0.4 }, speed = { 7, 11 }, size = { 0.7, 1.3 }, rate = 26, clear = 0.35, drag = 0, roll = 200 }), vapour(host, "wmist", { life = { 0.25, 0.4 }, speed = { 7, 11 }, size = { 0.7, 1.2 }, rate = 16, clear = 0.5, drag = 0, roll = 200 }) }
		local g = floor(root.Position, 6)
		if g and g.leaf then for _, e in leaves(host, g.leaf, 14, { life = { 0.3, 0.42 }, speed = { 6, 10 }, drag = 0, pull = Vector3.zero, rate = true }) do table.insert(list, e) end end
		for _, e in list do e.ShapeInOut, e.SpreadAngle = Enum.ParticleEmitterShapeInOut.Inward, Vector2.new(20, 20) end
		FX.run(time, 0, function() if hand.Parent then host.CFrame = CFrame.new((hand.Position + root.Position) / 2) end end, function() for _, e in list do e.Enabled = false end end)
		FX.sound(root.Position, "airBed", 0.8, 1.7, 0.5, time + 0.05, 0.3, time * 0.7)
	end
	for _, n in { "Gust", "Coil", "Sickle", "Gale" } do View.Charge["Wind_" .. n] = gather end

	---------------------------------------------------------------- one flight for all four. KuraiOneBall 2026-12-24: the server's hit is ahead of the drawn picture; it first flies on to that point and ends there.
	-- draw(at, seconds, far, gone 0..1) every frame; over(at, free) once: free = at the end of its reach, where it thins out
	local flights = {}
	local function glide(d, o)
		local far, goal, stopped, moving = 0, nil, false, nil
		local me = { from = d.from, dir = d.dir, speed = d.speed, wide = o.wide, far = function() return far end }
		flights[me] = true
		local function finish(at)
			FX.stop(moving)
			flights[me] = nil
			local free, t0 = far > d.range - 3, far / d.speed
			o.over(at, free)
			FX.run(free and 0.28 or o.quick or 0.09, 0, function(x, t) o.draw(at + d.dir * d.speed * (free and 0.6 or 0.25) * t, t0 + t, far, x) end, o.gone)
		end
		moving = FX.run(d.range / d.speed + 1, 0, function(_, t)
			far = math.min(d.speed * t, goal or d.range)
			local at = d.from + d.dir * far
			if goal and far >= goal then return finish(at) end
			o.draw(at, t, far, 0)
		end, function() flights[me] = nil end)
		o.draw(d.from, 0, 0, 0)
		return { stop = function(e)
			if stopped then return end
			stopped = true
			local reach = e.at and (e.at - d.from):Dot(d.dir) or far
			local ahead = reach - far
			if ahead > 0.5 and ahead < d.speed * 0.25 then goal = reach else finish(math.abs(ahead) < 4 and d.from + d.dir * far or e.at) end
		end }
	end
	local function facing(d) return CFrame.lookAt(Vector3.zero, d.dir, math.abs(d.dir.Y) > 0.98 and Vector3.xAxis or Vector3.yAxis) end

	---------------------------------------------------------------- CUTTING GUST and PASSING SICKLE: a crescent of squeezed air. The gust is narrow, steep and fast; the sickle lies flat at the waist and takes far more along
	local function cut(d, o)
		local turn = facing(d) * CFrame.Angles(0, 0, o.tilt)
		local host = FX.host(turn + d.from, V3(d.size * 0.8, 0.3, 0.6), d.range / d.speed + 3)
		local list, set = crescent(host, d.size / 2, d.size * o.deep, d.size * o.broad)
		local mist = vapour(host, "wmist", { life = { 0.3, 0.6 }, speed = { 0, 3 }, size = { 0.8, 1.6 }, shape = BOX, rate = o.mist, clear = 0.45, roll = 120, z = -0.3 })
		local wisp = vapour(host, "wwisp", { life = { 0.25, 0.5 }, speed = { 0, 3 }, size = { 0.9, 1.7 }, shape = BOX, rate = o.mist * 0.7, clear = 0.4, roll = 120 })
		local low = wake(d.dir, d.size * 0.7, o.wake)
		FX.sound(d.from, "airGo", o.loud, o.pitch)
		return glide(d, {
			wide = d.size / 2 + 2,
			draw = function(at, t, _, gone)
				host.CFrame = turn + at
				if t < 0.25 then set(0.3 + 0.7 * out(t / 0.16, 2)) end
				fade(list, math.max(gone, 1 - t / 0.06))
				if gone == 0 then low.at(at, t) end
			end,
			over = function(at, free)
				mist.Enabled, wisp.Enabled = false, false
				low.stop()
				if free then return end
				burst(at, o.burst, d.dir)
				FX.sound(at, "airHit", 0.9, 0.85, nil, nil, nil, nil, 4)
			end,
			gone = function()
				for _, it in list do it.m.Enabled = false end
				Debris:AddItem(host, 0.8)
			end,
		})
	end
	View.Fly.Wind_Gust = function(d)
		return cut(d, { tilt = math.rad(r(22, 34)) * (rng:NextInteger(0, 1) * 2 - 1), deep = 0.5, broad = 0.24, mist = 26, loud = 1.3, pitch = 1.1, burst = 1, wake = { dust = 40, grit = 24, leaves = 12, size = { 0.7, 1.5 }, fast = 34 } })
	end
	View.Fly.Wind_Sickle = function(d)
		return cut(d, { tilt = math.rad(r(-9, 9)), deep = 0.42, broad = 0.22, mist = 34, loud = 1.4, pitch = 0.8, burst = 1.15, wake = { dust = 55, grit = 34, leaves = 26, size = { 1, 2 }, fast = 28 } })
	end
	-- it goes through somebody and on; wait until the drawn air is there as well
	local function through(d, fn)
		local late = 0
		for f in flights do
			local off = d.at - f.from
			local reach = off:Dot(f.dir)
			if (off - f.dir * reach).Magnitude < f.wide then late = math.max(late, (reach - f.far()) / f.speed) end
		end
		task.delay(math.clamp(late - 0.03, 0, 0.25), fn)
	end
	View.Hit.Wind_Gust = function(d)
		through(d, function()
			burst(d.at, 0.8, nil, { mist = 4, wisp = 5, dust = 4, leaves = 3 })
			FX.sound(d.at, "airHit", 0.9, 1, nil, nil, nil, nil, 4)
			FX.shake(d.at, 0.25, 0.2)
		end)
	end
	View.Hit.Wind_Sickle = View.Hit.Wind_Gust

	---------------------------------------------------------------- COILED WIND: air wound tight round nothing, vapour and leaves caught in it. It bursts where it lands
	View.Fly.Wind_Coil = function(d)
		local rad = d.size / 2
		local face = facing(d)
		local host = FX.host(face + d.from, V3(1, 1, 1) * rad, d.range / d.speed + 3)
		local all, hoops = {}, {}
		for i, o in { { CFrame.Angles(math.pi / 2, 0, 0.25), 0.1, 7, 1, 0.95 }, { CFrame.Angles(0.5, 0.4, 0.5), 0.2, -6, -13, 0.88 }, { CFrame.Angles(-0.5, 1.2, -0.7), 0.25, 6, 15, 0.8 }, { CFrame.Angles(1.1, 0.3, 1.2), 0.3, -6, 11, 0.7 } } do
			local list, set = hoop(host, o[1], o[2], o[3])
			for _, it in list do table.insert(all, it) end
			hoops[i] = { set = set, o = o }
		end
		local core = vapour(host, "wmist", { life = { 0.22, 0.36 }, speed = { 0, 0.5 }, size = { rad * 0.95, rad * 1.35 }, rate = 34, clear = 0.2, drag = 0, pull = Vector3.zero })
		core.LockedToPart, core.RotSpeed = true, NumberRange.new(380, 620)
		local wisp = vapour(host, "wwisp", { life = { 0.3, 0.55 }, speed = { 1, 5 }, size = { rad * 0.6, rad * 1.1 }, rate = 30, clear = 0.3, roll = 260 })
		local g = floor(d.from, 7)
		local list = { core, wisp }
		if g and g.leaf then for _, e in leaves(host, g.leaf, 12, { life = { 0.4, 0.8 }, speed = { 2, 6 }, drag = 1, pull = V3(0, -4, 0), rate = true }) do table.insert(list, e) end end
		local low = wake(d.dir, 2.4, { dust = 34, grit = 14, leaves = 8, size = { 0.7, 1.4 } })
		FX.sound(d.from, "airGo", 1.2, 0.75)
		FX.sound(d.from, "airBed", 0.9, 2, 2, 0.6, 0.4)
		return glide(d, {
			wide = 5, quick = 0.12,
			draw = function(at, t, _, gone)
				host.CFrame = face * CFrame.Angles(0, 0, t * 5) + at
				local k = (0.25 + 0.75 * out(t / 0.18, 2)) * (1 + 1.4 * gone) * (1 + 0.04 * math.sin(t * 37))
				for _, h in hoops do h.set(t * h.o[4], rad * h.o[5] * k, rad * (0.95 - 0.12 * h.o[5]) * k) end
				fade(all, gone)
				if gone == 0 then low.at(at, t) end
			end,
			over = function(at, free)
				for _, e in list do e.Enabled = false end
				low.stop()
				if free then return end
				burst(at, 1.35, d.dir, { mist = 10, wisp = 9, dust = 12, grit = 14, leaves = 10 })
				-- it unwinds: two hoops open to where it still hurts
				local open = FX.host(CFrame.new(at), V3(1, 1, 1) * 0.2, 1)
				local a, sa = hoop(open, CFrame.Angles(0.12, 0, 0.1), 0.15, 8)
				local b, sb = hoop(open, face * CFrame.Angles(1.3, 0, 0.3), 0.35, -8)
				FX.run(0.38, 0, function(x)
					local far = 1 + ((d.splash or 5.5) * 0.95 - 1) * out(x, 2.4)
					sa(x * 5, far, 1.9 * (1 - 0.4 * x))
					sb(-x * 4, far * 0.8, 1.5 * (1 - 0.4 * x))
					fade(a, x ^ 1.4)
					fade(b, x ^ 1.2)
				end, function() open:Destroy() end)
				FX.sound(at, "airHit", 1.4, 0.7, nil, nil, nil, nil, 7)
				if g and g.leaf then FX.sound(at, "airLeaves", 0.8, 1.1) end
				FX.shake(at, 0.45, 0.3)
			end,
			gone = function()
				for _, it in all do it.m.Enabled = false end
				Debris:AddItem(host, 0.9)
			end,
		})
	end

	---------------------------------------------------------------- LONG GALE: a broad stream at body height that runs on and on, dust, grit and leaves driven along in it
	View.Fly.Wind_Gale = function(d)
		local face, k = facing(d), d.size / 9
		local host = FX.host(face + d.from, V3(8, 4.4, 1) * k, d.range / d.speed + 3)
		local list, thread = {}, {}
		for i = 1, 7 do
			local it = band(host, { face = true, long = r(12, 20), speed = -r(0.5, 1.6), seg = 16, z = i * 0.1, clear = { { 0, 1 }, { 0.12, 0.3 + i % 3 * 0.12 }, { 0.5, 0.45 + i % 3 * 0.1 }, { 1, 1 } } })
			list[i] = it
			thread[i] = { it = it, x = (i - 4) * 1.15 + r(-0.3, 0.3), y = r(-1.7, 1.9), z = r(-3, 4), long = r(15, 25), w = r(1, 2.3), beat = r(0, 6) }
		end
		-- driven ahead of it, a little faster than it goes
		local function drive(kind, o)
			o.shape, o.spread = BOX, Vector2.new(9, 9)
			local e = vapour(host, kind, o)
			e.EmissionDirection = Enum.NormalId.Front
			return e
		end
		local on = { drive("wmist", { life = { 0.4, 0.8 }, speed = { 14, 34 }, size = { 1.2, 2.4 }, rate = 34, clear = 0.42, drag = 2 }), drive("wwisp", { life = { 0.35, 0.7 }, speed = { 14, 34 }, size = { 1.1, 2.2 }, rate = 22, clear = 0.35, drag = 2 }) }
		local low = wake(d.dir, d.size * 0.9, { dust = 70, grit = 44, leaves = 16, size = { 1.1, 2.3 }, lean = 1.3, fast = 40 })
		local g = floor(d.from, 7)
		if g and g.leaf then for _, e in leaves(host, g.leaf, 26, { life = { 0.8, 1.5 }, speed = { 18, 42 }, spread = Vector2.new(14, 14), shape = BOX, drag = 1.2, pull = V3(0, -5, 0), rate = true }) do e.EmissionDirection = Enum.NormalId.Front table.insert(on, e) end end
		FX.sound(d.from, "airGo", 1.2, 0.6)
		FX.sound(d.from + d.dir * 12, "airBed", 1.8, 1.35, 1, math.max(d.range / d.speed - 0.4, 0.5), 0.7, 0.15)
		if g and g.leaf then FX.sound(d.from + d.dir * 10, "airLeaves", 0.6, 1) end
		local X = Vector3.xAxis
		return glide(d, {
			wide = d.size / 2 + 3, quick = 0.2,
			draw = function(at, t, far, gone)
				host.CFrame = face + at
				local fan = 0.2 + 0.8 * ss(0, 10, far)
				for _, s in thread do
					local z0 = s.z
					local z1 = math.min(z0 + s.long, math.max(far, z0 + 0.5))
					local long = z1 - z0
					local y0, y1 = s.y * fan + 0.45 * math.sin(t * 9 + s.beat), s.y * fan + 0.45 * math.sin(t * 9 + s.beat - long * 0.16)
					local tilt = 0.16 * math.cos(t * 9 + s.beat)
					lay(s.it, V3(s.x * fan * k, y0 * k, z0), V3(0, -tilt, 1).Unit, X, V3(s.x * (far > 26 and fan or fan * 0.6) * k, y1 * k, z1), V3(0, tilt, 1).Unit, X, s.w * k * 0.6, s.w * k, long * 0.35, long * 0.35)
				end
				fade(list, math.max(gone, 1 - far / 5))
				if gone == 0 then low.at(at, t) end
			end,
			over = function(at, free)
				for _, e in on do e.Enabled = false end
				low.stop()
				if free then return end
				burst(at, 1.2, d.dir, { mist = 8, wisp = 4, dust = 8 })
				FX.sound(at, "airHit", 0.7, 0.7, nil, nil, nil, nil, 4)
			end,
			gone = function()
				for _, it in list do it.m.Enabled = false end
				Debris:AddItem(host, 1.6)
			end,
		})
	end
	View.Hit.Wind_Gale = function(d)
		through(d, function()
			burst(d.at, 0.8, nil, { mist = 4, wisp = 2, dust = 4, grit = 5, leaves = 3 })
			FX.sound(d.at, "airHit", 0.6, 0.8)
			FX.shake(d.at, 0.25, 0.25)
		end)
	end
end
