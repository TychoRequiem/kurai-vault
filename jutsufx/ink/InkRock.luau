-- KuraiInkJutsu 2026-12-23: EARTH, the thrown stone, after the rock of Kurai.mp4 (Reel.py): one faceted boulder pulled out of the ground,
-- turning as it flies with a little dust behind it, and broken into its own solid pieces where it hits.
-- Meshes: vfx-models/elemental-3d/boulder.py (InkParts.Boulder: whole + piece0..8, which fit together). It wears the ground's own rock (FX.skin).
return function(View)
	local FX, Kit = View.FX, View.Kit
	local ss, out, V3 = FX.ss, FX.out, Vector3.new
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local ROCK = FX.Parts:FindFirstChild("Boulder")
	if not ROCK then return end
	FX.Sheet.rockDust, FX.Sheet.rockHaze = "rbxassetid://131419220865023", "rbxassetid://104321232456200" -- vfx-models/elemental-3d/rock_dust.py
	local WHOLE = 2.2 -- how wide the stone was modelled
	local BALL, WIDE = Enum.ParticleEmitterShape.Sphere, Vector2.new(180, 180)

	local function piece(name, k, rock)
		local p = ROCK[name]:Clone()
		p.Size *= k
		p.Material, p.MaterialVariant, p.Color = rock.Material, rock.Variant, rock.Color
		p.Parent = FX.Home
		return p
	end
	-- the ground's own rock, a little paler still: it flies against the soil it came from
	local function dress(p, rock)
		FX.skin(p, rock)
		p.Color = p.Color:Lerp(Color3.fromRGB(196, 184, 168), 0.3)
	end
	local held = {} -- stones that hang ready, until the throw takes them over
	-- the Earth Wall's dust, nearer to the stone and without its orange
	local function tint(rock) return Kit.stone[rock.Dust].Dust:Lerp(rock.Color, 0.5):Lerp(Color3.fromRGB(150, 140, 128), 0.4) end
	local function dust(host, rock, kind, life, speed, size, o)
		o = o or {}
		o.life, o.speed, o.size, o.color = life, speed, size, tint(rock)
		o.turn, o.roll = 40, 24
		return FX.dust(host, kind, o)
	end

	---------------------------------------------------------------- it comes up out of the ground before the caster
	View.Charge.Earth_Stone = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local size = d.size or 3.4
		local flat, ground, rock = Kit.flatOn(root.Position + root.CFrame.LookVector * 3)
		local p = piece("boulder", size / WHOLE, rock)
		dress(p, rock)
		local it = { part = p, rock = rock }
		table.insert(held, it)
		local spin = CFrame.Angles(r(0, 6), r(0, 6), 0)
		local ring = FX.host(flat * CFrame.new(0, 0.5, 0), V3(size * 0.7, 0.3, size * 0.7), 2)
		dust(ring, rock, "rockDust", { 0.4, 0.7 }, { 3, 7 }, { 1.2, 2 }, { spread = Vector2.new(50, 50), pull = V3(0, 2, 0) }):Emit(5)
		Kit.bits(flat, V3(1.2, 0, 1.2), rock, 5, { 2, 6 }, { 9, 16 }, { 0.14, 0.3 }, 0)
		FX.sound(ground, "earthHit", 0.45, 1.15)
		FX.run(d.time + 0.35, 0, function(_, t)
			if it.gone then return end
			local q = out(t / d.time, 2.4)
			local goal = root.Parent and (root.CFrame * CFrame.new(0, 0.9, -2.2 - size * 0.5)).Position or ground + V3(0, 3, 0)
			local low = V3(goal.X, ground.Y - size * 0.6, goal.Z)
			p.CFrame = CFrame.new(low:Lerp(goal, q) - V3(0, 6 * ss(d.time + 0.15, d.time + 0.35, t), 0)) * CFrame.Angles(-0.9 * q, 0.5 * q, 0) * spin
			it.turn = p.CFrame.Rotation
		end, function()
			if not it.gone then p:Destroy() end
			local n = table.find(held, it)
			if n then table.remove(held, n) end
		end)
	end

	---------------------------------------------------------------- the throw
	View.Fly.Earth_Stone = function(d)
		local k, life = d.size / WHOLE, d.range / d.speed + 1
		local p, rock, turn
		for _, it in held do
			if (it.part.Position - d.from).Magnitude < 7 then p, rock, turn, it.gone = it.part, it.rock, it.turn, true break end
		end
		if not p then
			_, _, rock = FX.ground(d.from)
			p = piece("boulder", k, rock)
			dress(p, rock)
		end
		turn = turn or CFrame.Angles(r(0, 6), r(0, 6), 0)
		local axis = V3(d.dir.Z, 0.25, -d.dir.X).Unit
		local host = FX.host(CFrame.new(d.from), Vector3.one * d.size * 0.5, life + 2)
		-- one thin low haze behind it, a single ribbon
		local trail, up, low = Instance.new("Trail"), Instance.new("Attachment"), Instance.new("Attachment")
		up.Parent, low.Parent = host, host
		trail.Attachment0, trail.Attachment1, trail.FaceCamera, trail.Lifetime = up, low, true, 0.5
		trail.Texture, trail.TextureMode, trail.TextureLength = FX.Sheet.rockHaze, Enum.TextureMode.Static, d.size * 2.4
		trail.LightEmission, trail.LightInfluence, trail.Color = 0, 1, ColorSequence.new(tint(rock))
		trail.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.35), NumberSequenceKeypoint.new(0.45, 0.55), NumberSequenceKeypoint.new(1, 1) })
		trail.WidthScale = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.8), NumberSequenceKeypoint.new(1, 1.7) })
		trail.Parent = host
		local crumbs = FX.flecks(host, { life = { 0.35, 0.6 }, speed = { 1, 4 }, size = 0.16, kind = "crumb", color = Kit.stone[rock.Dust].Crumb, spread = WIDE, shape = BALL }) -- KuraiZonito 2026-12-25
		crumbs.Rate, crumbs.Enabled = 12, true
		FX.sound(d.from, "earthHit", 0.4, 0.75)

		local seen = p.Position.Y > -1000 and p.Position - d.from or Vector3.zero -- from where it hung to its true path, without a jump
		if seen.Magnitude > 7 then seen = Vector3.zero end
		return Kit.flight(d, life, function(at0, t)
			p.CFrame = CFrame.new(at0 + seen * math.max(0, 1 - t / 0.12)) * CFrame.fromAxisAngle(axis, t * 8.5) * turn
			host.CFrame = CFrame.new(at0 - d.dir * d.size * 0.35 - V3(0, d.size * 0.2, 0))
			local half = d.size * 0.32 * math.min(1, t / 0.14) -- it grows from nothing: no cut where it begins
			up.Position, low.Position = V3(0, half, 0), V3(0, -half, 0)
		end, function(at)
			trail.Enabled, crumbs.Enabled = false, false
			local cf = CFrame.new(at) * p.CFrame.Rotation
			local color = p.Color
			p:Destroy()
			View.shatter(cf, d.dir, k, rock, color)
		end)
	end

	-- a loose piece: thrown with v, bounces once or twice, lies still and sinks away
	local function tumble(p, place, rot, v, low, turn)
		local axis, angle, bounced = rng:NextUnitVector(), 0, 0
		local floor = low + math.min(p.Size.X, p.Size.Y, p.Size.Z) * 0.45
		p.CFrame = CFrame.new(place) * rot
		FX.run(r(1.25, 1.6), 0, function(q, _, dt)
			v -= V3(0, 62 * dt, 0)
			place += v * dt
			angle += turn * dt
			if place.Y < floor and v.Y < 0 then
				place = V3(place.X, floor, place.Z)
				bounced += 1
				v = V3(v.X * 0.45, bounced < 3 and -v.Y * 0.28 or 0, v.Z * 0.45)
				turn *= 0.4
				if bounced >= 3 then v, turn = Vector3.zero, 0 end
			end
			p.CFrame = CFrame.new(place - V3(0, p.Size.Magnitude * 0.7 * ss(0.8, 1, q), 0)) * CFrame.fromAxisAngle(axis, angle) * rot
		end, function() p:Destroy() end)
	end

	---------------------------------------------------------------- it breaks: its own pieces, thrown on and aside, bounce once or twice and sink away
	function View.shatter(cf, dir, k, rock, color)
		local pos, size = cf.Position, k * WHOLE
		local _, ground = Kit.flatOn(pos)
		for _, src in ROCK:GetChildren() do
			if src.Name == "boulder" then continue end
			local p = piece(src.Name, k, rock)
			p.Color = color:Lerp(Color3.new(), r(0, 0.1))
			local place = cf * (src:GetAttribute("Mid") * k)
			local away = place - pos
			away = away.Magnitude > 0.01 and away.Unit or rng:NextUnitVector()
			tumble(p, place, cf.Rotation, away * r(9, 17) + dir * r(-3, 7) + V3(0, r(6, 14), 0), FX.ground(place + dir * -0.5, 1).Y, r(5, 11))
		end
		local host = FX.host(CFrame.new(pos), Vector3.one * size * 0.5, 2)
		dust(host, rock, "rockDust", { 0.45, 0.8 }, { 4, 11 }, { 0.3 * size, 0.55 * size }, { spread = WIDE, shape = BALL, drag = 5, pull = V3(0, 2, 0) }):Emit(4)
		dust(host, rock, "rockDust", { 0.5, 0.9 }, { 3, 8 }, { 0.32 * size, 0.6 * size }, { spread = WIDE, shape = BALL, drag = 5, pull = V3(0, 2, 0), z = -0.6 }):Emit(3)
		Kit.bits(CFrame.new(V3(pos.X, math.max(pos.Y - 0.6, ground.Y), pos.Z)), V3(0.5, 0, 0.5), rock, 7, { 6, 14 }, { 5, 14 }, { 0.12, 0.3 }, 0)
		FX.shake(pos, 0.45, 0.25)
		FX.sound(pos, "earthHit", 0.85, 0.95)
	end

	---------------------------------------------------------------- STONE SPIKE (KuraiStoneSpike 2026-12-24): one long rough spear of the Earth Wall's rock. It breaks out of
	-- the ground beside the caster, turns level, flies slowly and snaps in four where it hits. Stones: InkParts.Thorn, for the breaks two of the boulder's pieces.
	local THORNS = FX.Parts:FindFirstChild("Thorn")
	if not THORNS then return end
	THORNS = THORNS:GetChildren()
	local AHEAD = CFrame.Angles(-math.pi / 2, 0, 0) -- the stones were modelled standing up
	local REACH = 5 -- from the middle of the spear to its point, for a size of 3.4
	local function brown(rock) return Kit.stone[rock.Dust].Dust:Lerp(rock.Color, 0.75):Lerp(Color3.fromRGB(88, 86, 86), 0.8):Lerp(Color3.new(), 0.25) end
	-- which stone, how wide, how long, where on the spear (-Z is the point): the shaft in two layers, two splinters that grew along it, the blunt broken end
	local SPEAR = {
		{ 1, 2, 7.4, CFrame.new(0, 0, -1.3) * AHEAD },
		{ 1, 1.9, 4.6, CFrame.new(0.04, -0.05, -0.7) * AHEAD * CFrame.Angles(0, 0.5, 0) },
		{ 3, 1.1, 3.6, CFrame.new(0.42, 0.28, 0.9) * CFrame.Angles(0.04, -0.07, 0) * AHEAD },
		{ 2, 1, 2.8, CFrame.new(-0.45, -0.3, 1.6) * CFrame.Angles(-0.05, 0.09, 0) * AHEAD * CFrame.Angles(0, 2, 0) },
		{ "boulder", 1.7, 2.6, CFrame.new(0, 0, 2.3) * AHEAD * CFrame.Angles(0, 0.7, 0) },
	}
	local function spear(k, rock)
		local s = { parts = {}, rock = rock, k = k }
		for i, o in SPEAR do
			local p = (type(o[1]) == "string" and ROCK[o[1]] or THORNS[(o[1] - 1) % #THORNS + 1]):Clone()
			p.Size = V3(o[2], o[3], o[2]) * k
			FX.skin(p, rock)
			p.Color = rock.Color:Lerp(Color3.new(1, 1, 1), 0.16) -- one stone, one colour: the darkest of the Earth Wall (FX.skin)
			p.CFrame, p.Parent = CFrame.new(0, -5000, 0), FX.Home
			s.parts[i] = { p, CFrame.new(o[4].Position * k) * o[4].Rotation }
		end
		function s.put(cf)
			s.cf = cf
			for _, it in s.parts do it[1].CFrame = cf * it[2] end
		end
		function s.drop() for _, it in s.parts do it[1]:Destroy() end end
		return s
	end
	local ready = {} -- spears beside their caster, until the flight takes them over

	View.Charge.Earth_Spike = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local k = (d.size or 3) / 3.4
		local start = root.CFrame * CFrame.new(3.2, 0, -0.5)
		local flat, ground, rock = Kit.flatOn(start.Position)
		local s = spear(k, rock)
		s.at = start.Position
		table.insert(ready, s)
		local ring = FX.host(flat * CFrame.new(0, 0.3, 0), V3(1.6, 0.3, 1.6), 2)
		FX.dust(ring, "rockDust", { life = { 0.45, 0.8 }, speed = { 3, 7 }, size = { 1.1, 1.9 }, color = brown(rock), turn = 40, roll = 24, spread = Vector2.new(55, 55), pull = V3(0, 2, 0), z = 0.3 }):Emit(4)
		Kit.bits(flat, V3(0.9, 0, 0.9), rock, 6, { 2, 6 }, { 8, 15 }, { 0.14, 0.32 }, 0)
		FX.sound(ground, "earthUp", 0.5, 1.2)
		FX.run(d.time + 0.4, 0, function(_, t)
			if s.gone or not root.Parent then return end
			local x = t / d.time
			local up, level = out(x / 0.5, 2.6), ss(0.42, 0.98, x)
			local here = root.CFrame * CFrame.new(3 - 0.4 * level, 0, -0.5 - 1.2 * level)
			-- it stands with its foot still in the ground, then comes free and lies down on the air
			local high = ground.Y + (-REACH * k - 0.6) * (1 - up) + 3.6 * k * up
			local y = high + (root.Position.Y + 0.9 - high) * level - 9 * ss(d.time + 0.15, d.time + 0.4, t)
			local shake = (1 - level) * (x < 0.4 and 0.06 or 0.015)
			s.put(CFrame.new(here.X + shake * math.sin(t * 130), y, here.Z) * root.CFrame.Rotation * CFrame.Angles(math.rad(82) * (1 - level), 0, 0.5 * level))
			s.at = s.cf.Position
		end, function()
			if not s.gone then s.drop() end
			local n = table.find(ready, s)
			if n then table.remove(ready, n) end
		end)
	end

	View.Fly.Earth_Spike = function(d)
		local k, life = d.size / 3.4, d.range / d.speed + 1
		local s
		for _, it in ready do
			if it.cf and (it.at - d.from).Magnitude < 9 then s, it.gone = it, true break end
		end
		if not s then
			local _, _, rock = FX.ground(d.from)
			s = spear(k, rock)
		end
		local first = s.cf
		local straight = CFrame.lookAt(Vector3.zero, d.dir)
		FX.sound(d.from, "earthHit", 0.45, 0.65)
		return Kit.flight(d, life, function(at0, t)
			-- its point is what hits: the middle flies that much behind
			local cf = CFrame.new(at0 - d.dir * (REACH * k - 1.6)) * straight * CFrame.Angles(0, 0, 0.5 + t * 1.3)
			local q = ss(0, 0.32, t)
			if first and q < 1 then
				local start = first.Position + d.dir * d.speed * t * 0.9 -- from beside the caster into its true path, always forward
				cf = CFrame.new(start:Lerp(cf.Position, q)) * first.Rotation:Lerp(cf.Rotation, q)
			end
			s.put(cf)
		end, function(at)
			local cf = CFrame.new(at - d.dir * (REACH * k - 1)) * (s.cf and s.cf.Rotation or straight)
			local rock, color = s.rock, s.parts[1][1].Color
			s.drop()
			local _, ground = Kit.flatOn(at)
			-- the point, two lumps out of the middle, the broken end: the front ones are thrown back the most
			for i, o in { { -3.4, 2.9, 1.25, 1, AHEAD }, { -0.9, 2.3, 1.6, "piece1" }, { 1.3, 2.4, 1.8, "piece4" }, { 3.3, 2.3, 1.9, "piece6" } } do
				local p
				if o[5] then
					p = THORNS[(o[4] - 1) % #THORNS + 1]:Clone()
					p.Size, p.Parent = V3(o[3], o[2], o[3]) * k, FX.Home
					FX.skin(p, rock)
				else
					p = piece(ROCK:FindFirstChild(o[4]) and o[4] or "piece0", 1, rock)
					local m = math.max(p.Size.X, p.Size.Y, p.Size.Z)
					p.Size *= o[2] * k / m
				end
				p.Color = color:Lerp(Color3.new(), 0.05 * (i % 2))
				local v = d.dir * (i * 3 - 9 + r(-1.5, 1.5)) + V3(r(-5, 5), r(7, 13), r(-5, 5))
				tumble(p, cf * V3(0, 0, o[1] * k), cf.Rotation * (o[5] or CFrame.identity), v, ground.Y, r(3, 7))
			end
			local host = FX.host(CFrame.new(at - d.dir * 1.2), Vector3.one * 1.2, 2)
			FX.dust(host, "rockDust", { life = { 0.45, 0.8 }, speed = { 3, 8 }, size = { 1, 1.8 }, color = brown(rock), turn = 40, roll = 24, spread = WIDE, shape = BALL, drag = 5, pull = V3(0, 2, 0), z = -0.4 }):Emit(5)
			FX.shake(at, 0.5, 0.25)
			FX.sound(at, "earthHit", 0.9, 0.8)
		end)
	end
end
