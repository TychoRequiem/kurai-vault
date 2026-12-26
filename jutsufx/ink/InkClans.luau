-- KuraiClanJutsu 2026-12-25 (SmexyWaffles): what the jutsu of the clans look like. Client only. Server: moves Tread, Mantle, Ram in InkJutsu.InkForms; who may learn them: JutsuService (Clan in JutsuBook).
-- RAI, lightning in the blood: Thunder Tread, Lightning Cloak, Storm Ram. Tools and pictures: InkLightning and InkBolts (View.Bolt).
return function(View)
	local FX, Kit, B = View.FX, View.Kit, View.Bolt
	local V3, C = Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local key, AIR, TAU = B.key, B.AIR, math.pi * 2
	View.Set, View.Hit = View.Set or {}, View.Hit or {}
	local function tiltOf(up) return up.Y < 0.9998 and up.Y > 0.3 and CFrame.fromAxisAngle(Vector3.yAxis:Cross(up).Unit, math.acos(up.Y)) or CFrame.identity end

	-- lightning crawls over him from the ground up, before Storm Ram
	local function wake(d, limb)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local part = limb and (d.char:FindFirstChild(limb[1]) or d.char:FindFirstChild(limb[2])) or root
		local host = FX.host(CFrame.new(part.Position), Vector3.one * 0.2, d.time + 0.5)
		local tuft = B.knots(host, 3, 0)
		tuft.Enabled, tuft.LockedToPart, tuft.Rotation, tuft.ZOffset = true, false, NumberRange.new(-180, 180), 2
		local l = B.light(host, 14, 0)
		l.Color = AIR
		local threads = {}
		for k = 1, 3 do threads[k] = { bolt = B.living(FX.host(host.CFrame, Vector3.one * 0.2, d.time + 1), 2.6, 1), a = k / 3 * TAU } end
		FX.sound(root.Position, "boltCoil", 1.5, 1, 0.13, d.time, 0.4, d.time * 0.6)
		FX.crackle(root.Position, d.time, 0.4, 2.2)
		local function ends(x, t)
			local a = x.a + t * 5
			return root.Position + V3(math.cos(a) * 2.6, -2.8, math.sin(a) * 2.6), part.Position + (limb and part.CFrame.UpVector * -part.Size.Y * 0.35 or V3(0, 0.4, 0))
		end
		FX.run(d.time, 0, function(q, t)
			if not part.Parent then return end
			host.CFrame = CFrame.new(part.Position)
			tuft.Rate, l.Brightness = 10 + 40 * q, 2 * q * r(0.6, 1)
			for _, x in threads do
				local p, e = ends(x, t)
				x.bolt.draw(p, p:Lerp(e, math.max(FX.ss(0, 0.55, q), 0.04)), t + x.a, 0.1)
			end
		end, function(a)
			tuft.Enabled = false
			l:Destroy()
			for _, x in threads do x.bolt.melt(0.2, function() return ends(x, d.time) end) end
		end)
	end
	View.Charge.Rai_Ram = function(d) wake(d, { "Right Arm", "RightHand" }) end

	---------------------------------------------------------------- LIGHTNING CLOAK (was Stormblood until 26 December): the clan's own state.
	-- KuraiRealCloak 2026-12-26 (SmexyWaffles: "less sparkly and more realistic of lightning"): no stars, no splinters, no small arcs all the time. Single discharges with the paths of Thunderbolt
	-- (a simulated one): sudden, once or twice more along the very same path, then the channel glows out; and dark in between. Most leave the body for the ground, some run down a limb.
	-- how bright the channel is after its first flash: { seconds, 0..1 }
	local STROKES = { { { 0, 1 }, { 0.03, 0.12 }, { 0.055, 1 }, { 0.085, 0.2 }, { 0.115, 0.85 }, { 0.17, 0 } }, { { 0, 1 }, { 0.035, 0.1 }, { 0.07, 0.9 }, { 0.12, 0 } }, { { 0, 0.9 }, { 0.055, 0 } } }
	local GLOW = 0.3 -- seconds the channel glows after its last stroke
	local function power(list, t)
		local p = 0
		for i, k in list do
			local n = list[i + 1]
			if t >= k[1] and (not n or t < n[1]) then p = n and k[2] + (n[2] - k[2]) * ((t - k[1]) / (n[1] - k[1])) ^ 2 or 0 end
		end
		return p
	end
	-- count: how many can burn at once. fire(p, q, wide): p, q are functions that give their two ends now. draw(t) -> how bright it all is
	local function channels(host, count)
		local list = {}
		for k = 1, count do
			local a, b = B.spot(host), B.spot(host)
			local x = { a = a, b = b, t0 = -9, last = 0, bolts = {}, embers = {} }
			for n = 0, 1 do
				x.bolts[n], x.embers[n] = B.strip(host, a, b, "rbolt" .. n, 1, 1, 1.4), B.strip(host, a, b, "rember" .. n, 1, 1, 1.3)
				x.bolts[n].LightEmission, x.bolts[n].Brightness = 0.55, 1.9 -- whiter and harder than the jutsu that are thrown
				x.bolts[n].Enabled, x.embers[n].Enabled = false, false
			end
			list[k] = x
		end
		return {
			fire = function(t, p, q, o)
				for _, x in list do
					if t - x.t0 > x.last then
						x.t0, x.p, x.q, x.n = t, p, q, rng:NextInteger(0, 1)
						x.strokes = STROKES[o.weak and 3 or rng:NextInteger(1, 2)]
						x.last = x.strokes[#x.strokes][1] + GLOW
						x.wide, x.bow, x.weak = o.wide or 0.5, rng:NextUnitVector() * r(0.1, 0.3), o.weak
						return true
					end
				end
			end,
			draw = function(t, much)
				local sum = 0
				for _, x in list do
					local age = t - x.t0
					local on = x.p and age <= x.last
					local now = on and power(x.strokes, age) * much or 0
					local done = on and x.strokes[#x.strokes][1] or 0
					local after = on and FX.ss(done * 0.5, done, age) * (1 - FX.ss(done, x.last, age)) * (x.weak and 0.4 or 0.75) * much or 0
					sum = math.max(sum, now * (x.weak and 0.4 or 1))
					for n = 0, 1 do
						x.bolts[n].Enabled, x.embers[n].Enabled = n == x.n and now > 0.03, n == x.n and after > 0.03
					end
					if on and (now > 0.03 or after > 0.03) then
						local p, q = x.p(), x.q()
						local run = q - p
						local long = math.max(run.Magnitude, 0.2)
						run = run.Unit
						if run ~= run then run = -Vector3.yAxis end
						x.a.WorldCFrame, x.b.WorldCFrame = B.facing(p, (run + x.bow).Unit), B.facing(q, (run - x.bow).Unit)
						for _, m in { x.bolts[x.n], x.embers[x.n] } do
							m.Width0, m.Width1, m.CurveSize0, m.CurveSize1 = long * x.wide, long * x.wide, long * 0.3, long * 0.3
						end
						x.bolts[x.n].Transparency = key({ 0, 1 - math.min(now, 1) }, { 0.9, 1 - math.min(now, 1) }, { 1, 1 })
						x.embers[x.n].Transparency = NumberSequence.new(1 - after)
					end
				end
				return sum
			end,
		}
	end
	-- one discharge of somebody's body: it leaps out and ends in the air, or runs down along a limb
	local function strikeFrom(root, parts, set, t, o)
		local from = parts[rng:NextInteger(1, #parts)]
		local at = from.CFrame:PointToObjectSpace((B.onSkin(from)))
		local function p() return from.Parent and from.CFrame * at or root.Position end
		if o.limb then
			local to = parts[rng:NextInteger(1, #parts)]
			local goal = to.CFrame:PointToObjectSpace((B.onSkin(to)))
			return set.fire(t, p, function() return to.Parent and to.CFrame * goal or root.Position end, { weak = true, wide = 0.42 })
		end
		local a, far = r(0, TAU), r(o.near or 2, o.far or 5)
		local way = V3(math.cos(a), r(-0.3, 0.8), math.sin(a)).Unit * far
		return set.fire(t, p, function() return root.Position + way end, { wide = 0.5 }), root.Position + way
	end

	-- KuraiRealSparks 2026-12-26 (SmexyWaffles: "the sparks every once in a while were too video game like"): real arcs of a neon transformer at their own pitch (Pro Sound Effects, sfx/lightning/README.md)
	-- instead of one short clip at random pitches. { recording, second where the snap is, how long }; never the same one twice in a row
	for name, id in { arcSteel = 9114237976, arcA = 9114236059, arcB = 9114237487, arcC = 9114237693, arcD = 9114237705 } do FX.Sound[name] = id end
	local ARCS = { { "arcSteel", 1.46, 0.42 }, { "arcSteel", 3.75, 0.1 }, { "arcSteel", 4.12, 0.12 }, { "arcSteel", 7.24, 0.14 }, { "arcA", 3.37, 0.24 }, { "arcA", 6.39, 0.22 }, { "arcA", 7.34, 0.12 },
		{ "arcB", 0.65, 0.14 }, { "arcB", 0.92, 0.18 }, { "arcB", 3.155, 0.16 }, { "arcC", 0.37, 0.2 }, { "arcC", 1.31, 0.32 }, { "arcD", 0.81, 0.08 }, { "arcD", 1.065, 0.14 } }
	local lastArc = 0
	local function spit(at, volume)
		local k = rng:NextInteger(1, #ARCS - 1)
		if k >= lastArc then k += 1 end
		lastArc = k
		local x = ARCS[k]
		FX.sound(at, x[1], volume, 1, x[2], x[3], 0.1)
	end

	-- before: first one now and then, then more and more, each out into the air
	View.Charge.Rai_Blood = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		local parts = root and B.bodyOf(d.char) or {}
		if #parts == 0 then return end
		local host = FX.host(root.CFrame, Vector3.one * 0.2, d.time + 1.2)
		local set, l, due = channels(host, 4), B.light(host, 18, 0), 0
		l.Color = AIR
		FX.sound(root.Position, "boltCoil", 1.1, 0.75, 0.13, d.time, 0.3, d.time * 0.8)
		FX.sound(root.Position, "arcSteel", 1.1, 1, 1.46, d.time, 0.1)
		FX.run(d.time + 0.5, 0, function(_, t)
			if not root.Parent then return end
			host.CFrame = CFrame.new(root.Position)
			if t < d.time and t >= due then
				due = t + r(0.05, 0.15) * (1.4 - t / d.time)
				strikeFrom(root, parts, set, t, { near = 1.2, far = 3.4, limb = rng:NextNumber() < 0.3 })
			end
			l.Brightness = 2.4 * set.draw(t, 1)
		end)
	end

	-- KuraiRaiMantle 2026-12-26 (SmexyWaffles: "an original design ... stylized vfx real life lightning"): our own cloak. Two things real lightning does:
	-- on his body it does not spark, it glows (SmexyWaffles: "less sparky and more aura like"): St. Elmo's fire, a still halo round whatever is charged, and under it the fern of light that a strike
	-- leaves on the skin (a Lichtenberg figure), from the heart down every limb, soft and breathing;
	-- the strands: a few at a time run from him down into the ground ("make it less like a cape but keep some strands going down into the ground"), loose from each other ("dont make it like a web").
	-- Each one gropes first, strikes white with branches, strikes again without them along the very same path, and breaks up into beads.
	-- Pictures of the marks: vfx-models/elemental-3d/real-lightning/fern.py; the strands are Thunderbolt's own. Rules: notes/jutsu-vfx/lightning-rules.md
	local SKY, PALE = C(20, 120, 255), C(150, 216, 255)
	for name, id in { cfernlimb = "rbxassetid://119815717204961", cfernheart = "rbxassetid://76645315434548", chaze = "rbxassetid://833874434", ctreadhot = "rbxassetid://76077929555281", ctreadember = "rbxassetid://78333293153235" } do FX.Sheet[name] = id end
	for _, name in { "cfernlimb", "cfernheart", "ctreadhot", "ctreadember" } do table.insert(View.Decals, name) end
	FX.Sound.cloakHum = 838152983
	local SIDES = { Enum.NormalId.Front, Enum.NormalId.Back, Enum.NormalId.Left, Enum.NormalId.Right }
	local LATER = { Torso = 0, UpperTorso = 0, LowerTorso = 0.12, ["Left Arm"] = 0.14, ["Right Arm"] = 0.14 } -- seconds after the heart; legs last
	-- how thick he is there with his clothes on: the marks lie over trousers and sleeves, not inside them
	local function girth(char, p)
		local w, d = p.Size.X, p.Size.Z
		for _, m in char:GetDescendants() do
			if m:IsA("MeshPart") and m.Transparency < 1 then
				local at = p.CFrame:PointToObjectSpace(m.Position)
				if math.abs(at.X) < 0.3 and math.abs(at.Z) < 0.3 and math.abs(at.Y) < p.Size.Y / 2 then
					w, d = math.max(w, math.min(m.Size.X, p.Size.X + 0.6)), math.max(d, math.min(m.Size.Z, p.Size.Z + 0.6))
				end
			end
		end
		return V3(w + 0.12, p.Size.Y, d + 0.12)
	end
	local function marks(host, char, parts, late)
		local list = {}
		for _, p in parts do
			if p.Name == "Head" then continue end -- his face stays his own
			local box = Instance.new("Part")
			box.Anchored, box.Massless, box.CanCollide, box.CanQuery, box.CanTouch, box.CastShadow, box.Transparency = false, true, false, false, false, false, 1
			box.Size, box.CFrame = girth(char, p), p.CFrame
			local w = Instance.new("WeldConstraint")
			w.Part0, w.Part1, w.Parent = p, box, box
			local faces = {}
			for i, face in SIDES do
				local d = Instance.new("Decal")
				d.Texture = FX.Sheet[p.Name:find("Torso") and i < 3 and "cfernheart" or "cfernlimb"]
				d.Face, d.UVScale, d.Transparency, d.Parent = face, Vector2.new(0.25, 0.25), 1, box
				faces[i] = d
			end
			box.Parent = host
			table.insert(list, { faces = faces, late = late or LATER[p.Name] or 0.24, k = -1 })
		end
		-- t: seconds since they woke; back: seconds since they began to die (or nil); hot 0..1: he is struck or strikes
		return function(t, back, much, hot)
			for _, x in list do
				local k
				if back then k = 3 - math.floor((back + x.late - 0.24) * 12) -- back into the heart, the limbs first
				elseif t < x.late + 0.32 then k = math.floor((t - x.late) * 12)
				else k = 4 + math.floor((t - x.late) * 10) % 12 end
				for _, d in x.faces do
					if k ~= x.k and k >= 0 then d.UVOffset = Vector2.new(k % 4 * 0.25, k // 4 * 0.25) end
					d.Transparency, d.EmissiveStrength = k < 0 and 1 or 1 - (0.54 + 0.12 * math.sin(t * 2.2) + 0.3 * hot) * much, 1 + 0.5 * hot
				end
				x.k = k
			end
		end
	end

	-- what one strand does, again and again: seconds, picture, how clear. The three pictures of one number show the same path. First it feels its way down; the last one is its rest
	local LIFE = { { 0.14, "rember", 0.35 }, { 0.05, "rbolt", 0 }, { 0.035 }, { 0.05, "rcore", 0 }, { 0.035 }, { 0.06, "rcore", 0.2 }, { 0.2, "rember", 0.1 }, { 0.14, "rember", 0.6 }, { 0.18 } }
	-- the strands: three that take turns, each time from another place on him down into the ground close by. Never a row of them and nothing from one to the next
	local function strands(host, root, parts)
		local list, from = {}, {}
		for _, p in parts do if p.Name ~= "Head" then table.insert(from, p) end end
		for i = 1, 3 do
			local a, b = B.spot(host), B.spot(host)
			list[i] = { a = a, b = b, bolt = B.strip(host, a, b, "rbolt0", 1, 1, 0.3), step = #LIFE, till = i * 0.22, clear = 1 }
			list[i].bolt.Enabled = false
		end
		local function place(x)
			x.n, x.part = rng:NextInteger(0, 1), from[rng:NextInteger(1, #from)]
			local p = B.onSkin(x.part)
			x.at = x.part.CFrame:PointToObjectSpace(p)
			local out = (p - root.Position) * V3(1, 0, 1)
			out = CFrame.Angles(0, r(-0.7, 0.7), 0) * (out.Magnitude > 0.2 and out.Unit or V3(0, 0, 1))
			x.out = out
			-- a little ahead of him while he runs, so he passes it and it drags behind
			x.foot = FX.ground(root.Position + out * r(2, 3.8) + root.AssemblyLinearVelocity * V3(0.1, 0, 0.1), 2)
		end
		return {
			strike = function() for _, x in list do x.step, x.till = #LIFE, 0 end end,
			draw = function(t, much)
				for _, x in list do
					if t >= x.till then
						x.step = x.step % #LIFE + 1
						if x.step == 1 then place(x) end
						local s = LIFE[x.step]
						x.t0, x.till = t, t + s[1] * r(0.7, 1.6)
						x.bolt.Enabled = s[2] ~= nil
						if s[2] then x.bolt.Texture = FX.Sheet[s[2] .. x.n] end
						x.clear = s[3] or 1
					end
					if not x.bolt.Enabled or not x.part.Parent then continue end
					local p = x.part.CFrame * x.at
					local q = x.step == 1 and p:Lerp(x.foot, math.max(FX.ss(x.t0, x.till, t), 0.15)) or x.foot
					local long = (q - p).Magnitude
					if long > 6.5 then -- he ran on: it lets go and takes hold further along
						x.step, x.till, x.bolt.Enabled = #LIFE, t + r(0, 0.1), false
						continue
					end
					long = math.max(long, 0.3)
					x.a.WorldCFrame, x.b.WorldCFrame = B.facing(p, (x.out + V3(0, -0.4, 0)).Unit), B.facing(q, -Vector3.yAxis)
					x.bolt.CurveSize0, x.bolt.CurveSize1, x.bolt.Width0, x.bolt.Width1 = long * 0.35, long * 0.35, long * 0.5, long * 0.5
					x.bolt.Transparency = NumberSequence.new(1 - (1 - x.clear) * much)
				end
			end,
		}
	end
	-- the aura: soft light that rises off him ("radiate off you upwards", "a misty aura but less choppy and follows the player cleanly"; drawn flames, rays, rings and a pillar were tried and refused).
	-- One still picture of a cloud that turns, grows and fades, so nothing steps. Everything hangs on his root by a weld and the puffs are locked to it: it cannot fall behind.
	-- It races ("make the misty aura sparky as in moving fast"): short stretched wisps that shoot up, a light that flickers like a current, and surges at no fixed beat
	local function aura(root, time)
		local list = {}
		local function put(name, size, at, o)
			local p = FX.host(root.CFrame * CFrame.new(at), size, time)
			p.Anchored, p.Massless = false, true
			local w = Instance.new("WeldConstraint")
			w.Part0, w.Part1, w.Parent = root, p, p
			local e = Instance.new("ParticleEmitter")
			e.Texture, e.LightInfluence, e.LightEmission, e.ZOffset, e.LockedToPart = FX.Sheet[name], 0, o.glow, o.z, true
			e.Shape, e.ShapeStyle, e.EmissionDirection, e.SpreadAngle = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume, Enum.NormalId.Top, Vector2.zero
			e.Lifetime, e.Speed, e.Drag = NumberRange.new(o.life[1], o.life[2]), NumberRange.new(o.speed[1], o.speed[2]), o.drag or 0
			e.Rotation, e.RotSpeed, e.Squash = NumberRange.new(-(o.turn or 180), o.turn or 180), NumberRange.new(-60, 60), NumberSequence.new(o.tall or 0)
			e.Color, e.Size, e.Transparency, e.Rate, e.Parent = o.color, o.size, o.clear, 0, p
			table.insert(list, { p = p, e = e, rate = o.rate, seed = #list * 7.3, wild = o.wild })
		end
		-- "clean it up make it nice": one shape, as wide as his shoulders, that dissolves over his head in streaks of different heights (never one pointed tip: that is a flame, and refused); smooth streaks of light with only a breath of cloud in them;
		-- one run of colour, light at his body and deep blue at the edge. They mix like paint (little LightEmission): added up they burn out to white. The places they start from are narrow: the soft edge of the light itself makes the round outline
		local DEEP = C(22, 72, 246)
		put("f9glow", V3(2, 3.4, 0.2), V3(0, 0, 0), { rate = 6, life = { 1.2, 1.6 }, speed = { 0.4, 0.4 }, size = NumberSequence.new(3), clear = key({ 0, 1 }, { 0.4, 0.86 }, { 1, 1 }), z = -2.6, glow = 1, color = ColorSequence.new(DEEP) })
		put("chaze", V3(3.2, 3.8, 1.6), V3(0, -0.3, 0), { rate = 60, life = { 0.4, 0.62 }, speed = { 5, 8 }, tall = 0.35, turn = 40, size = key({ 0, 1.2 }, { 0.4, 2.3 }, { 1, 1.4 }), clear = key({ 0, 1 }, { 0.3, 0.6 }, { 0.6, 0.7 }, { 1, 1 }), z = -2.4, glow = 0.22, wild = true, color = ColorSequence.new(SKY, DEEP) })
		put("f9glow", V3(3, 3.6, 1.4), V3(0, -0.2, 0), { rate = 52, life = { 0.3, 0.5 }, speed = { 7, 12 }, tall = 0.6, turn = 6, size = key({ 0, 1.2 }, { 0.35, 2.4 }, { 1, 1 }), clear = key({ 0, 1 }, { 0.25, 0.62 }, { 0.6, 0.66 }, { 1, 1 }), z = -2.2, glow = 0.22, wild = true, color = ColorSequence.new(C(96, 176, 255), DEEP) })
		put("f9glow", V3(3, 2, 1.4), V3(0, 1.2, 0), { rate = 58, life = { 0.22, 0.62 }, speed = { 9, 16 }, tall = 1.3, turn = 3, size = key({ 0, 0.9 }, { 0.3, 1.7 }, { 1, 0.7 }), clear = key({ 0, 1 }, { 0.2, 0.68 }, { 0.55, 0.74 }, { 1, 1 }), z = -2.2, glow = 0.22, wild = true, color = ColorSequence.new(C(96, 176, 255), DEEP) })
		local surge = 0
		return {
			draw = function(on, t)
				for _, x in list do
					x.e.Rate = x.rate * on
					x.e.Brightness = 1 + (x.wild and 0.55 or 0.2) * math.noise(t * 15, x.seed) + (x.wild and 0.25 or 0.1) * math.noise(t * 38, x.seed)
				end
				if on > 0 and t > surge then
					surge = t + r(0.12, 0.45)
					local x = list[rng:NextInteger(2, #list)]
					x.e:Emit(rng:NextInteger(3, 6))
				end
			end,
			burst = function() for _, x in list do x.e:Emit(math.ceil(x.rate * 0.5)) end end,
			destroy = function() for _, x in list do x.p:Destroy() end end,
		}
	end

	View.Set.Rai_Blood = function(d)
		if not d.char then return end
		local root = d.char:FindFirstChild("HumanoidRootPart")
		local parts = root and B.bodyOf(d.char) or {}
		if #parts == 0 then return end
		local age = d.age or 0
		local left = d.time - age
		local host = FX.host(root.CFrame, Vector3.one * 0.2, left + 2)
		local set = channels(host, 3)
		local mark, strand, glow = marks(host, d.char, parts), strands(host, root, parts), aura(root, left + 2)
		local hot = age < 0.5 and 1 or 0
		local l = B.light(host, 17, 0)
		l.Color = AIR
		-- the edge of his body is lit all the time, his face and clothes stay readable
		local rim = Instance.new("Highlight")
		rim.FillColor, rim.OutlineColor, rim.FillTransparency, rim.OutlineTransparency, rim.DepthMode = SKY, PALE, 1, 1, Enum.HighlightDepthMode.Occluded
		rim.Adornee, rim.Parent = d.char, host
		local hum = Instance.new("Sound")
		hum.SoundId, hum.Looped, hum.Volume, hum.PlaybackSpeed = "rbxassetid://" .. FX.Sound.cloakHum, true, 0, 0.9
		hum.RollOffMinDistance, hum.RollOffMaxDistance, hum.RollOffMode, hum.Parent = 12, 110, Enum.RollOffMode.InverseTapered, host
		hum:Play()
		FX.Tween(hum, 0.3, { Volume = 0.35 })
		local due, heard = r(0.3, 0.8), 0
		if age < 0.5 then
			-- it breaks out of him: the halo shoots up, bolts leap off him
			strand.strike()
			glow.burst()
			for _ = 1, 3 do strikeFrom(root, parts, set, 0, { near = 4, far = 8 }) end
			local lie, ground = Kit.flatOn(root.Position)
			B.creep(ground, tiltOf(lie.UpVector), 13, 0.5)
			FX.flash(root.Position, SKY, 38, 3.6, 0.3)
			FX.shake(root.Position, 0.6, 0.35)
			FX.sound(root.Position, "boltCrack", 1.1, 0.8, 0.03, 0.07, 0.18, nil, 4)
			FX.sound(root.Position, "boltThunder", 1.9, 0.55, 0.574, 0.5, 1.6, nil, 9)
			due = 0.6
		end
		local ending, clock = nil, 0
		local run = FX.run(left + 1.5, 0, function(_, t, dt)
			clock = t
			if not root.Parent then return end
			host.CFrame = CFrame.new(root.Position)
			local much = FX.ss(0, 0.15, t) * (ending and 1 - FX.ss(ending, ending + 0.4, t) or 1)
			-- it gutters before it goes out
			if not ending and t > left - 1.5 then much *= 0.35 + 0.65 * math.abs(math.sin(t * 9)) end
			hot = math.max(0, hot - dt * 5)
			mark(t + (age < 0.5 and 0 or 9), ending and t - ending, ending and 1 or much, hot)
			strand.draw(t, much)
			glow.draw(ending and 0 or much, t)
			if not ending and t >= due then
				due = t + r(0.5, 1.3)
				local ok, foot = strikeFrom(root, parts, set, t, {})
				hot = math.max(hot, 0.7)
				if ok and t - heard > 0.4 then
					heard = t
					spit(foot, 1.4)
				end
			end
			local lit = set.draw(t, much)
			l.Brightness = (0.7 + 0.4 * math.noise(t * 9, 3) + 1.8 * lit) * much
			rim.FillTransparency, rim.OutlineTransparency = 1 - (0.08 + 0.05 * lit) * much, 1 - 0.3 * much
		end, function()
			glow.destroy()
			host:Destroy()
		end)
		return {
			-- he is struck: it leaps out of him at once
			poke = function()
				hot = 1
				strand.strike()
				for _ = 1, 2 do strikeFrom(root, parts, set, clock, { near = 3, far = 6 }) end
			end,
			stop = function()
				if ending then return end
				ending = clock
				FX.Tween(hum, 0.4, { Volume = 0 })
				task.delay(0.6, function() FX.stop(run) end)
			end,
		}
	end

	---------------------------------------------------------------- THUNDER TREAD: one stamp, and the ground carries it. d: at, radius, ends (whom it struck)
	-- KuraiTreadFern 2026-12-26 (SmexyWaffles: "start with another base clan move", in the style of the cloak): the veins wake in his leg; the stamp drives a fern of lightning over the ground, as real
	-- strikes leave it there, exactly as far as it hits; it strikes twice along the same paths and breaks up into beads. Out of it a bolt leaps into everybody it struck.
	-- Pictures: vfx-models/elemental-3d/real-lightning/tread.py
	View.Charge.Rai_Tread = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		local leg = {}
		for _, n in { "Right Leg", "RightUpperLeg", "RightLowerLeg", "RightFoot" } do table.insert(leg, d.char:FindFirstChild(n)) end
		if not root or #leg == 0 then return end
		local down = d.time + 0.3 -- the light stays in his leg until just after the stamp
		local host = FX.host(CFrame.new(leg[1].Position), Vector3.one * 0.2, down + 1)
		local mark, l = marks(host, d.char, leg, 0), B.light(host, 11, 0)
		-- a picture that nothing shows may have left the graphics card (InkView.keep). The fern is big and there for a blink only: so it is drawn now already, all but clear, under him
		local early = FX.host(CFrame.new(FX.ground(root.Position, 2) + V3(0, 0.1, 0)), V3(24, 0.05, 24), down + 0.8)
		for _, name in { "ctreadhot", "ctreadember" } do
			local p = Instance.new("Decal")
			p.Texture, p.Face, p.Transparency, p.Parent = FX.Sheet[name], Enum.NormalId.Top, 0.98, early
		end
		l.Color = AIR
		FX.sound(root.Position, "boltCoil", 1.1, 0.75, 0.13, d.time, 0.3, d.time * 0.8)
		FX.sound(root.Position, "arcSteel", 1.1, 1, 1.46, d.time, 0.1)
		FX.run(down + 0.6, 0, function(_, t)
			if not leg[1].Parent then return end
			host.CFrame = CFrame.new(leg[1].Position)
			local hot = FX.ss(d.time * 0.4, d.time, t) * (1 - FX.ss(down, down + 0.25, t))
			mark(t, t > down and t - down or nil, 1, hot)
			l.Brightness = 2.4 * hot
		end, function() host:Destroy() end)
	end

	-- how bright the fern is: { seconds, 0..1 }; dark for a blink, then the second stroke along the very same paths
	local FERN = { { 0, 1 }, { 0.15, 1 }, { 0.16, 0 }, { 0.2, 0 }, { 0.201, 1 }, { 0.27, 0.9 }, { 0.34, 0 } }
	View.Hit.Rai_Tread = function(d)
		local lie, ground = Kit.flatOn(d.at)
		local tilt, R = tiltOf(lie.UpVector), d.radius
		local up = tilt.UpVector
		local fern = FX.host(CFrame.new(ground + up * 0.14) * tilt * CFrame.Angles(0, r(0, TAU), 0), V3(1, 0.05, 1), 2)
		local pics = {}
		for i, name in { "ctreadember", "ctreadhot" } do
			local p = Instance.new("Decal")
			p.Texture, p.Face, p.ZIndex, p.Transparency, p.EmissiveStrength, p.Parent = FX.Sheet[name], Enum.NormalId.Top, i, 1, i == 2 and 2 or 1.2, fern
			pics[i] = p
		end
		FX.run(1.35, 0, function(_, t)
			local far = 2 * R * math.max(FX.out(t / 0.11, 2.2), 0.08)
			fern.Size = V3(far, 0.05, far)
			pics[2].Transparency = 1 - math.min(power(FERN, t), 1)
			pics[1].Transparency = 1 - FX.ss(0.14, 0.2, t) * (1 - FX.ss(0.55, 1.3, t))
			pics[1].EmissiveStrength = 1.2 * (1 - 0.7 * FX.ss(0.4, 1.2, t))
		end, function() fern:Destroy() end)
		-- into everybody it struck, and a few that find nobody and end in the air
		local host = FX.host(CFrame.new(ground), Vector3.one * 0.2, 2)
		local set, goals = channels(host, 11), {}
		for i, at in d.ends or {} do
			if i > 4 then break end
			local flat = (at - ground) * V3(1, 0, 1)
			local from = FX.ground(ground + flat - (flat.Magnitude > 0.1 and flat.Unit or V3(1, 0, 0)) * math.min(3.6, flat.Magnitude * 0.7), 4)
			table.insert(goals, { when = 0.11 * math.min(flat.Magnitude / R, 1), from = from, to = at + V3(0, 1, 0), hit = true })
		end
		for _ = 1, 3 do
			local a, far = r(0, TAU), r(0.35, 0.85) * R
			local from = FX.ground(ground + V3(math.cos(a), 0, math.sin(a)) * far, 4)
			table.insert(goals, { when = r(0.05, 0.3), from = from, to = from + V3(r(-1.5, 1.5), r(2.4, 4), r(-1.5, 1.5)) })
		end
		FX.run(1.2, 0, function(_, t)
			for _, g in goals do
				if g.done or t < g.when then continue end
				g.done = true
				set.fire(t, function() return g.from end, function() return g.to end, { wide = g.hit and 0.95 or 0.55, weak = not g.hit })
				-- twice into whoever is struck, from two sides
				if g.hit and not g.again then table.insert(goals, { when = g.when + 0.09, from = FX.ground(g.from + V3(r(-2, 2), 0, r(-2, 2)), 4), to = g.to - V3(0, 1.4, 0), hit = true, again = true }) end
				if g.hit then
					FX.flash(g.to, AIR, 16, 3, 0.25)
					if not g.again then spit(g.to, 1.3) end
				end
			end
			set.draw(t, 1)
		end, function() host:Destroy() end)
		FX.flash(ground + V3(0, 3, 0), AIR, 42, 3.8, 0.32)
		FX.shake(ground, 1, 0.4)
		FX.sound(ground, "earthHit", 1, 0.7, nil, nil, nil, nil, 8)
		FX.sound(ground, "boltCrack", 1.1, 0.8, 0.03, 0.07, 0.18, nil, 4)
		FX.sound(ground, "boltThunder", 2, 0.5, 0.574, 0.5, 1.6, nil, 10)
		task.delay(0.2, spit, ground, 1.2)
	end

	---------------------------------------------------------------- STORM RAM: he is gone, and he is there: one thick bolt along his whole way. d: from, to, ends (whom he ran through)
	View.Hit.Rai_Ram = function(d)
		local way = d.to - d.from
		local long = way.Magnitude
		if long < 1 then return end
		local dir = way.Unit
		local side = V3(-dir.Z, 0, dir.X)
		-- the bolt itself and two thinner ones that cross it from one side to the other
		local ropes = {}
		for k = 1, 3 do
			ropes[k] = { bolt = B.living(FX.host(CFrame.new(d.from), Vector3.one * 0.2, 1.6), k == 1 and 9 or 5, 1.4 - k * 0.1), off = k == 1 and Vector3.zero or side * (k * 2 - 5) * 1.7 + V3(0, k == 2 and 1.1 or -1, 0) }
		end
		local function ends(x, q) return d.from + x.off, d.from + x.off * (1 - 2 * q) + way * q end
		FX.run(0.2, 0, function(_, t)
			local q = math.max(FX.ss(0, 0.07, t), 0.05)
			for k, x in ropes do local p, e = ends(x, q) x.bolt.draw(p, e, t + k * 0.3, 0) end
		end, function()
			-- only the thick one glows on; three of them would be a railway
			for k, x in ropes do
				if k == 1 then x.bolt.melt(0.42, function() return ends(x, 1) end) else x.bolt.draw(d.from, d.to, 1, 1) end
			end
		end)
		-- the ground under his way catches it
		for s = 4, long - 2, 6 do
			task.delay(0.02 + s / long * 0.08, function()
				local lie, ground = Kit.flatOn(d.from + dir * s)
				B.creep(ground, tiltOf(lie.UpVector), r(5, 7.5), 0.45)
				B.land(ground + V3(0, 1, 0), { sparks = 5, speed = 26, hops = { { 0.04, 0.06, 3.4 }, { 0.2, 0.05, 2.4 } } })
			end)
		end
		B.land(d.from, { star = 7, life = 0.22, sparks = 10, speed = 32, hops = { { 0.1, 0.06, 4.4 } } })
		task.delay(0.08, function()
			local _, ground, rock = Kit.flatOn(d.to)
			View.boltBurst(ground, 6.5, rock)
			FX.flash(d.to, AIR, 38, 3.6, 0.3)
			FX.shake(d.to, 1, 0.4)
			FX.sound(d.to, "boltCrack", 1.3, 0.65, 0.03, 0.08, 0.2, nil, 5)
			FX.sound(d.to, "boltThunder", 2.1, 0.48, 0.574, 0.5, 1.7, nil, 10)
		end)
		for _, at in d.ends or {} do
			task.delay((at - d.from).Magnitude / long * 0.08, function()
				B.land(at, { star = 8, life = 0.26, sparks = 16, speed = 40, hops = { { 0.12, 0.06, 5 }, { 0.26, 0.05, 3.6 }, { 0.42, 0.05, 2.4 } } })
				FX.flash(at, AIR, 22, 3, 0.22)
				FX.sound(at, "boltBurst", 1, 0.8, 0.13, 0.1, 0.3, nil, 6)
			end)
		end
		FX.sound(d.from, "boltSnap", 2.6, 0.8, 0, 0.07, 0.15, nil, 5)
		FX.sound(d.from, "boltZap", 1.6, 0.8, 0.362, 0.2, 0.25, nil, 5)
	end
end
