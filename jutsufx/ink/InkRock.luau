-- KuraiRealStone 2026-12-25 (SmexyWaffles: extremely realistic, like the real fire): EARTH, Thrown Stone and Stone Spike out of scanned stone; the shared stone tools (View.Stones) are used by
-- InkThorns too. Shapes: vfx-models/elemental-3d/stone-new (InkParts.RealStone), scans: vfx-textures/real-stone/SOURCE.md. Every stone takes the colour of the ground it comes from.
-- Nothing stays on the floor. The server decides who is hit.
return function(View)
	local FX, Kit = View.FX, View.Kit
	local ss, out, V3 = FX.ss, FX.out, Vector3.new
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local SET = FX.Parts:FindFirstChild("RealStone")
	if not SET then return end
	FX.Sheet.rockDust, FX.Sheet.rockHaze = "rbxassetid://131419220865023", "rbxassetid://104321232456200" -- vfx-models/elemental-3d/rock_dust.py
	-- Pro Sound Effects, Creator Store: big rocks pried loose; rocks that drop and break (three); loose rocks rolling out; a slide of shale
	FX.Sound.stoneLoose, FX.Sound.stoneBreak1, FX.Sound.stoneBreak2, FX.Sound.stoneBreak3 = 9118692384, 9118587494, 9118588165, 9118587973
	FX.Sound.stoneRoll, FX.Sound.stoneSlide = 9116327951, 9118691247
	local BALL, WIDE = Enum.ParticleEmitterShape.Sphere, Vector2.new(180, 180)
	local TURN, AWAY = CFrame.Angles(0, math.pi, 0), CFrame.new(0, -5000, 0) -- the upload turned the shapes half round

	---------------------------------------------------------------- tools
	local S = {}
	View.Stones = S
	-- the ground's own colour, freshly broken: a little paler than the ground looks, no two quite the same. The ground's material darkens its colour by about half; so does this.
	-- soil: what is pushed up with it, darker than the stone
	local function tone(rock, soil)
		local c, m = rock.Color:Lerp(Color3.new(1, 1, 1), 0.05 + math.random() * 0.08), soil and 0.62 or 0.9
		return Color3.new(math.min(1, c.R * m), math.min(1, c.G * m), math.min(1, c.B * m))
	end
	S.tone = tone
	function S.make(name, k, rock, color)
		local src = SET[name]
		local p = src:Clone()
		p.Size *= k
		color = color or tone(rock)
		p:FindFirstChildOfClass("SurfaceAppearance").Color = color
		p.CFrame, p.Parent = AWAY, FX.Home
		local it = { p = p, color = color, off = CFrame.new(src:GetAttribute("Mid") * k) * TURN }
		function it.put(cf) it.cf = cf p.CFrame = cf * it.off end
		return it
	end
	-- the dust of that ground, not the orange of the soil
	function S.tint(rock)
		if rock.Dust == "grey" then return Color3.fromRGB(126, 126, 128):Lerp(rock.Color, 0.3):Lerp(Color3.new(), 0.12) end
		return Kit.stone[rock.Dust].Dust:Lerp(rock.Color, 0.65):Lerp(Color3.fromRGB(128, 116, 104), 0.4):Lerp(Color3.new(), 0.2)
	end
	-- o: life, speed, size (studs, half its width), spread, drag, pull, rate, clear (how thin at its thickest)
	function S.dust(host, rock, o)
		local e = FX.dust(host, "rockDust", { life = o.life, speed = o.speed, size = o.size, color = S.tint(rock), turn = 180, roll = 22, spread = o.spread or WIDE, shape = o.shape or BALL, drag = o.drag or 4, pull = o.pull or V3(0, 2, 0), z = o.z })
		local a, b = o.size[1], o.size[2]
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, a * 0.55), NumberSequenceKeypoint.new(0.25, (a + b) / 2, (b - a) / 2), NumberSequenceKeypoint.new(1, b * 1.35, (b - a) / 2) }) -- it spreads as it thins
		local c = o.clear or 0.12
		e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, c + 0.25), NumberSequenceKeypoint.new(0.12, c), NumberSequenceKeypoint.new(0.5, c + 0.3), NumberSequenceKeypoint.new(1, 1) })
		if o.rate then e.Rate, e.Enabled = o.rate, true end
		return e
	end
	-- dirt and grit: small tumbling stones that fall
	function S.grit(host, rock, o)
		local e = FX.flecks(host, { life = o.life, speed = o.speed, size = o.size, kind = "crumb", color = Kit.stone[rock.Dust].Crumb, spread = o.spread or WIDE, shape = o.shape or BALL, drag = 0.4, pull = V3(0, -55, 0) })
		if o.rate then e.Rate, e.Enabled = o.rate, true end
		return e
	end
	-- a loose stone: thrown with v from where it is, bounces, rolls out, lies still and sinks away
	function S.tumble(p, v, low, turn, lasts)
		local place, rot = p.Position, p.CFrame.Rotation
		local axis, angle, bounced = V3(v.Z, r(-1, 1), -v.X), 0, 0 -- it rolls the way it goes
		axis = axis.Magnitude > 0.1 and axis.Unit or rng:NextUnitVector()
		local floor = low + math.min(p.Size.X, p.Size.Y, p.Size.Z) * 0.42
		FX.run(lasts or r(1.5, 2), 0, function(q, _, dt)
			v -= V3(0, 70 * dt, 0)
			place += v * dt
			angle += turn * dt
			if place.Y < floor and v.Y < 0 then
				place = V3(place.X, floor, place.Z)
				bounced += 1
				v = V3(v.X * 0.55, bounced < 4 and -v.Y * 0.26 or 0, v.Z * 0.55)
				turn *= 0.55
				if bounced >= 5 then v, turn = Vector3.zero, 0 end
			end
			p.CFrame = CFrame.new(place - V3(0, p.Size.Magnitude * 0.7 * ss(0.82, 1, q), 0)) * CFrame.fromAxisAngle(axis, angle) * rot
		end, function() p:Destroy() end)
	end
	-- a few scanned chips thrown up from a place
	function S.chips(at, rock, n, size, wide, high, dir)
		for _ = 1, n do
			local it = S.make("schip" .. rng:NextInteger(0, 3), r(size[1], size[2]), rock)
			it.put(CFrame.new(at + V3(r(-0.4, 0.4), 0.2, r(-0.4, 0.4))) * CFrame.Angles(r(0, 6), r(0, 6), 0))
			local a, w = r(0, 6.28), r(wide[1], wide[2])
			S.tumble(it.p, V3(math.cos(a) * w, r(high[1], high[2]), math.sin(a) * w) + (dir or Vector3.zero), at.Y, r(8, 18), r(1.1, 1.7))
		end
	end
	function S.crack(at, volume, speed, tail)
		FX.sound(at, "stoneBreak" .. rng:NextInteger(1, 3), volume, speed, nil, nil, nil, nil, 3)
		FX.sound(at, "earthHit", volume * 0.36, speed)
		if tail then FX.sound(at, "stoneRoll", tail, 1) end
	end

	---------------------------------------------------------------- pictures and shapes that nothing shows come too late: a tiny piece of each surface stays in the own body, all shapes are drawn once
	local kept = {}
	local function keep(char)
		local root = char:WaitForChild("HumanoidRootPart", 20)
		if not root then return end
		for _, p in kept do p:Destroy() end
		kept = {}
		for _, name in { "sboulder", "sthorn0", "schip0" } do
			local p = SET[name]:Clone()
			p.Size *= 0.85 / math.max(p.Size.X, p.Size.Y, p.Size.Z)
			p.Transparency, p.Anchored, p.Massless, p.CastShadow, p.CFrame = 0.98, false, true, false, root.CFrame
			local w = Instance.new("WeldConstraint")
			w.Part0, w.Part1, w.Parent = root, p, p
			p.Parent = FX.Home
			table.insert(kept, p)
		end
	end
	local function once()
		local cam = workspace.CurrentCamera
		while cam.CameraType ~= Enum.CameraType.Custom do task.wait(1) end
		task.wait(1.5)
		local all = {}
		for _, src in SET:GetChildren() do
			local p = src:Clone()
			p.Size *= 7 / math.max(p.Size.X, p.Size.Y, p.Size.Z)
			p.Transparency, p.CastShadow, p.Parent = 0.97, false, FX.Home
			table.insert(all, p)
		end
		FX.run(2.4, 0, function()
			for n, p in all do p.CFrame = cam.CFrame * CFrame.new((n % 7 - 3) * 9, (n // 7 - 1) * 9, -75) end
		end, function() for _, p in all do p:Destroy() end end)
	end
	local me = game:GetService("Players").LocalPlayer
	if me then
		me.CharacterAdded:Connect(keep)
		if me.Character then task.spawn(keep, me.Character) end
		task.spawn(once)
	end

	---------------------------------------------------------------- THROWN STONE: a boulder tears out of the ground before the caster, dirt running off it
	local BIG = 1.12 -- the scan is one wide at its widest; this makes it look as big as it hits
	local held = {} -- stones that hang ready, until the throw takes them over
	-- KuraiOldForms 2026-12-25: for InkCrags: hang one up, take one that hangs near a place, forget one
	function S.hold(it) table.insert(held, it) end
	function S.drop(it)
		local n = table.find(held, it)
		if n then table.remove(held, n) end
	end
	function S.take(at, reach)
		for _, x in held do
			if not x.gone and x.cf and (x.cf.Position - at).Magnitude < reach then x.gone = true return x end
		end
	end
	View.Charge.Earth_Stone = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local size = d.size or 3.6
		local flat, ground, rock = Kit.flatOn(root.Position + root.CFrame.LookVector * 3)
		local it = S.make("sboulder", size * BIG, rock)
		it.rock = rock
		table.insert(held, it)
		local spin = CFrame.Angles(r(-0.4, 0.4), r(0, 6), r(-0.4, 0.4))
		local ring = FX.host(flat * CFrame.new(0, 0.4, 0), V3(size * 0.8, 0.3, size * 0.8), 2.4)
		S.dust(ring, rock, { life = { 0.6, 1.1 }, speed = { 3, 8 }, size = { 1.1, 1.9 }, spread = Vector2.new(60, 60), shape = Enum.ParticleEmitterShape.Disc }):Emit(9)
		S.grit(ring, rock, { life = { 0.5, 0.9 }, speed = { 9, 20 }, size = 0.2, spread = Vector2.new(32, 32), shape = Enum.ParticleEmitterShape.Box }):Emit(16)
		S.chips(ground, rock, 4, { 0.3, 0.6 }, { 2, 6 }, { 11, 19 })
		local under = FX.host(CFrame.new(ground), V3(size * 0.6, 0.4, size * 0.6), d.time + 1.6)
		local run = S.grit(under, rock, { life = { 0.35, 0.6 }, speed = { 0, 2 }, size = 0.17, rate = 60 }) -- dirt that runs off it
		local fall = S.dust(under, rock, { life = { 0.4, 0.7 }, speed = { 0, 1.5 }, size = { 0.5, 1 }, pull = V3(0, -9, 0), rate = 18, clear = 0.35 })
		FX.shake(ground, 0.22, 0.35)
		FX.sound(ground, "stoneLoose", 1.6, 1.05, nil, nil, nil, nil, 6)
		FX.sound(ground, "earthUp", 0.45, 1.1)
		FX.run(d.time + 0.35, 0, function(_, t)
			if t > d.time then run.Enabled, fall.Enabled = false, false end
			if it.gone then return end
			local q = out(t / d.time, 2.1)
			local goal = root.Parent and (root.CFrame * CFrame.new(0, 0.9, -2.2 - size * 0.5)).Position or ground + V3(0, 3, 0)
			local low = V3(goal.X, ground.Y - size * 0.62, goal.Z)
			local jerk = (1 - q) * 0.12
			local at = low:Lerp(goal, q) - V3(0, 7 * ss(d.time + 0.15, d.time + 0.35, t), 0) + V3(r(-jerk, jerk), 0, r(-jerk, jerk))
			it.put(CFrame.new(at) * CFrame.Angles(-0.7 * q, 0.35 * q, 0) * spin)
			under.CFrame = CFrame.new(at - V3(0, size * 0.3, 0))
		end, function()
			run.Enabled, fall.Enabled = false, false
			if not it.gone then it.p:Destroy() end
			local n = table.find(held, it)
			if n then table.remove(held, n) end
		end)
	end

	View.Fly.Earth_Stone = function(d)
		local life = d.range / d.speed + 1
		local it
		for _, x in held do
			if not x.gone and x.cf and (x.cf.Position - d.from).Magnitude < 7 then it, x.gone = x, true break end
		end
		if not it then
			local _, _, rock = FX.ground(d.from)
			it = S.make("sboulder", d.size * BIG, rock)
			it.rock = rock
			it.put(CFrame.new(d.from) * CFrame.Angles(r(0, 6), r(0, 6), 0))
		end
		local rock, turn = it.rock, it.cf.Rotation
		local axis = V3(d.dir.Z, 0.22, -d.dir.X).Unit
		local host = FX.host(CFrame.new(d.from), Vector3.one * d.size * 0.6, life + 2)
		local on = {
			S.dust(host, rock, { life = { 0.35, 0.8 }, speed = { 0.3, 2 }, size = { 0.8, 1.5 }, pull = V3(0, -1, 0), rate = 55, clear = 0.56, z = -0.5 }),
			S.grit(host, rock, { life = { 0.4, 0.7 }, speed = { 1, 5 }, size = 0.17, rate = 26 }),
		}
		FX.sound(d.from, "stoneLoose", 0.9, 0.8, 0.1, 0.35, 0.3, nil, 4)
		local seen = it.cf.Position - d.from -- from where it hung to its true path, without a jump
		if seen.Magnitude > 7 then seen = Vector3.zero end
		return Kit.flight(d, life, function(at0, t)
			it.put(CFrame.new(at0 + seen * math.max(0, 1 - t / 0.12)) * CFrame.fromAxisAngle(axis, t * 7) * turn)
			host.CFrame = CFrame.new(at0 - d.dir * d.size * 0.25)
		end, function(at)
			for _, e in on do e.Enabled = false end
			local cf = CFrame.new(at) * it.cf.Rotation
			it.p:Destroy()
			View.shatter(cf, d.dir, d.size * BIG, rock, it.color)
		end)
	end

	-- it breaks: the scan's own pieces, that still fit together at the first moment, are thrown on and aside
	function View.shatter(cf, dir, k, rock, color)
		local pos = cf.Position
		local _, ground = Kit.flatOn(pos)
		for _, src in SET:GetChildren() do
			if not src.Name:find("^spiece") then continue end
			local it = S.make(src.Name, k, rock, color)
			it.put(cf)
			local away = it.p.Position - pos
			away = away.Magnitude > 0.05 and away.Unit or rng:NextUnitVector()
			S.tumble(it.p, away * r(8, 16) + dir * r(-4, 6) + V3(0, r(5, 14), 0), FX.ground(it.p.Position - dir * 0.5, 1).Y, r(4, 10))
		end
		S.chips(pos, rock, 8, { 0.25, 0.62 }, { 5, 15 }, { 6, 20 }, dir * -2)
		local host = FX.host(CFrame.new(pos), Vector3.one * k * 0.6, 2.6)
		S.dust(host, rock, { life = { 0.5, 0.9 }, speed = { 7, 17 }, size = { 0.9, 1.7 }, drag = 6, clear = 0.05 }):Emit(10)
		S.dust(host, rock, { life = { 1, 1.7 }, speed = { 2, 6 }, size = { 1.5, 2.5 }, drag = 3.5, pull = V3(0, 1.2, 0), clear = 0.35, z = -0.8 }):Emit(6) -- what hangs in the air
		S.grit(host, rock, { life = { 0.5, 1 }, speed = { 9, 26 }, size = 0.2 }):Emit(26)
		if pos.Y - ground.Y < 5 then
			local low = FX.host(CFrame.new(ground + V3(0, 0.4, 0)), V3(k * 0.8, 0.3, k * 0.8), 2.4)
			S.dust(low, rock, { life = { 0.6, 1.1 }, speed = { 8, 15 }, size = { 0.9, 1.6 }, spread = Vector2.new(88, 88), shape = Enum.ParticleEmitterShape.Disc, drag = 5, pull = V3(0, 0.8, 0), clear = 0.25 }):Emit(8)
		end
		FX.shake(pos, 0.55, 0.3)
		S.crack(pos, 2.4, 0.85, 1.1)
	end

	---------------------------------------------------------------- STONE SPIKE: a long spear of split rock breaks out of the ground beside the caster, turns level, flies and snaps in four
	local HALF = 5 -- half its length as modelled; its point lies at the front
	local MIDDLE = CFrame.new(0, 0, HALF)
	local ready = {} -- spears beside their caster, until the flight takes them over
	local function spear(k, rock)
		local it = S.make("sspear", k, rock)
		it.rock, it.k = rock, k
		local put = it.put
		function it.lay(cf) it.mid = cf put(cf * CFrame.new(MIDDLE.Position * k)) end
		return it
	end
	View.Charge.Earth_Spike = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local k = (d.size or 3) / 3.4
		local start = root.CFrame * CFrame.new(3.2, 0, -0.5)
		local flat, ground, rock = Kit.flatOn(start.Position)
		local s = spear(k, rock)
		table.insert(ready, s)
		local ring = FX.host(flat * CFrame.new(0, 0.3, 0), V3(1.8, 0.3, 1.8), 2.4)
		S.dust(ring, rock, { life = { 0.6, 1.1 }, speed = { 4, 9 }, size = { 0.9, 1.6 }, spread = Vector2.new(55, 55), shape = Enum.ParticleEmitterShape.Disc }):Emit(8)
		S.grit(ring, rock, { life = { 0.5, 0.9 }, speed = { 9, 22 }, size = 0.19, spread = Vector2.new(28, 28), shape = Enum.ParticleEmitterShape.Box }):Emit(18)
		S.chips(ground, rock, 4, { 0.28, 0.55 }, { 2, 6 }, { 11, 19 })
		local along = FX.host(CFrame.new(ground), V3(1, 1, 6 * k), d.time + 1.4)
		local run = S.grit(along, rock, { life = { 0.35, 0.6 }, speed = { 0, 2 }, size = 0.15, rate = 50, shape = Enum.ParticleEmitterShape.Box })
		FX.shake(ground, 0.25, 0.3)
		FX.sound(ground, "stoneLoose", 1.5, 1.2, nil, nil, nil, nil, 6)
		FX.sound(ground, "stoneBreak2", 1.1, 0.8)
		FX.run(d.time + 0.4, 0, function(_, t)
			if t > d.time then run.Enabled = false end
			if s.gone or not root.Parent then return end
			local x = t / d.time
			local up, level = out(x / 0.5, 2.6), ss(0.42, 0.98, x)
			local here = root.CFrame * CFrame.new(3 - 0.4 * level, 0, -0.5 - 1.2 * level)
			-- it stands with its foot still in the ground, then comes free and lies down on the air
			local high = ground.Y + (-HALF * k - 0.6) * (1 - up) + 3.6 * k * up
			local y = high + (root.Position.Y + 0.9 - high) * level - 9 * ss(d.time + 0.15, d.time + 0.4, t)
			local shake = (1 - level) * (x < 0.4 and 0.09 or 0.015)
			s.lay(CFrame.new(here.X + r(-shake, shake), y, here.Z + r(-shake, shake)) * root.CFrame.Rotation * CFrame.Angles(math.rad(84) * (1 - level), 0, 0.5 * level))
			along.CFrame = s.mid
		end, function()
			run.Enabled = false
			if not s.gone then s.p:Destroy() end
			local n = table.find(ready, s)
			if n then table.remove(ready, n) end
		end)
	end

	View.Fly.Earth_Spike = function(d)
		local k, life = d.size / 3.4, d.range / d.speed + 1
		local s
		for _, it in ready do
			if it.mid and (it.mid.Position - d.from).Magnitude < 9 then s, it.gone = it, true break end
		end
		if not s then
			local _, _, rock = FX.ground(d.from)
			s = spear(k, rock)
		end
		local first, rock = s.mid, s.rock
		local straight = CFrame.lookAt(Vector3.zero, d.dir)
		local host = FX.host(CFrame.new(d.from), V3(1.2, 1.2, 7 * k), life + 2)
		local on = {
			S.dust(host, rock, { life = { 0.35, 0.7 }, speed = { 0.3, 1.5 }, size = { 0.6, 1.15 }, pull = V3(0, -1, 0), rate = 44, clear = 0.58, shape = Enum.ParticleEmitterShape.Box, z = -0.4 }),
			S.grit(host, rock, { life = { 0.35, 0.65 }, speed = { 0, 3 }, size = 0.14, rate = 22, shape = Enum.ParticleEmitterShape.Box }),
		}
		FX.sound(d.from, "stoneSlide", 1.3, 0.95, 0.1, 0.5, 0.4, nil, 4)
		return Kit.flight(d, life, function(at0, t)
			-- its point is what hits: the middle flies that much behind
			local cf = CFrame.new(at0 - d.dir * (HALF * k - 1.6)) * straight * CFrame.Angles(0, 0, 0.5 + t * 1.3)
			local q = ss(0, 0.32, t)
			if first and q < 1 then
				local start = first.Position + d.dir * d.speed * t * 0.9 -- from beside the caster into its true path, always forward
				cf = CFrame.new(start:Lerp(cf.Position, q)) * first.Rotation:Lerp(cf.Rotation, q)
			end
			s.lay(cf)
			host.CFrame = cf
		end, function(at)
			for _, e in on do e.Enabled = false end
			local cf = CFrame.new(at - d.dir * (HALF * k - 1)) * (s.mid and s.mid.Rotation or straight)
			s.p:Destroy()
			local _, ground = Kit.flatOn(at)
			-- its own four parts, where they were: they fall aside in turn, the point flies highest
			for i = 0, 3 do
				local it = S.make("sspear" .. i, k, rock, s.color)
				it.put(cf * CFrame.new(MIDDLE.Position * k))
				local out1 = d.dir:Cross(Vector3.yAxis)
				out1 = out1.Magnitude > 0.05 and out1.Unit or Vector3.xAxis
				S.tumble(it.p, d.dir * (r(-3, 1) - i * 1.5) + out1 * ((i % 2 == 0 and 1 or -1) * r(5, 9)) + V3(0, r(4, 8) + i * 2.5, 0), ground.Y, r(3, 7), r(1.7, 2.2))
			end
			S.chips(at, rock, 7, { 0.25, 0.55 }, { 4, 13 }, { 6, 18 }, d.dir * -4)
			local cloud = FX.host(CFrame.new(at - d.dir * 0.8), Vector3.one * 1.6, 2.6)
			S.dust(cloud, rock, { life = { 0.5, 0.9 }, speed = { 6, 15 }, size = { 0.8, 1.5 }, drag = 6, clear = 0.08 }):Emit(9)
			S.dust(cloud, rock, { life = { 1, 1.6 }, speed = { 2, 5 }, size = { 1.3, 2.2 }, drag = 3.5, pull = V3(0, 1.2, 0), clear = 0.38, z = -0.8 }):Emit(5)
			S.grit(cloud, rock, { life = { 0.5, 1 }, speed = { 8, 24 }, size = 0.19 }):Emit(22)
			FX.shake(at, 0.55, 0.28)
			S.crack(at, 2.3, 0.95, 1)
		end)
	end
end
