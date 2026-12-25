-- KuraiOldForms 2026-12-25 (SmexyWaffles: "redo all the old moves"): the older wind jutsu out of the same filmed vapour, leaves and dust as Cutting Gust. Client only. Server: InkJutsu.InkForms.
-- Tools: InkWind (View.Wind); the dragon, the copies and the seals: InkDragon, InkBolts, InkSeals. Nothing stays on the floor.
return function(View)
	local FX, Kit, W = View.FX, View.Kit, View.Wind
	local ss, out, V3, C = FX.ss, FX.out, Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local TAU, BOX, BALL = math.pi * 2, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShape.Sphere
	local vapour, streaky, leaves, floor, band, lay, fade, hoop, burst, swish, cut = W.vapour, W.streaky, W.leaves, W.floor, W.band, W.lay, W.fade, W.hoop, W.burst, W.swish, W.cut
	local function off(list) for _, e in list do e.Enabled = false end end
	View.Set = View.Set or {}
	for _, n in { "Veil", "Swirl", "Sweep", "Eye", "Blades", "Dragon", "Twins", "Seals" } do View.Charge["Wind_" .. n] = W.gather end

	-- air that keeps rushing somewhere
	local function rushing(host, volume, speed, reach)
		local s = Instance.new("Sound")
		s.SoundId, s.Looped, s.Volume, s.PlaybackSpeed = "rbxassetid://" .. FX.Sound.airGo, true, 0, speed
		s.RollOffMinDistance, s.RollOffMaxDistance, s.RollOffMode, s.Parent = 14, reach or 140, Enum.RollOffMode.InverseTapered, host
		local eq = Instance.new("EqualizerSoundEffect")
		eq.LowGain, eq.MidGain, eq.HighGain, eq.Parent = -9, 0, 4, s
		s:Play()
		FX.Tween(s, 0.3, { Volume = volume })
		return s
	end
	-- a ring of air in four quarters whose wall can lean: inwards like a dome (lean > 0) or outwards like a whirl (lean < 0). set(spin, rad, w, lean)
	local function ring(host, turn, clear, speed)
		local list = {}
		for i = 1, 4 do list[i] = band(host, { speed = speed, long = 8, seg = 8, clear = { { 0, clear }, { 0.5, clear + 0.06 }, { 1, clear } } }) end
		return list, function(spin, rad, w, lean)
			local up, side = V3(0, math.cos(lean), 0), math.sin(lean)
			local function at(a)
				local o = V3(math.cos(a), 0, math.sin(a))
				return turn * (o * rad), turn * V3(math.sin(a), 0, -math.cos(a)), turn * (up - o * side)
			end
			for i, it in list do
				local p0, t0, f0 = at(spin - i * TAU / 4)
				local p1, t1, f1 = at(spin - (i + 1) * TAU / 4)
				lay(it, p0, t0, f0, p1, t1, f1, w, w, rad * 0.5523, rad * 0.5523)
			end
		end
	end
	-- two hoops that open from a place to where it still hurts
	local function open(at, reach, face)
		local host = FX.host(CFrame.new(at), Vector3.one * 0.2, 1)
		local a, sa = hoop(host, CFrame.Angles(0.12, 0, 0.1), 0.15, 8)
		local b, sb = hoop(host, (face or CFrame.identity) * CFrame.Angles(1.3, 0, 0.3), 0.35, -8)
		FX.run(0.3, 0, function(x)
			local far = 1 + (reach * 0.95 - 1) * out(x, 2.4)
			sa(x * 9, far, reach * 0.36 * (1 - 0.4 * x))
			sb(-x * 7, far * 0.8, reach * 0.28 * (1 - 0.4 * x))
			fade(a, x ^ 1.4)
			fade(b, x ^ 1.2)
		end, function() host:Destroy() end)
	end
	-- dust and grit of the ground there, blown along; few over grass
	local function dirt(host, g, dust, grit, speed)
		local list = {}
		if g and View.Stones then
			local few = g.leaf == "green" and 0.35 or 1
			table.insert(list, streaky(View.Stones.dust(host, g.rock, { life = { 0.35, 0.7 }, speed = speed, size = { 0.6, 1.4 }, spread = Vector2.new(16, 16), shape = BOX, rate = dust * few, clear = 0.48, z = -0.3, drag = 2.5, pull = V3(0, 3, 0) }), 0.9))
			table.insert(list, View.Stones.grit(host, g.rock, { life = { 0.4, 0.8 }, speed = speed, size = 0.14, spread = Vector2.new(24, 24), shape = BOX, rate = grit }))
		end
		return list
	end

	---------------------------------------------------------------- WIND VEIL: air packed so tight that it stands. It races sideways, layer over layer, one this way and one the other. d: at (CFrame), width, height, time, age
	View.Set.Wind_Veil = function(d)
		local age = d.age or 0
		local left, half, high = d.time - age, d.width / 2, d.height
		local host = FX.host(d.at, V3(1, 1, 1), left + 2.5)
		local list, rows = {}, 7
		for i = 1, rows do
			for layer = 1, 2 do
				local c = (layer == 1 and 0.2 or 0.45) + 0.4 * math.max(0, i / rows - 0.5)
				local it = band(host, { speed = (layer == 1 and 1 or -1) * r(3.4, 5.2), long = r(13, 19), seg = 12, z = layer * 0.2, clear = { { 0, 1 }, { r(0.12, 0.3), c + 0.12 }, { 0.5, c }, { r(0.7, 0.88), c + 0.12 }, { 1, 1 } } })
				it.reach, it.reach2 = r(0.82, 1.1), r(0.82, 1.1)
				it.y, it.z, it.beat, it.w = (i - 0.45) / rows * high, layer == 1 and 0.5 or -0.7, r(0, 6), high / rows * r(1.5, 2)
				table.insert(list, it)
			end
		end
		-- vapour and leaves swept along in it: one stream from each side
		local on = {}
		for _, s in { -1, 1 } do
			local side = FX.host(d.at * CFrame.new(s * half * 0.55, high * 0.45, s * 0.5) * CFrame.Angles(0, s * math.pi / 2, 0), V3(1.4, high * 0.85, half * 0.8), left + 2.5)
			local e = streaky(vapour(side, "wwisp", { life = { 0.3, 0.55 }, speed = { 24, 44 }, size = { 1, 2.1 }, shape = BOX, spread = Vector2.new(5, 5), rate = 24, clear = 0.42, drag = 1 }), 1.2)
			e.EmissionDirection = Enum.NormalId.Front
			table.insert(on, e)
			local foot = FX.host(d.at * CFrame.new(s * half * 0.5, 0.4, s * 0.4) * CFrame.Angles(0, s * math.pi / 2, 0) * CFrame.Angles(math.rad(8), 0, 0), V3(2, 0.3, half * 0.9), left + 2.5)
			local g = floor(foot.Position, 6)
			for _, x in dirt(foot, g, 26, 12, { 12, 26 }) do x.EmissionDirection = Enum.NormalId.Front table.insert(on, x) end
			if g and g.leaf then for _, x in leaves(side, g.leaf, 9, { life = { 0.5, 0.9 }, speed = { 16, 34 }, spread = Vector2.new(12, 12), shape = BOX, drag = 0.6, pull = V3(0, -3, 0), rate = true }) do x.EmissionDirection = Enum.NormalId.Front table.insert(on, x) end end
		end
		local wind = rushing(host, 0.9, 1.25, 150)
		if age < 0.5 then
			swish(host.Position, 1.3, 0.9, 0.8)
			FX.shake(host.Position, 0.25, 0.3)
		end
		local ending, clock, hurt = nil, 0, 0
		local run = FX.run(left + 1.2, 0, function(_, t, dt)
			clock = t
			hurt *= math.exp(-dt * 5)
			local grown = age > 1 and 1 or out(t / 0.35, 2)
			local gone = ending and ss(ending, ending + 0.45, t) or 0
			for _, it in list do
				local y = it.y * (0.3 + 0.7 * grown) + 0.35 * math.sin(t * 5 + it.beat) + hurt * 1.6 * math.sin(it.beat * 3)
				local z = it.z + hurt * 2 * math.cos(it.beat * 5) + gone * it.z * 3
				local bow = 0.14 * math.sin(t * 6 + it.beat * 2)
				local w = it.w * (1 + 0.12 * math.sin(t * 9 + it.beat)) * (1 - 0.4 * gone)
				-- its ends bend back towards the caster, and no two are equally long
				local back = 0.3
				lay(it, V3(-half * grown * it.reach, y, z - 1.4), V3(1, bow, back).Unit, V3(-bow, 1, 0).Unit, V3(half * grown * it.reach2, y, z - 1.4), V3(1, -bow, -back).Unit, V3(bow, 1, 0).Unit, w, w * 0.85, half * 0.66 * grown, half * 0.66 * grown)
			end
			fade(list, math.max(gone, 1 - t / 0.1))
		end, function() host:Destroy() end)
		return {
			poke = function(e)
				hurt = 1
				burst(e.at, 1, d.at.LookVector, { mist = 6, wisp = 7, dust = 0, grit = 0, leaves = 3 })
				swish(e.at, 1, 1.3)
			end,
			stop = function()
				if ending then return end
				ending = clock
				off(on)
				FX.Tween(wind, 0.4, { Volume = 0 })
				swish(host.Position, 0.9, 0.85)
				task.delay(0.6, function() FX.stop(run) end)
			end,
		}
	end

	---------------------------------------------------------------- EYE OF THE STORM: a dome of turning air. Outside it roars, inside you can see out. d: at, radius, time, age
	View.Set.Wind_Eye = function(d)
		local age, R = d.age or 0, d.radius
		local left = d.time - age
		local _, ground = Kit.flatOn(d.at)
		local list, rings = {}, {}
		-- rings from the ground to the top, each faster than the one below it
		for i, deg in { 7, 24, 41, 58, 75 } do
			local a = math.rad(deg)
			local host = FX.host(CFrame.new(ground + V3(0, math.sin(a) * R, 0)), Vector3.one * 0.2, left + 2)
			local turn = CFrame.Angles(r(-0.06, 0.06), 0, r(-0.06, 0.06))
			local its, set = ring(host, turn, 0.4 + 0.05 * i, 3 + i * 0.6)
			for _, it in its do table.insert(list, it) end
			rings[i] = { set = set, rad = math.cos(a) * R, spin = (2.6 + i * 0.7), w = R * 0.4, lean = a, host = host, high = math.sin(a) * R, beat = r(0, 6) }
		end
		-- and two that lie across, so it is round from every side
		local mid = FX.host(CFrame.new(ground), Vector3.one * 0.2, left + 2)
		local across = {}
		for i, turn in { CFrame.Angles(1.25, 0, 0), CFrame.Angles(0.4, 0, 1.3) } do
			local its, set = hoop(mid, turn, 0.68, 4 * (i * 2 - 3))
			for _, it in its do table.insert(list, it) end
			across[i] = { set = set, spin = 3 * (i * 2 - 3) }
		end
		-- what it drags round over the ground
		local on, runners = {}, {}
		for i = 1, 3 do
			local h = FX.host(CFrame.new(ground), V3(1.6, 1.4, 1), left + 2.5)
			local e = streaky(vapour(h, "wwisp", { life = { 0.25, 0.5 }, speed = { 8, 18 }, size = { 0.9, 2 }, shape = BOX, spread = Vector2.new(12, 12), rate = 20, clear = 0.4, drag = 2 }), 1)
			e.EmissionDirection = Enum.NormalId.Front
			table.insert(on, e)
			local g = floor(ground + V3(math.cos(i * 2.1), 0, math.sin(i * 2.1)) * R, 8)
			for _, x in dirt(h, g, 24, 12, { 8, 20 }) do x.EmissionDirection = Enum.NormalId.Front table.insert(on, x) end
			if g and g.leaf then for _, x in leaves(h, g.leaf, 8, { life = { 0.6, 1.1 }, speed = { 6, 16 }, spread = Vector2.new(30, 30), shape = BOX, pull = V3(0, 3, 0), rate = true }) do table.insert(on, x) end end
			runners[i] = h
		end
		local wind = rushing(mid, 1.1, 0.95, 160)
		if age < 0.5 then
			open(ground + V3(0, 1.5, 0), R * 1.15)
			swish(ground, 1.4, 0.85, 0.9)
			FX.shake(ground, 0.35, 0.4)
		end
		local ending, clock, hurt = nil, 0, 0
		local run = FX.run(left + 1.2, 0, function(_, t, dt)
			clock = t
			hurt *= math.exp(-dt * 5)
			local grown = age > 1 and 1 or out(t / 0.4, 2)
			local gone = ending and ss(ending, ending + 0.45, t) or 0
			local wide = grown * (1 + 0.5 * gone)
			for _, x in rings do
				x.host.CFrame = CFrame.new(ground + V3(0, x.high * grown, 0))
				x.set(t * x.spin + x.beat, x.rad * wide * (1 + 0.03 * math.sin(t * 7 + x.beat) + hurt * 0.14 * math.sin(x.beat * 7)), x.w * grown, x.lean)
			end
			for i, x in across do x.set(t * x.spin, R * wide * 0.99, R * 0.3 * grown) end
			for i, h in runners do
				local a = -t * 4.2 + i * TAU / 3
				local p = ground + V3(math.cos(a), 0, math.sin(a)) * R * grown + V3(0, 0.9 + 0.7 * math.sin(t * 3 + i), 0)
				h.CFrame = CFrame.lookAt(p, p + V3(math.sin(a), 0.1, -math.cos(a)))
			end
			fade(list, math.max(gone, 1 - t / 0.12))
		end, function() for _, x in rings do x.host:Destroy() end mid:Destroy() end)
		return {
			poke = function(e)
				hurt = 1
				burst(e.at, 1, nil, { mist = 6, wisp = 8, dust = 0, grit = 0, leaves = 3 })
				swish(e.at, 1, 1.3)
			end,
			stop = function()
				if ending then return end
				ending = clock
				off(on)
				FX.Tween(wind, 0.4, { Volume = 0 })
				swish(ground, 1.1, 0.8, 0.6)
				task.delay(0.6, function() FX.stop(run) end)
			end,
		}
	end

	---------------------------------------------------------------- SEEKING SWIRL: a small whirl on its point that bends towards its target. d: from, dir, speed, range, size, homing, target
	View.Fly.Wind_Swirl = function(d)
		local s = d.size / 1.45 -- drawn a good deal bigger than its point: what hits you is the whole whirl round it (radius and body together)
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, d.range / d.speed + 4)
		local all, hoops = {}, {}
		for i, o in { { -1.1, 0.35, 0.1, 13 }, { -0.35, 0.75, 0.16, 11 }, { 0.5, 1.15, 0.24, 10 }, { 1.35, 1.6, 0.36, 8 } } do -- height, how wide, clear, how fast
			local h = FX.host(CFrame.new(d.from), Vector3.one * 0.2, d.range / d.speed + 4)
			local list, set = ring(h, CFrame.Angles(0.07 * i, 0, 0.06 * i), o[3], o[4])
			for _, it in list do table.insert(all, it) end
			hoops[i] = { host = h, set = set, o = o }
		end
		local wisp = vapour(host, "wwisp", { life = { 0.3, 0.55 }, speed = { 1, 5 }, size = { 0.6 * s, 1.2 * s }, rate = 30, clear = 0.42, roll = 420 })
		local mist = vapour(host, "wmist", { life = { 0.25, 0.4 }, speed = { 0, 1 }, size = { 0.7 * s, 1.1 * s }, rate = 16, clear = 0.6, drag = 0, roll = 700 })
		local g = floor(d.from, 7)
		local on = { wisp, mist }
		if g and g.leaf then for _, e in leaves(host, g.leaf, 14, { life = { 0.4, 0.8 }, speed = { 3, 8 }, drag = 1, pull = V3(0, -3, 0), rate = true }) do table.insert(on, e) end end
		local low = W.wake(d.dir, 2.2, { dust = 26, grit = 12, leaves = 8 })
		local wind = rushing(host, 0.8, 1.7, 110)
		swish(d.from, 1.1, 1.25, 0.5)
		return View.hunt(d, function(at, dir, t, gone)
			host.CFrame = CFrame.new(at)
			-- it leans the way it goes
			local lean = CFrame.lookAt(at, at + dir * V3(1, 0.3, 1)) * CFrame.Angles(-0.45, 0, 0)
			local k = (0.3 + 0.7 * out(t / 0.12, 2)) * (1 + 1.3 * gone) * s
			for _, h in hoops do
				h.host.CFrame = lean * CFrame.new(0, h.o[1] * k + 0.1 * math.sin(t * 20 + h.o[1] * 4), 0)
				h.set(t * (h.o[4] * 2.2), h.o[2] * k, 1.05 * k, -0.45)
			end
			fade(all, gone)
			if gone == 0 then low.at(at, t) end
		end, function(at, dir, free)
			off(on)
			low.stop()
			FX.Tween(wind, 0.15, { Volume = 0 })
			if free then return end
			burst(at, 1.1, dir, { mist = 6, wisp = 9, dust = 6, grit = 10, leaves = 9 })
			open(at, 4, CFrame.lookAt(Vector3.zero, dir))
			swish(at, 1.1, 1.25)
			FX.shake(at, 0.35, 0.25)
		end, function()
			for _, h in hoops do h.host:Destroy() end
		end)
	end

	---------------------------------------------------------------- FIELD SWEEP: one broad stroke, low over the ground, that takes along whatever lies there. d: from (on the ground), dir, speed, range, width
	View.Fly.Wind_Sweep = function(d)
		-- it follows the lie of the land from where it starts to where it ends
		local far = FX.ground(d.from + d.dir * d.range, 12)
		local rise = math.clamp((far.Y - d.from.Y) / d.range, -0.4, 0.4)
		local dir = (d.dir + V3(0, rise, 0)).Unit
		local function stroke(high, size, o)
			return cut({ from = d.from + V3(0, high, 0), dir = dir, speed = d.speed, range = d.range, size = size }, o)
		end
		local a = stroke(1.1, d.width, { tilt = 0, lift = 0.16, deep = 0.42, broad = 0.26, mist = 56, loud = 1.5, pitch = 0.8, burst = 1.5, thin = { n = 7, x = d.width * 0.42, y = 0.6, z = { 1, 5 }, long = { 10, 20 }, w = { 0.7, 1.6 }, clear = 0.38 }, wake = { dust = 110, grit = 80, leaves = 44, size = { 0.9, 2 }, lean = 1.2, fast = 52 } })
		local b = stroke(3, d.width * 0.8, { tilt = r(-0.06, 0.06), lift = 0.3, deep = 0.5, broad = 0.22, mist = 24, loud = 0.01, pitch = 1, burst = 0.8, thin = { n = 3, x = d.width * 0.3, y = 0.7, z = { 2, 5 }, long = { 8, 15 }, w = { 0.6, 1.2 }, clear = 0.45 }, wake = { dust = 0, grit = 0, leaves = 0 } })
		task.delay(0.15, swish, d.from + d.dir * 16, 1, 0.95, 0.6)
		local g = floor(d.from, 6)
		if g and g.leaf then FX.sound(d.from + d.dir * 10, "airLeaves", 0.9, 0.95) end
		FX.shake(d.from, 0.3, 0.35)
		return { stop = function(e) a.stop(e) b.stop(e) end }
	end
	View.Hit.Wind_Sweep = View.Hit.Wind_Gust

	---------------------------------------------------------------- HUNDRED BLADES: strokes of wind that come down over a wide area. Three pictures to every one that hurts. d: at, wait, radius
	View.Strike.Wind_Blades = function(d)
		local lie, ground = Kit.flatOn(d.at)
		local dead = false
		for k = 1, 3 do
			local a, far = r(0, TAU), k == 1 and 0 or r(0.35, 0.8) * d.radius
			local at = ground + lie:VectorToWorldSpace(V3(math.cos(a) * far, 0, math.sin(a) * far))
			local fall, late = 0.22, k == 1 and 0 or r(-0.06, 0.12)
			task.delay(math.max(d.wait - fall + late, 0), function()
				if dead then return end
				local slant = V3(r(-10, 10), 34, r(-10, 10))
				local blade = cut({ from = at + slant, dir = -slant.Unit, speed = slant.Magnitude / fall, range = slant.Magnitude, size = k == 1 and 7 or 5 }, { tilt = r(0, TAU), lift = 0, deep = 0.7, broad = 0.28, mist = 34, loud = k == 1 and 0.55 or 0.01, pitch = r(1.3, 1.6), burst = 1, thin = { n = 2, x = 0.8, y = 0.4, z = { 1, 3 }, long = { 9, 15 }, w = { 0.5, 1.1 }, clear = 0.3 }, wake = { dust = 0, grit = 0, leaves = 0 } })
				task.delay(fall, function()
					blade.stop({ at = at })
					if dead then return end
					burst(at + V3(0, 0.6, 0), k == 1 and 1.15 or 0.75, nil, { mist = 4, wisp = 5, dust = k == 1 and 7 or 4, grit = k == 1 and 10 or 5, leaves = k == 1 and 5 or 2 })
					if k > 1 then return end
					open(at + V3(0, 0.7, 0), d.radius)
					swish(at, 0.7, 1.35)
					FX.shake(at, 0.25, 0.18)
				end)
			end)
		end
		return { stop = function() dead = true end }
	end

	---------------------------------------------------------------- GALE DRAGON: a dragon you can half see through; the air streams off its whole length
	View.Fly.Wind_Dragon = function(d)
		local coils, wind, low = {}, nil, W.wake(d.dir, 5, { dust = 60, grit = 34, leaves = 26, size = { 0.8, 1.7 }, fast = 46 })
		return View.dragon(d, {
			scale = 1.15, pieces = 15,
			dress = function(p, name)
				p.CastShadow = false
				if name == "eyes" then
					p.Material, p.Color = Enum.Material.Neon, C(236, 255, 246)
				else
					p.Material, p.Color, p.Transparency = Enum.Material.SmoothPlastic, C(206, 222, 218), 0.42
				end
			end,
			born = function(me)
				local lit = Instance.new("Highlight")
				lit.FillColor, lit.FillTransparency, lit.OutlineColor, lit.OutlineTransparency, lit.DepthMode = C(226, 240, 236), 0.86, C(244, 255, 250), 0.35, Enum.HighlightDepthMode.Occluded
				lit.Parent = me.model
				local time = d.range / d.speed + 6
				local g = floor(d.from, 8)
				for i = 1, 7 do
					local host = FX.host(CFrame.new(d.from), V3(2, 2, 3), time)
					local its, set = hoop(host, CFrame.Angles(math.pi / 2, 0, r(-0.3, 0.3)), 0.3, 9 * (i % 2 * 2 - 1))
					local on = {
						streaky(vapour(host, "wwisp", { life = { 0.25, 0.5 }, speed = { 6, 18 }, size = { 0.9, 2 }, shape = BOX, spread = Vector2.new(12, 12), rate = 0, clear = 0.36, drag = 2, z = 0.6 }), 1),
						vapour(host, "wmist", { life = { 0.3, 0.55 }, speed = { 1, 5 }, size = { 0.9, 1.8 }, shape = BOX, rate = 0, clear = 0.58 }),
					}
					on[1].EmissionDirection = Enum.NormalId.Back
					if g and g.leaf and i % 2 == 1 then for _, e in leaves(host, g.leaf, 8, { life = { 0.5, 1 }, speed = { 3, 12 }, shape = BOX, drag = 1.2, rate = true }) do table.insert(on, e) end end
					fade(its, 1)
					coils[i] = { host = host, its = its, set = set, on = on, beat = r(0, 6) }
				end
				wind = rushing(coils[1].host, 1.6, 0.8, 240)
				burst(d.from, 1.6, d.dir, { mist = 8, wisp = 10 })
				open(d.from, 5, CFrame.lookAt(Vector3.zero, d.dir))
				swish(d.from, 1.8, 0.6, 1)
				FX.shake(d.from, 0.5, 0.4)
			end,
			each = function(me, t, _, dead)
				if not dead then low.at(me.pos, t) end
				for i, x in coils do
					local s = (i - 0.4) / #coils * me.long * 0.95
					local at = me.at(s)
					for n, e in x.on do
						e.Enabled = at ~= nil
						if n <= 2 then e.Rate = n == 1 and 30 or 14 end
					end
					fade(x.its, at and 0 or 1)
					if at then
						x.host.CFrame = at
						local w = 1 - 0.45 * (i / #coils) ^ 2
						x.set(t * 11 + x.beat, (1.75 + 0.2 * math.sin(t * 8 + x.beat)) * w, 1.7 * w)
					end
				end
			end,
			burst = function(_, at, dir)
				low.stop()
				FX.Tween(wind, 0.35, { Volume = 0 })
				burst(at, 2.3, dir, { mist = 14, wisp = 18, dust = 16, grit = 26, leaves = 26 })
				open(at, 8, CFrame.lookAt(Vector3.zero, dir))
				task.delay(0.09, open, at + V3(0, 0.8, 0), 6, CFrame.Angles(0.6, 0.4, 0))
				swish(at, 1.8, 0.7, 1)
				FX.sound(at, "airLeaves", 1, 0.9)
				FX.shake(at, 0.9, 0.45)
			end,
			gone = function()
				for _, x in coils do
					off(x.on)
					fade(x.its, 1)
					task.delay(1.2, function() x.host:Destroy() end)
				end
			end,
		})
	end

	---------------------------------------------------------------- WHIRLWIND TWINS: three of himself, half air, carried along by a whirl round their feet
	View.Set.Wind_Twins = function(d)
		local on, host, its, set, low, wind
		return View.copy(d, {
			dress = function(m, parts)
				for _, p in parts do p.Transparency = math.max(p.Transparency, 0.45) end
				local lit = Instance.new("Highlight")
				lit.FillColor, lit.FillTransparency, lit.OutlineColor, lit.OutlineTransparency, lit.DepthMode = C(214, 234, 228), 0.6, C(244, 255, 250), 0.3, Enum.HighlightDepthMode.Occluded
				lit.Parent = m
			end,
			born = function(body)
				local at = body.root.Position
				host = FX.host(CFrame.new(at - V3(0, 1.6, 0)), V3(2.4, 2.6, 2.4), d.time + 2)
				its, set = hoop(host, CFrame.Angles(0.1, 0, 0.08), 0.22, 9)
				on = { vapour(host, "wwisp", { life = { 0.25, 0.5 }, speed = { 2, 7 }, size = { 0.7, 1.5 }, shape = BOX, rate = 34, clear = 0.4, roll = 300 }), vapour(host, "wmist", { life = { 0.3, 0.5 }, speed = { 1, 4 }, size = { 0.7, 1.4 }, shape = BOX, rate = 16, clear = 0.55 }) }
				local g = floor(at, 7)
				if g and g.leaf then for _, e in leaves(host, g.leaf, 10, { life = { 0.4, 0.8 }, speed = { 3, 9 }, shape = BOX, rate = true }) do table.insert(on, e) end end
				low = W.wake(d.look, 2.6, { dust = 30, grit = 14, leaves = 8 })
				wind = rushing(host, 0.6, 1.5, 100)
				burst(at, 0.9, d.look, { mist = 6, wisp = 7 })
				swish(at, d.k == 1 and 1.2 or 0.5, 1)
			end,
			each = function(t, body)
				local at = body.root.Position
				host.CFrame = CFrame.new(at - V3(0, 1.6, 0))
				set(t * 13, 1.7 + 0.15 * math.sin(t * 9), 1.7)
				if body.moving > 0.3 then low.at(at, t) end
			end,
			blow = function(_, goal)
				task.delay(0.08, function()
					burst(goal, 0.8, d.look, { mist = 4, wisp = 7, dust = 3, grit = 4, leaves = 3 })
					swish(goal, 1, 1.45)
					FX.shake(goal, 0.22, 0.18)
				end)
			end,
			gone = function(body)
				local at = body.root.Position
				off(on)
				low.stop()
				fade(its, 1)
				FX.Tween(wind, 0.2, { Volume = 0 })
				burst(at, 1.1, nil, { mist = 9, wisp = 9, leaves = 8 })
				open(at, 3.2)
				swish(at, 0.7, 1.2)
			end,
		})
	end

	---------------------------------------------------------------- SEAL OF FIVE WINDS: over every seal a small whirl winds itself up, then each lets a blade go
	View.Set.Wind_Seals = function(d)
		return View.seals(d, {
			color = C(214, 240, 230), glow = 1.4,
			born = function(_, ground, _, _, left)
				local host = FX.host(CFrame.new(ground + V3(0, 1, 0)), V3(3.4, 1.4, 3.4), left + 1.4)
				local its, set = ring(host, CFrame.Angles(0.08, 0, 0.1), 0.2, 9)
				local up = FX.host(CFrame.new(ground + V3(0, 2.6, 0)), Vector3.one * 0.2, left + 1.4)
				local its2, set2 = ring(up, CFrame.Angles(-0.1, 0, 0.06), 0.36, 10)
				local on = { vapour(host, "wwisp", { life = { 0.3, 0.55 }, speed = { 2, 7 }, size = { 0.6, 1.3 }, shape = BOX, rate = 6, clear = 0.42, roll = 300, pull = V3(0, 7, 0) }) }
				local g = floor(ground, 4)
				if g and g.leaf then for _, e in leaves(host, g.leaf, 8, { life = { 0.4, 0.8 }, speed = { 2, 7 }, shape = BOX, pull = V3(0, 5, 0), rate = true }) do table.insert(on, e) end end
				FX.run(left, 0, function(q, t)
					on[1].Rate = 6 + 34 * q
					set(t * (6 + 9 * q), 1.9 - 0.7 * q, 1.9, -0.5)
					set2(t * (7 + 9 * q), 2.7 - 0.8 * q, 1.8, -0.6)
					fade(its, 1 - ss(0, 0.25, q))
					fade(its2, 1 - ss(0.2, 0.6, q))
				end, function() off(on) fade(its, 1) fade(its2, 1) end)
			end,
			all = function(_, left) FX.sound(d.at, "airRise", 1.1, 0.8, nil, left, 0.3, left * 0.6, -6) end,
			go = function(k, g)
				burst(g + V3(0, 1.8, 0), 1, nil, { mist = 6, wisp = 8, dust = 5, grit = 6, leaves = 4 })
				if k == 1 then swish(d.at, 1.5, 1, 0.8) FX.shake(d.at, 0.4, 0.3) end
			end,
		})
	end
	View.Fly.Wind_Seals = function(d)
		return cut({ from = d.from, dir = d.dir, speed = d.speed, range = d.range, size = 5 }, { tilt = r(0, TAU), lift = 0, deep = 0.6, broad = 0.26, mist = 30, loud = 0.5, pitch = 1.3, burst = 0.9, thin = { n = 3, x = 1.2, y = 0.8, z = { 1, 3 }, long = { 7, 12 }, w = { 0.5, 1 }, clear = 0.38 }, wake = { dust = 0, grit = 0, leaves = 0 } })
	end
end
