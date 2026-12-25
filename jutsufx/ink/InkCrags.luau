-- KuraiOldForms 2026-12-25 (SmexyWaffles: "redo all the old moves"): the older earth jutsu out of the same scanned stone as Thrown Stone and Rising Thorns, in the colour of the ground they come from.
-- Client only. Server: InkJutsu.InkForms. Tools: InkRock (View.Stones); the dragon, the copies and the seals: InkDragon, InkBolts, InkSeals. Nothing stays on the floor.
return function(View)
	local FX, Kit, S = View.FX, View.Kit, View.Stones
	if not S then return end
	local ss, out, V3, C = FX.ss, FX.out, Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local TAU, BOX, DISC = math.pi * 2, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShape.Disc
	View.Set = View.Set or {}
	-- the ground's colour for something that wears the ground's own material (that darkens it by itself, S.tone is for the scans): freshly broken, so paler
	local function fresh(rock, pale) return rock.Color:Lerp(Color3.new(1, 1, 1), pale) end
	local function any() return CFrame.Angles(r(0, 6), r(0, 6), r(0, 6)) end

	-- stone that keeps grinding somewhere
	local function grinding(host, volume, speed, reach)
		local s = Instance.new("Sound")
		s.SoundId, s.Looped, s.Volume, s.PlaybackSpeed = "rbxassetid://" .. FX.Sound.stoneRoll, true, 0, speed
		s.RollOffMinDistance, s.RollOffMaxDistance, s.RollOffMode, s.Parent = 14, reach or 160, Enum.RollOffMode.InverseTapered, host
		s:Play()
		FX.Tween(s, 0.2, { Volume = volume })
		return s
	end
	-- dust that rolls out of a place on the ground, with dirt
	local function puff(ground, rock, wide, n, speed)
		local ring = FX.host(CFrame.new(ground + V3(0, 0.4, 0)), V3(wide, 0.3, wide), 2.8)
		S.dust(ring, rock, { life = { 0.6, 1.2 }, speed = { speed * 0.5, speed }, size = { 1, 2 }, spread = Vector2.new(80, 80), shape = DISC, drag = 4, pull = V3(0, 1.4, 0), clear = 0.2 }):Emit(n)
		S.grit(ring, rock, { life = { 0.5, 1 }, speed = { 8, 12 + speed }, size = 0.19, spread = Vector2.new(40, 40), shape = BOX }):Emit(n * 2)
	end
	-- one stone that comes up along its own lean, stands and sinks back. tall: how high it stands; deep: the share that stays in the ground
	local function rise(name, foot, k, tall, deep, rock, o)
		local it
		local up, stand, sink = o.up or 0.13, o.stand or 0.9, o.sink or 0.45
		FX.run(up + stand + sink, o.delay or 0, function(_, t)
			it = it or S.make(name, k, rock, o.soil and S.tone(rock, true) or nil)
			local e = out(t / up, 2.4) + 0.06 * math.sin(math.clamp((t - up * 0.7) / 0.16, 0, 1) * math.pi)
			local shake = t < up * 1.4 and 0.06 or 0
			it.put(foot * CFrame.new(r(-shake, shake), tall * (-deep - 1.05 * (1 - e) - 1.05 * ss(up + stand, up + stand + sink, t)), r(-shake, shake)) * (o.turn or CFrame.identity))
		end, function() if it then it.p:Destroy() end end)
	end

	---------------------------------------------------------------- the ground answers his feet
	local function brace(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local _, ground, rock = Kit.flatOn(root.Position)
		local ring = FX.host(CFrame.new(ground + V3(0, 0.2, 0)), V3(5, 0.3, 5), d.time + 1.6)
		local grit = S.grit(ring, rock, { life = { 0.35, 0.7 }, speed = { 5, 13 }, size = 0.16, spread = Vector2.new(20, 20), shape = BOX, rate = 50 })
		local dust = S.dust(ring, rock, { life = { 0.5, 0.9 }, speed = { 1, 4 }, size = { 0.7, 1.3 }, spread = Vector2.new(50, 50), shape = BOX, rate = 16, clear = 0.4 })
		FX.sound(ground, "stoneLoose", 1.1, 0.9, nil, nil, nil, nil, 6)
		FX.shake(ground, 0.14, d.time)
		task.delay(d.time, function() grit.Enabled, dust.Enabled = false, false end)
	end
	for _, n in { "Pit", "Tremor", "Shell", "Hide", "Dragon", "Twins", "Seals" } do View.Charge["Earth_" .. n] = brace end

	---------------------------------------------------------------- ROLLING BOULDER: it is torn out like Thrown Stone, falls, and rolls over whoever is in the way. d: from (on the ground), dir, speed, range, size
	local ROLL = 6.4
	View.Charge.Earth_Boulder = function(d) View.Charge.Earth_Stone({ char = d.char, time = d.time, size = ROLL }) end
	View.Fly.Earth_Boulder = function(d)
		local life, rad = d.range / d.speed + 1, d.size * 0.46
		local it = S.take(d.from + V3(0, 3, 0), 12)
		if not it then
			local _, _, rock = FX.ground(d.from)
			it = S.make("sboulder", d.size * 1.12, rock)
			it.rock = rock
			it.put(CFrame.new(d.from + V3(0, 3, 0)) * any())
		end
		local rock, turn, first = it.rock, it.cf.Rotation, it.cf.Position
		local axis = V3(d.dir.Z, 0, -d.dir.X).Unit
		local host = FX.host(CFrame.new(d.from), V3(d.size * 0.7, 0.4, 1.4), life + 2.5)
		local on = {
			S.dust(host, rock, { life = { 0.6, 1.2 }, speed = { 2, 7 }, size = { 1.1, 2.3 }, spread = Vector2.new(60, 60), shape = BOX, pull = V3(0, 2, 0), rate = 46, clear = 0.4, z = -0.5 }),
			S.grit(host, rock, { life = { 0.5, 0.9 }, speed = { 8, 20 }, size = 0.2, spread = Vector2.new(40, 40), shape = BOX, rate = 60 }),
		}
		local roll = grinding(host, 2.2, 0.8, 200)
		local landed, chips = false, 0
		local FALL = 0.22
		return Kit.flight(d, life, function(at0, t)
			local ground = FX.ground(at0, 6)
			local far = (at0 - d.from).Magnitude
			local hop = landed and 0.16 * math.abs(math.sin(far * 0.55)) * math.exp(-t) * d.size * 0.3 or 0
			local here = V3(at0.X, ground.Y + rad + hop, at0.Z)
			local q = math.clamp(t / FALL, 0, 1)
			if q < 1 then
				-- from where it hung down to its way, faster and faster, always forward
				local start = first + d.dir * d.speed * t * 0.8
				here = V3(here.X + (start.X - here.X) * (1 - q), here.Y + (start.Y - here.Y) * (1 - q * q), here.Z + (start.Z - here.Z) * (1 - q))
			elseif not landed then
				landed = true
				puff(ground, rock, d.size * 0.8, 9, 14)
				S.chips(ground, rock, 6, { 0.3, 0.7 }, { 5, 12 }, { 8, 18 })
				FX.shake(ground, 0.6, 0.35)
				S.crack(ground, 1.6, 0.7)
			end
			it.put(CFrame.new(here) * CFrame.fromAxisAngle(axis, far / rad) * turn)
			host.CFrame = CFrame.lookAt(ground + V3(0, 0.3, 0) - d.dir * 0.6, ground + V3(0, 0.3, 0) - d.dir * 1.6 + V3(0, 0.8, 0))
			if landed and far > chips then
				chips = far + 7
				S.chips(ground, rock, 2, { 0.2, 0.5 }, { 3, 8 }, { 7, 15 }, d.dir * 8)
				FX.shake(ground, 0.22, 0.25)
			end
		end, function(at)
			for _, e in on do e.Enabled = false end
			FX.Tween(roll, 0.25, { Volume = 0 })
			local cf = it.cf
			it.p:Destroy()
			View.shatter(cf, d.dir, d.size * 1.12, rock, it.color)
			puff(FX.ground(at, 6), rock, d.size, 12, 20)
			FX.shake(at, 0.8, 0.4)
			FX.sound(at, "earthHit", 1.1, 0.6, nil, nil, nil, nil, 8)
		end)
	end

	---------------------------------------------------------------- HUNGRY GROUND: the soil keeps stirring a little; whoever steps on it stands in a mouth that closes. d: at, radius, arm, time, age
	View.Set.Earth_Pit = function(d)
		local age = d.age or 0
		local _, ground, rock = Kit.flatOn(d.at)
		local host = FX.host(CFrame.new(ground + V3(0, 0.15, 0)), V3(d.radius * 0.9, 0.2, d.radius * 0.9), d.time - age + 2)
		local crumbs = S.grit(host, rock, { life = { 0.25, 0.45 }, speed = { 4, 9 }, size = 0.15, spread = Vector2.new(16, 16), shape = BOX })
		local breath = S.dust(host, rock, { life = { 0.7, 1.2 }, speed = { 0.5, 1.6 }, size = { 0.7, 1.3 }, spread = Vector2.new(60, 60), shape = BOX, clear = 0.55 })
		local over, stir = false, 0.8
		if age < 0.5 then
			puff(ground, rock, d.radius, 9, 9)
			S.chips(ground, rock, 5, { 0.2, 0.45 }, { 2, 5 }, { 6, 12 })
			FX.sound(ground, "stoneSlide", 1.2, 0.8, nil, nil, nil, nil, 5)
		end
		local run = FX.run(d.time - age + 1, 0, function(_, t)
			if over or t < stir then return end
			stir = t + r(0.6, 1.3)
			crumbs:Emit(6)
			breath:Emit(2)
			-- now and then the tip of a tooth shows and goes back
			local a = r(0, TAU)
			rise("sthorn" .. rng:NextInteger(0, 2), CFrame.new(ground + V3(math.cos(a), 0, math.sin(a)) * d.radius * 0.55) * CFrame.Angles(0, r(0, 6), 0), 1.2, 0.8, 0.45, rock, { up = 0.18, stand = 0.12, sink = 0.3 })
			FX.sound(ground, "stoneLoose", 0.16, 1.5, nil, 0.2, 0.3)
		end)
		return { stop = function(e)
			if over then return end
			over = true
			FX.stop(run)
			if not e.hit then return end
			-- teeth all round, leaning in; the inner ones a moment later
			local first = r(0, TAU)
			for k = 1, 11 do
				local a = first + k / 11 * TAU
				local dir = V3(math.cos(a), 0, math.sin(a))
				local foot = FX.ground(ground + dir * d.radius * 0.72, 5)
				local tall = r(4.6, 6.4)
				rise("sthorn" .. k % 3, CFrame.lookAt(foot, foot - dir) * CFrame.Angles(-r(0.5, 0.72), 0, r(-0.1, 0.1)) * CFrame.Angles(0, r(0, 6), 0), V3(tall * 0.95, tall, tall * 0.95), tall, 0.08, rock, { up = 0.1, stand = 0.75, sink = 0.5, delay = r(0, 0.03) })
				rise("scrag", CFrame.new(foot + dir * 0.6) * CFrame.Angles(0, r(0, 6), 0), V3(2.6, 2, 2.6), 1.1, 0.1, rock, { up = 0.1, stand = 0.8, sink = 0.45, soil = true })
			end
			for k = 1, 4 do
				local a = first + k * TAU / 4 + 0.4
				local dir = V3(math.cos(a), 0, math.sin(a))
				local foot = ground + dir * d.radius * 0.3
				rise("sthorn" .. k % 3, CFrame.lookAt(foot, foot - dir) * CFrame.Angles(-r(0.15, 0.3), 0, 0) * CFrame.Angles(0, r(0, 6), 0), 3.4, 3.2, 0.1, rock, { up = 0.1, stand = 0.65, sink = 0.5, delay = 0.06 })
			end
			puff(ground, rock, d.radius * 1.3, 16, 18)
			S.chips(ground, rock, 12, { 0.3, 0.8 }, { 4, 13 }, { 12, 26 })
			FX.shake(ground, 0.85, 0.4)
			S.crack(ground, 2.6, 0.75, 1.2)
			FX.sound(ground, "earthUp", 0.8, 0.8, nil, nil, nil, nil, 6)
		end }
	end

	---------------------------------------------------------------- WALKING TREMOR: a swell of broken ground that runs at them; behind it everything lies down again. d: from, dir, speed, range, width, height
	View.Fly.Earth_Tremor = function(d)
		local life = d.range / d.speed + 1
		local side = V3(-d.dir.Z, 0, d.dir.X)
		local host = FX.host(CFrame.new(d.from), V3(d.width, 0.4, 2), life + 2.5)
		local _, _, rock = FX.ground(d.from, 5)
		local on = {
			S.dust(host, rock, { life = { 0.6, 1.2 }, speed = { 5, 13 }, size = { 1.1, 2.3 }, spread = Vector2.new(40, 40), shape = BOX, rate = 70, clear = 0.32, pull = V3(0, 2, 0) }),
			S.grit(host, rock, { life = { 0.5, 1 }, speed = { 10, 26 }, size = 0.2, spread = Vector2.new(34, 34), shape = BOX, rate = 110 }),
		}
		local roll = grinding(host, 2.4, 0.65, 210)
		FX.sound(d.from, "stoneSlide", 1.7, 0.8, nil, nil, nil, nil, 7)
		local GAP, row, shook = 3, 0, 0
		return Kit.flight(d, life, function(at, t)
			local far = (at - d.from).Magnitude
			local ground = FX.ground(at, 6)
			host.CFrame = CFrame.lookAt(ground + V3(0, 0.3, 0), ground + V3(0, 0.3, 0) + d.dir * 0.7 + V3(0, 1, 0))
			while far > row * GAP do
				local mid = d.from + d.dir * row * GAP
				local grow = math.min(1, 0.55 + row * 0.12)
				for k = -2, 2 do
					-- highest in the middle, never in a straight line
					local spot = FX.ground(mid + side * (k * d.width * 0.21 + r(-0.7, 0.7)) + d.dir * r(-0.9, 0.9), 6)
					local tall = d.height * grow * (1 - 0.13 * math.abs(k)) * r(0.75, 1.15)
					local lean = CFrame.lookAt(spot, spot + d.dir) * CFrame.Angles(-r(0.25, 0.55), 0, r(-0.3, 0.3)) * CFrame.Angles(0, r(-0.6, 0.6), 0)
					local when = { up = 0.09, stand = r(0.05, 0.12), sink = 0.3, delay = r(0, 0.03) }
					if k % 2 == 0 then
						rise("scrag", lean, V3(tall * 1.1, tall * 1.5, tall * 0.9), tall * 0.8, 0.12, rock, when)
					else
						-- a slab that is pushed up on its edge
						when.turn = CFrame.Angles(0, 0, math.pi / 2)
						rise("schip" .. rng:NextInteger(1, 2), lean, tall * 1.15, tall, -0.35, rock, when)
					end
				end
				if row % 3 == 0 then S.chips(FX.ground(mid, 6), rock, 3, { 0.25, 0.6 }, { 3, 9 }, { 10, 20 }, d.dir * 9) end
				row += 1
			end
			if t > shook then
				shook = t + 0.18
				FX.shake(at, 0.4, 0.25)
			end
		end, function(at)
			for _, e in on do e.Enabled = false end
			FX.Tween(roll, 0.4, { Volume = 0 })
			local ground = FX.ground(at, 6)
			puff(ground, rock, d.width * 0.8, 12, 14)
			S.chips(ground, rock, 7, { 0.3, 0.7 }, { 4, 11 }, { 9, 20 }, d.dir * 6)
			S.crack(at, 1.4, 0.8, 0.9)
		end)
	end
	View.Hit.Earth_Tremor = function(d)
		local ground, _, rock = FX.ground(d.at, 3)
		S.chips(d.at, rock, 5, { 0.25, 0.55 }, { 4, 11 }, { 8, 18 }, d.dir and d.dir * 6)
		puff(ground, rock, 2.4, 6, 12)
		FX.shake(d.at, 0.4, 0.25)
		S.crack(d.at, 1.5, 1)
	end

	---------------------------------------------------------------- STONE SHELL: slabs lean together over his head. Whoever is inside sees through them. d: at, radius, time, age
	View.Set.Earth_Shell = function(d)
		local age, R = d.age or 0, d.radius
		local left = d.time - age
		local _, ground, rock = Kit.flatOn(d.at)
		local slabs = {}
		for ring, o in { { 12, 15, 1 }, { 33, 13, 0.96 }, { 54, 9, 0.9 }, { 74, 5, 0.85 }, { 90, 1, 1.05 } } do -- degrees up, how many, how big
			for k = 1, o[2] do
				local a, up = (k + ring % 2 * 0.5) / o[2] * TAU + r(-0.04, 0.04), math.rad(o[1])
				local dir = V3(math.cos(a) * math.cos(up), math.sin(up), math.sin(a) * math.cos(up))
				local it = S.make("schip" .. rng:NextInteger(1, 2), V3(4.7, 3.6, 5.6) * o[3] * r(0.92, 1.12), rock)
				-- flat against the dome: its thin side looks outward, its long side runs round
				local round = V3(-math.sin(a), 0, math.cos(a))
				local face = CFrame.fromMatrix(ground + dir * (R - 0.4), round, dir) * CFrame.Angles(r(-0.12, 0.12), r(-0.25, 0.25), r(-0.12, 0.12))
				table.insert(slabs, { it = it, goal = face, dir = dir, late = (ring - 1) * 0.07 + r(0, 0.05), hurt = 0, spin = any() })
			end
		end
		local host = FX.host(CFrame.new(ground + V3(0, 0.3, 0)), V3(R * 2, 0.3, R * 2), left + 2.5)
		if age < 0.5 then
			local ring = S.dust(host, rock, { life = { 0.7, 1.3 }, speed = { 3, 9 }, size = { 1.3, 2.5 }, spread = Vector2.new(70, 70), shape = DISC, clear = 0.2 })
			ring.ShapeStyle = Enum.ParticleEmitterShapeStyle.Surface
			ring:Emit(20)
			S.grit(host, rock, { life = { 0.5, 1 }, speed = { 10, 24 }, size = 0.2, spread = Vector2.new(30, 30), shape = BOX }):Emit(40)
			FX.shake(ground, 0.6, 0.5)
			FX.sound(ground, "earthUp", 1, 0.85, nil, nil, nil, nil, 6)
			FX.sound(ground, "stoneLoose", 1.8, 0.8, nil, nil, nil, nil, 7)
			task.delay(0.42, function() S.crack(ground + V3(0, R, 0), 1.6, 0.8) end)
		end
		local over, thin = false, 0
		local me = game:GetService("Players").LocalPlayer
		local run = FX.run(left + 1, 0, function(_, t, dt)
			-- he who is inside, or looks from inside, has to see
			local mine = me and me.Character and me.Character:FindFirstChild("HumanoidRootPart")
			local inside = mine and (mine.Position - ground).Magnitude < R or (workspace.CurrentCamera.CFrame.Position - ground).Magnitude < R + 1
			local was = thin
			thin += ((inside and 0.62 or 0) - thin) * math.min(dt * 7, 1)
			for _, x in slabs do
				local q = age > 1 and 1 or math.clamp((t - x.late) / 0.22, 0, 1)
				if math.abs(was - thin) > 0.002 then x.it.p.Transparency = thin end
				if q < 1 or x.hurt > 0.01 or not x.lies then
					x.lies = q == 1 and x.hurt <= 0.01
					x.hurt *= math.exp(-dt * 6)
					local e = out(q, 2.2)
					local low = x.goal.Position * V3(1, 0, 1) + V3(0, ground.Y - 4, 0)
					local jolt = x.dir * (0.1 * math.sin(math.clamp((t - x.late - 0.18) / 0.14, 0, 1) * math.pi) - x.hurt * math.cos(t * 34) * 0.5)
					x.it.put(CFrame.new(low:Lerp(x.goal.Position, e) + jolt) * (x.spin:Lerp(x.goal.Rotation, e)))
				end
			end
		end, function() for _, x in slabs do if x.it.p.Parent and not over then x.it.p:Destroy() end end end)
		return {
			poke = function(e)
				for _, x in slabs do
					local far = (x.goal.Position - e.at).Magnitude
					if far < 7 then x.hurt, x.lies = 1 - far / 7, false end
				end
				S.chips(e.at, rock, 7, { 0.25, 0.65 }, { 4, 12 }, { 4, 14 })
				local cloud = FX.host(CFrame.new(e.at), Vector3.one * 1.8, 2)
				S.dust(cloud, rock, { life = { 0.5, 0.9 }, speed = { 5, 13 }, size = { 0.9, 1.7 }, drag = 5, clear = 0.1 }):Emit(8)
				FX.shake(e.at, 0.35, 0.25)
				S.crack(e.at, 1.8, 1)
			end,
			stop = function()
				if over then return end
				over = true
				FX.stop(run)
				-- it falls apart
				for _, x in slabs do
					x.it.p.Transparency = 0
					S.tumble(x.it.p, x.dir * r(1, 6) + V3(r(-2, 2), r(-1, 4), r(-2, 2)), ground.Y, r(1, 4), r(1.3, 1.9))
				end
				puff(ground, rock, R * 1.6, 16, 11)
				FX.shake(ground, 0.5, 0.5)
				FX.sound(ground, "earthDown", 1, 0.85)
				S.crack(ground + V3(0, 4, 0), 1.6, 0.8, 1.2)
			end,
		}
	end

	---------------------------------------------------------------- GRANITE HIDE: plates of stone grow over the body; every blow knocks splinters off them. d: char, time, age
	local PLATES = {} -- part (R6 name first), where on it (share of its half size), how big
	do
		local function add(a, b, x, y, z, k) table.insert(PLATES, { a, b, V3(x, y, z), k }) end
		for _, z in { -1, 1 } do
			for _, x in { -0.52, 0.52 } do
				add("Torso", "UpperTorso", x, 0.5, z, 1.5)
				add("Torso", "LowerTorso", x, -0.45, z, 1.45)
			end
			for _, o in { { "Left Arm", "LeftUpperArm", "LeftLowerArm" }, { "Right Arm", "RightUpperArm", "RightLowerArm" }, { "Left Leg", "LeftUpperLeg", "LeftLowerLeg" }, { "Right Leg", "RightUpperLeg", "RightLowerLeg" } } do
				add(o[1], o[2], 0, 0.45, z, 1.25)
				add(o[1], o[3], 0, -0.45, z, 1.2)
			end
		end
		for _, o in { { "Left Arm", "LeftUpperArm", "LeftLowerArm", -1 }, { "Right Arm", "RightUpperArm", "RightLowerArm", 1 } } do
			add(o[1], o[2], o[4], 0.6, 0, 1.6) -- shoulders
			add(o[1], o[3], o[4], -0.35, 0, 1.3)
		end
		add("Left Leg", "LeftLowerLeg", -1, -0.1, 0, 1.3)
		add("Right Leg", "RightLowerLeg", 1, -0.1, 0, 1.3)
		add("Head", "Head", 0, 0.8, 0.2, 1.3)
	end
	View.Set.Earth_Hide = function(d)
		if not d.char then return end
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local age = d.age or 0
		local left = d.time - age
		local _, ground, rock = Kit.flatOn(root.Position)
		local list = {}
		for i, o in PLATES do
			local part = d.char:FindFirstChild(o[1]) or d.char:FindFirstChild(o[2])
			if part and part:IsA("BasePart") then
				local h = part.Size / 2
				local at = o[3] * h
				local face = math.abs(o[3].Z) == 1 and V3(0, 0, math.sign(o[3].Z)) or V3(math.sign(o[3].X), 0, 0)
				if o[1] == "Head" then face = V3(0, 1, 0) end
				local along = math.abs(face.Y) > 0.5 and Vector3.xAxis or Vector3.yAxis
				local it = S.make("schip" .. rng:NextInteger(1, 2), o[4] * r(0.92, 1.12), rock)
				table.insert(list, { it = it, part = part, off = CFrame.fromMatrix(at + face * 0.05, along, face) * CFrame.Angles(r(-0.15, 0.15), r(-0.5, 0.5), r(-0.15, 0.15)), late = 0.011 * i, hurt = 0, full = it.p.Size, face = face })
			end
		end
		local host = FX.host(CFrame.new(root.Position), V3(2.6, 4.6, 1.8), left + 2)
		local run_off = S.grit(host, rock, { life = { 0.35, 0.6 }, speed = { 0, 2 }, size = 0.13, shape = BOX, rate = 14 })
		if age < 0.5 then
			puff(ground, rock, 3.4, 10, 11)
			S.chips(ground, rock, 6, { 0.2, 0.5 }, { 3, 7 }, { 9, 18 })
			FX.shake(ground, 0.3, 0.3)
			FX.sound(ground, "stoneLoose", 1.6, 1.1, nil, nil, nil, nil, 6)
			S.crack(ground, 1.3, 1.1)
		end
		local over = false
		local run = FX.run(left + 1, 0, function(_, t, dt)
			if not root.Parent then return end
			host.CFrame = root.CFrame
			for _, x in list do
				local q = age > 1 and 1 or math.clamp((t - x.late) / 0.2, 0, 1)
				local e = out(q, 2.2)
				x.hurt *= math.exp(-dt * 9)
				if q < 1 then x.it.p.Size = x.full * math.max(e, 0.05) end
				x.it.put(x.part.CFrame * CFrame.new(x.face * (x.hurt * 0.25 + (1 - e) * 1.4)) * x.off)
			end
		end, function() if not over then for _, x in list do x.it.p:Destroy() end end end)
		return {
			poke = function()
				for _ = 1, 3 do
					local x = list[rng:NextInteger(1, #list)]
					if not x then break end
					x.hurt = 1
					S.chips(x.it.p.Position, rock, 2, { 0.14, 0.34 }, { 4, 10 }, { 5, 13 })
				end
				local cloud = FX.host(CFrame.new(root.Position), V3(1.6, 2.4, 1.2), 1.6)
				S.dust(cloud, rock, { life = { 0.35, 0.65 }, speed = { 3, 9 }, size = { 0.5, 1 }, drag = 5, clear = 0.2 }):Emit(6)
				S.crack(root.Position, 1.1, 1.35)
			end,
			stop = function()
				if over then return end
				over = true
				FX.stop(run)
				run_off.Enabled = false
				local low = root.Parent and FX.ground(root.Position, 2) or ground
				for _, x in list do S.tumble(x.it.p, root.CFrame:VectorToWorldSpace(x.face) * r(3, 7) + V3(0, r(1, 5), 0), low.Y, r(3, 8), r(1, 1.5)) end
				S.crack(low, 1.2, 1, 0.7)
			end,
		}
	end

	---------------------------------------------------------------- MOUNTAIN DRAGON: the ground itself gets up; dirt runs off it the whole way
	View.Fly.Earth_Dragon = function(d)
		local _, ground, rock = Kit.flatOn(d.from)
		local body, spine = fresh(rock, 0.34), fresh(rock, 0.14)
		local hosts, roll = {}, nil
		return View.dragon(d, {
			scale = 1.25, pieces = 14,
			dress = function(p, name)
				if name == "eyes" then
					p.Material, p.Color, p.CastShadow = Enum.Material.Neon, C(255, 122, 30), false
				else
					local c = (name == "head" or name == "jaw") and body or (rng:NextInteger(1, 3) == 1 and spine or body)
					p.Material, p.MaterialVariant, p.Color, p.CastShadow = rock.Material, rock.Variant, c:Lerp(spine, r(0, 0.35)), true
				end
			end,
			born = function()
				local time = d.range / d.speed + 6
				for i = 1, 6 do
					local host = FX.host(CFrame.new(d.from), V3(2, 1.4, 4), time)
					hosts[i] = { host = host, on = {
						S.dust(host, rock, { life = { 0.5, 1 }, speed = { 0.5, 3 }, size = { 0.9, 1.9 }, shape = BOX, pull = V3(0, -2, 0), rate = 0, clear = 0.48, z = -0.5 }),
						S.grit(host, rock, { life = { 0.5, 0.9 }, speed = { 1, 5 }, size = 0.18, shape = BOX, rate = 0 }),
					} }
				end
				roll = grinding(hosts[1].host, 2.6, 0.55, 240)
				puff(ground, rock, 5, 14, 16)
				S.chips(ground, rock, 10, { 0.3, 0.8 }, { 4, 11 }, { 12, 24 })
				-- the ground stands open behind it for a moment
				for k = 1, 7 do
					local a = k / 7 * TAU
					local dir = V3(math.cos(a), 0, math.sin(a))
					local foot = ground + dir * r(1.8, 2.6)
					rise("scrag", CFrame.lookAt(foot, foot + dir) * CFrame.Angles(-r(0.5, 0.9), 0, 0), V3(2.4, 3, 2.2), 1.6, 0.1, rock, { stand = 0.7, soil = true })
				end
				FX.shake(ground, 0.8, 0.5)
				FX.sound(ground, "earthUp", 1.1, 0.7, nil, nil, nil, nil, 7)
				S.crack(ground, 2, 0.65, 1)
			end,
			each = function(me)
				for i, x in hosts do
					local at = me.at((i - 0.5) / #hosts * me.long * 0.95)
					x.on[1].Rate, x.on[2].Rate = 15, 22
					for _, e in x.on do e.Enabled = at ~= nil end
					if at then x.host.CFrame = at end
				end
			end,
			burst = function(_, at, dir)
				FX.Tween(roll, 0.4, { Volume = 0 })
				View.shatter(CFrame.new(at) * any(), dir, 5.6, rock)
				View.shatter(CFrame.new(at - dir * 2.4 + V3(0, 1, 0)) * any(), dir, 4.2, rock)
				local low = FX.ground(at, 6)
				if at.Y - low.Y < 8 then
					puff(low, rock, 6, 18, 24)
					local first = r(0, TAU)
					for k = 1, 7 do
						local a = first + k / 7 * TAU
						local out1 = V3(math.cos(a), 0, math.sin(a))
						local foot = FX.ground(low + out1 * r(2.6, 4.4), 5)
						local tall = r(2.6, 4.4)
						rise("sthorn" .. k % 3, CFrame.lookAt(foot, foot + out1) * CFrame.Angles(-r(0.35, 0.7), 0, 0) * CFrame.Angles(0, r(0, 6), 0), tall * 1.1, tall, 0.1, rock, { up = 0.1, stand = 0.8 })
					end
				end
				FX.shake(at, 1.1, 0.55)
				FX.sound(at, "earthHit", 1.4, 0.5, nil, nil, nil, nil, 9)
				FX.sound(at, "stoneRoll", 1.4, 0.8)
			end,
			gone = function() for _, x in hosts do for _, e in x.on do e.Enabled = false end task.delay(1.2, function() x.host:Destroy() end) end end,
		})
	end

	---------------------------------------------------------------- CLAY TWINS: three figures of wet clay in his shape; they crumble when they are done
	View.Set.Earth_Twins = function(d)
		local _, ground, rock = Kit.flatOn(d.at)
		local clay, dark = fresh(rock, 0.36), fresh(rock, 0.12)
		local host, on
		return View.copy(d, {
			dress = function(m, parts)
				for _, x in m:GetDescendants() do
					if x:IsA("Clothing") or x:IsA("ShirtGraphic") or x:IsA("BodyColors") or x:IsA("SurfaceAppearance") then x:Destroy() elseif x:IsA("SpecialMesh") then x.TextureId = "" elseif x:IsA("Decal") and x.Name ~= "face" then x:Destroy() end
				end
				for _, p in parts do
					if p:IsA("MeshPart") then p.TextureID = "" end
					p.Material, p.Color, p.CastShadow = Enum.Material.Mud, clay:Lerp(dark, r(0.15, 0.6)), true
				end
			end,
			born = function(body)
				local at = body.root.Position
				host = FX.host(CFrame.new(at), V3(2.6, 4.4, 1.6), d.time + 2)
				on = { S.grit(host, rock, { life = { 0.35, 0.65 }, speed = { 0, 3 }, size = 0.16, shape = BOX, rate = 34 }), S.dust(host, rock, { life = { 0.4, 0.8 }, speed = { 0.3, 2 }, size = { 0.6, 1.2 }, shape = BOX, pull = V3(0, -3, 0), rate = 14, clear = 0.5 }) }
				puff(ground, rock, 2.6, 8, 12)
				for k = 1, 5 do
					local a = k / 5 * TAU + d.k
					local dir = V3(math.cos(a), 0, math.sin(a))
					rise("scrag", CFrame.lookAt(ground + dir * 1.5, ground + dir * 2.5) * CFrame.Angles(-0.6, 0, 0), V3(1.6, 1.8, 1.5), 1, 0.1, rock, { stand = 0.35, soil = true })
				end
				S.crack(ground, d.k == 1 and 1.6 or 0.7, 0.95)
				if d.k == 1 then FX.sound(ground, "earthUp", 0.7, 1) FX.shake(ground, 0.35, 0.3) end
			end,
			each = function(_, body) host.CFrame = body.root.CFrame end,
			blow = function(_, goal)
				task.delay(0.08, function()
					S.chips(goal, rock, 4, { 0.2, 0.45 }, { 4, 10 }, { 6, 14 })
					local cloud = FX.host(CFrame.new(goal), Vector3.one * 1.4, 1.8)
					S.dust(cloud, rock, { life = { 0.4, 0.8 }, speed = { 5, 12 }, size = { 0.7, 1.4 }, drag = 5, clear = 0.12 }):Emit(6)
					FX.shake(goal, 0.3, 0.2)
					S.crack(goal, 1.4, 1.1)
				end)
			end,
			gone = function(body)
				for _, e in on do e.Enabled = false end
				local at = body.root.Position
				-- he falls to pieces where he stands
				for _ = 1, 9 do
					local it = S.make("schip" .. rng:NextInteger(0, 3), r(0.7, 1.4), rock)
					it.put(CFrame.new(at + V3(r(-1.4, 1.4), r(-2.4, 2.2), r(-0.8, 0.8))) * any())
					S.tumble(it.p, V3(r(-5, 5), r(1, 7), r(-5, 5)), FX.ground(at, 1).Y, r(3, 8), r(1.1, 1.6))
				end
				local cloud = FX.host(CFrame.new(at), V3(2, 4, 1.4), 2)
				S.dust(cloud, rock, { life = { 0.6, 1.1 }, speed = { 2, 7 }, size = { 1, 2 }, shape = BOX, drag = 4, clear = 0.15 }):Emit(12)
				S.grit(cloud, rock, { life = { 0.5, 0.9 }, speed = { 3, 12 }, size = 0.19, shape = BOX }):Emit(22)
				S.crack(at, 1.3, 0.95, 0.6)
			end,
		})
	end

	---------------------------------------------------------------- SEAL OF FIVE STONES: a stone comes up out of every seal, hangs over it and is thrown
	View.Set.Earth_Seals = function(d)
		local _, _, rock = Kit.flatOn(d.at)
		return View.seals(d, {
			color = C(214, 170, 104), glow = 0.9,
			born = function(k, ground, _, _, left)
				local _, _, here = FX.ground(ground, 3)
				local it = S.make("sboulder", 2.4 * 1.12, here)
				it.rock = here
				S.hold(it)
				local spin, axis = any(), rng:NextUnitVector()
				puff(ground, here, 2.4, 6, 8)
				S.chips(ground, here, 3, { 0.2, 0.4 }, { 2, 5 }, { 8, 14 })
				local under = FX.host(CFrame.new(ground), V3(1.6, 0.4, 1.6), left + 1.4)
				local dirt = S.grit(under, here, { life = { 0.3, 0.55 }, speed = { 0, 2 }, size = 0.15, rate = 30, shape = BOX })
				FX.sound(ground, "stoneLoose", 0.9, 1.15, nil, nil, nil, nil, 5)
				FX.run(left + 0.35, 0, function(_, t)
					if t > left then dirt.Enabled = false end
					if it.gone then return end
					local e = out(math.clamp((t - 0.05 * k) / (left * 0.55), 0, 1), 2.2)
					local at = ground + V3(0, -1.8 + 4.4 * e + 0.15 * math.sin(t * 5 + k), 0)
					it.put(CFrame.new(at) * CFrame.fromAxisAngle(axis, t * (1.5 + 4 * ss(left * 0.5, left, t))) * spin)
					under.CFrame = CFrame.new(at - V3(0, 0.8, 0))
				end, function()
					dirt.Enabled = false
					if not it.gone then it.p:Destroy() end
					S.drop(it)
				end)
			end,
			go = function(k, g)
				if k > 1 then return end
				FX.shake(d.at, 0.4, 0.3)
				S.crack(g, 1.6, 0.8)
				puff(g, rock, 3, 6, 10)
			end,
		})
	end
	View.Fly.Earth_Seals = View.Fly.Earth_Stone
end
