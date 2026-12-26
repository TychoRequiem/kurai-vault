-- KuraiOldForms 2026-12-25 (SmexyWaffles: "redo all the old moves"): the older water jutsu out of the same solid water as Water Ball, River Jet and Wellspring. Client only. Server: InkJutsu, InkForms.
-- Tools: InkWater (View.Water); the dragon, the copies and the seals: InkDragon, InkBolts, InkSeals; the bell: vfx-models/elemental-3d/dragon/bell.py (InkParts.wbell). Nothing stays on the floor.
return function(View)
	local FX, Kit, W = View.FX, View.Kit, View.Water
	local ss, out, V3, C = FX.ss, FX.out, Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local solid, drops, light = W.solid, W.drops, W.light
	local TAU, WIDE, AWAY = math.pi * 2, Vector2.new(180, 180), CFrame.new(0, -5000, 0)
	local BALL, BOX = Enum.ParticleEmitterShape.Sphere, Enum.ParticleEmitterShape.Box
	local SKIN = FX.Parts:WaitForChild("wball0"):FindFirstChildOfClass("SurfaceAppearance")
	local BLUE = FX.Parts.wball0.Color
	View.Set = View.Set or {}
	local function off(list) for _, e in list do e.Enabled = false end end

	-- water that keeps running somewhere
	local function running(host, volume, speed, reach)
		local s = Instance.new("Sound")
		s.SoundId, s.Looped, s.Volume, s.PlaybackSpeed = "rbxassetid://" .. FX.Sound.waterGo, true, 0, speed
		s.RollOffMinDistance, s.RollOffMaxDistance, s.RollOffMode, s.Parent = 14, reach or 140, Enum.RollOffMode.InverseTapered, host
		s:Play()
		FX.Tween(s, 0.3, { Volume = volume })
		return s
	end
	-- fine spray, paler and thinner than the wind's vapour
	local function mist(host, o)
		if not View.Wind then return { Emit = function() end } end
		local e = View.Wind.vapour(host, "wmist", { life = o.life, speed = o.speed, size = o.size, rate = o.rate, clear = o.clear or 0.6, spread = o.spread or WIDE, shape = o.shape or BOX, drag = o.drag or 2, pull = o.pull or V3(0, 2, 0) })
		e.Color = ColorSequence.new(C(226, 240, 244))
		return e
	end
	-- a crown of water that leaps up where something heavy lands: the last moments of Wellspring, small. s: 1 = about eight studs wide
	local CROWN = { 0, 0.07, 0.17, 0.42 }
	local function crown(ground, s, tall)
		local body, yaw = solid("wspring", 6), r(0, TAU)
		FX.run(CROWN[4], 0, function(_, t)
			local k = t < CROWN[2] and 1 or t < CROWN[3] and 2 or 3
			local q = math.clamp((t - CROWN[k]) / (CROWN[k + 1] - CROWN[k]), 0, 1)
			local shape = k == 1 and 0 or k == 2 and 4 or 5
			local grow = k == 1 and 0.55 + 0.45 * q or k == 2 and 0.92 + 0.1 * q or 1.02 + 0.12 * q
			body.show(shape, CFrame.new(ground - V3(0, k == 3 and s * (1 * q + 3 * q * q) or 0, 0)) * CFrame.Angles(0, yaw + 2 * t, 0), V3(s * grow, s * tall * (k == 2 and 1 - 0.25 * q or 1), s * grow), k == 3 and ss(0.55, 1, q) or 0)
		end, body.destroy)
		local host = FX.host(CFrame.new(ground + V3(0, 0.6, 0)), V3(2.6 * s, 0.4, 2.6 * s), 1.4)
		drops(host, { life = { 0.35, 0.65 }, speed = { 10 * s + 4, 22 * s + 6 }, size = 0.2, spread = Vector2.new(36, 36), pull = V3(0, -62, 0) }):Emit(math.ceil(9 * s + 3))
	end
	-- a flat swirl on the ground that drains away: q 0..1 grows, gone 0..1 drains
	local function pool(ground, wide)
		local body, yaw = solid("wpool", 3), r(0, TAU)
		return function(t, q, gone)
			local w = wide * 1.12 * (0.15 + 0.85 * q) * (1 - 0.97 * gone)
			body.show(math.floor(t / 0.09) % 3, CFrame.new(ground) * CFrame.Angles(0, yaw + 3.4 * t + 3 * gone, 0), V3(w, (1 + 0.7 * q) * (1 - 0.75 * gone), w))
		end, body.destroy
	end

	---------------------------------------------------------------- water gathers before his hands (Water Double, Running Rain: before the mouth)
	for _, n in { "Curtain", "Bell", "Downpour", "Dragon", "Twins", "Seals" } do View.Charge["Water_" .. n] = View.Charge.Water_Jet end
	View.Charge.Water_Running, View.Charge.Water_Double = View.Charge.Water_Drop, View.Charge.Water_Jet

	---------------------------------------------------------------- FALLING CURTAIN: water shoots up along a line and falls and does not stop falling. d: at (CFrame), width, height, time, age
	View.Set.Water_Curtain = function(d)
		local age = d.age or 0
		local left, half, high = d.time - age, d.width / 2, d.height
		local host = FX.host(d.at * CFrame.new(0, 0.5, 0), V3(d.width, 0.6, 3.4), left + 3)
		-- one sheet, four moments of it (bell.py). It stands on the lowest ground under it, so nothing gapes on a slope
		local sheet, low = solid("wfalls", 4), math.huge
		for k = -1, 1 do low = math.min(low, FX.ground((d.at * CFrame.new(k * half * 0.9, 1, 0)).Position, 6).Y) end
		local foot = CFrame.new(0, math.max(low - d.at.Y, -4) - 0.15, 0) + V3(d.at.X, d.at.Y, d.at.Z)
		foot = foot * d.at.Rotation
		high += d.at.Y - foot.Y
		local on = {
			drops(host, { life = { 0.3, 0.6 }, speed = { 8, 18 }, size = 0.2, spread = Vector2.new(48, 48), pull = V3(0, -58, 0) }),
			mist(host, { life = { 0.5, 1 }, speed = { 2, 6 }, size = { 1.2, 2.6 }, rate = 26, clear = 0.55 }),
		}
		on[1].Rate, on[1].Enabled = 90, true
		local top = FX.host(d.at * CFrame.new(0, high, 0), V3(d.width, 0.6, 1.4), left + 2)
		on[3] = drops(top, { life = { 0.4, 0.7 }, speed = { 3, 9 }, size = 0.17, spread = Vector2.new(60, 60), pull = V3(0, -50, 0) })
		on[3].Rate, on[3].Enabled = 26, true
		local flow = running(host, 0.8, 0.85, 150)
		if age < 0.5 then
			FX.sound(host.Position, "waterHit", 1, 0.75)
			FX.shake(host.Position, 0.4, 0.4)
		end
		local ending, clock, hurt = nil, 0, 0
		local over
		local run = FX.run(left + 1, 0, function(_, t, dt)
			clock = t
			hurt *= math.exp(-dt * 6)
			-- up in a quarter of a second, a little too high, then it stands; at the end it falls down in itself
			local q = age > 1 and 1 or math.clamp(t / 0.28, 0, 1)
			local up = out(q, 2) + 0.1 * math.sin(math.clamp((t - 0.16) / 0.32, 0, 1) * math.pi)
			local gone = ending and math.clamp((t - ending) / 0.34, 0, 1) or 0
			local tall = math.max(high / 15 * up * (1 + 0.015 * math.sin(t * 6)) * (1 - gone * gone), 0.02)
			sheet.show(math.floor(t / 0.075) % 4, foot * CFrame.new(0, 0, hurt * 0.5 * math.sin(t * 26)), V3(d.width / 24 * (0.6 + 0.4 * out(q, 2)), tall, (0.8 + 0.2 * q) * (1 + 0.5 * gone + 0.25 * hurt)), 0.12 + 0.3 * gone)
		end, sheet.destroy)
		return {
			poke = function(e)
				hurt = 1
				View.splash(e.at, 5, d.at.LookVector, true, true)
				FX.sound(e.at, "waterHit", 0.8, 1)
			end,
			stop = function()
				if over then return end
				over, ending = true, clock
				FX.Tween(flow, 0.4, { Volume = 0 })
				off(on)
				task.delay(0.3, function()
					for k = -2, 2 do crown(FX.ground((d.at * CFrame.new(k * half * 0.42, 1, 0)).Position, 6), 0.55, 0.45) end
					FX.sound(host.Position, "waterHit", 1, 0.8)
				end)
				task.delay(0.6, function() FX.stop(run) end)
			end,
		}
	end

	---------------------------------------------------------------- STILL WATER BELL: two skins of water that turn against each other. What hits it is swallowed: rings run out from the place. d: at, radius, time, age
	View.Set.Water_Bell = function(d)
		local age, R = d.age or 0, d.radius
		local left = d.time - age
		local _, ground = Kit.flatOn(d.at)
		local src = FX.Parts:FindFirstChild("wbell")
		if not src then return end
		local skins = {}
		for i, o in { { 1, 0.5, 0.42 }, { 0.955, -0.8, 0.66 } } do -- how big, turns, how clear
			local p = FX.stone("wbell")
			p.CFrame = AWAY
			skins[i] = { p = p, size = o[1], turn = o[2], clear = o[3], yaw = r(0, TAU), base = p.Size, mid = src:GetAttribute("Mid") }
		end
		local host = FX.host(CFrame.new(ground + V3(0, 0.4, 0)), V3(R * 2, 0.4, R * 2), left + 2.5)
		local on = { drops(host, { life = { 0.3, 0.6 }, speed = { 5, 12 }, size = 0.17, spread = Vector2.new(30, 30), pull = V3(0, -50, 0), shape = Enum.ParticleEmitterShape.Disc }), mist(host, { life = { 0.6, 1.1 }, speed = { 1, 3 }, size = { 1, 2 }, rate = 10, clear = 0.62, shape = Enum.ParticleEmitterShape.Disc }) }
		on[1].Rate, on[1].Enabled, on[1].ShapeStyle = 34, true, Enum.ParticleEmitterShapeStyle.Surface
		if on[2].Enabled then on[2].ShapeStyle = Enum.ParticleEmitterShapeStyle.Surface end
		local flow = running(host, 0.45, 0.7, 130)
		if age < 0.5 then
			crown(ground, 1.5, 0.8)
			FX.sound(ground, "waterIn", 0.7, 0.75)
			FX.sound(ground, "waterHit", 0.8, 0.75)
			FX.shake(ground, 0.35, 0.35)
		end
		local me = game:GetService("Players").LocalPlayer
		local ending, clock, hurt, thin, over = nil, 0, 0, 0, false
		local run = FX.run(left + 1, 0, function(_, t, dt)
			clock = t
			hurt *= math.exp(-dt * 3.5)
			local mine = me and me.Character and me.Character:FindFirstChild("HumanoidRootPart")
			local inside = mine and (mine.Position - ground).Magnitude < R or (workspace.CurrentCamera.CFrame.Position - ground).Magnitude < R + 1
			thin += ((inside and 0.3 or 0) - thin) * math.min(dt * 7, 1)
			local q = age > 1 and 1 or math.clamp(t / 0.34, 0, 1)
			local up = out(q, 2) + 0.07 * math.sin(math.clamp((t - 0.2) / 0.35, 0, 1) * math.pi)
			local gone = ending and math.clamp((t - ending) / 0.34, 0, 1) or 0
			for i, x in skins do
				local wob = 0.012 * math.sin(t * 5 + i * 2) + hurt * 0.05 * math.sin(t * 21 + i * 2)
				local w = R * x.size * (0.55 + 0.45 * up) * (1 + wob + 0.18 * gone)
				local h = math.max(R * x.size * up * (1 - wob * 1.4) * (1 - gone * gone), 0.05)
				x.p.Size = x.base * V3(w, h, w)
				x.p.Transparency = math.min(x.clear + thin + 0.4 * gone, 1)
				x.p.CFrame = CFrame.new(ground) * CFrame.Angles(0, x.yaw + t * x.turn, 0) * CFrame.new(x.mid * V3(w, h, w))
			end
		end, function() for _, x in skins do x.p:Destroy() end end)
		return {
			poke = function(e)
				hurt = 1
				local dir = e.at - ground
				dir = dir.Magnitude > 0.1 and dir.Unit or Vector3.yAxis
				View.splash(e.at, 4.6, -dir, true, false)
				-- swallowed: a dull gulp
				FX.sound(e.at, "waterHit", 0.8, 0.7)
				FX.sound(e.at, "waterIn", 0.5, 0.6)
			end,
			stop = function()
				if over then return end
				over, ending = true, clock
				FX.Tween(flow, 0.4, { Volume = 0 })
				off(on)
				task.delay(0.24, function()
					for k = 1, 7 do
						local a = k / 7 * TAU
						crown(FX.ground(ground + V3(math.cos(a), 0, math.sin(a)) * R, 5), 0.5, 0.5)
					end
					FX.sound(ground, "waterHit", 1, 0.75)
					FX.shake(ground, 0.35, 0.35)
				end)
				task.delay(0.36, function() FX.stop(run) end)
			end,
		}
	end

	---------------------------------------------------------------- RUNNING RAIN: three small Water Balls out of one breath
	View.Fly.Water_Running = View.Fly.Water_Drop

	---------------------------------------------------------------- BLACK DOWNPOUR: heavy, dark lumps out of a dark rain. d: at, wait, radius
	local DARK = C(150, 164, 178)
	View.Strike.Water_Downpour = function(d)
		local _, ground = Kit.flatOn(d.at)
		local dead = false
		-- the rain itself, all round the place, before the lump comes
		local sky = FX.host(CFrame.new(ground + V3(0, 34, 0)), V3(d.radius * 3.2, 1, d.radius * 3.2), d.wait + 1.6)
		local rain = drops(sky, { life = { 0.36, 0.42 }, speed = { 84, 92 }, size = 0.2, spread = Vector2.new(1, 1), drag = 0, pull = V3(0, -20, 0) })
		rain.EmissionDirection, rain.Orientation, rain.Rotation, rain.Squash = Enum.NormalId.Bottom, Enum.ParticleOrientation.VelocityParallel, NumberRange.new(0), NumberSequence.new(-2.6)
		rain.Color, rain.Rate, rain.Enabled = ColorSequence.new(C(176, 196, 206), C(96, 118, 132)), 120, true
		task.delay(d.wait + 0.5, function() rain.Enabled = false end)
		local slant = V3(r(-6, 6), 46, r(-6, 6))
		local body, FALL = solid("wball", 4), 0.34
		if body.tint then body.tint(DARK) end
		local big = d.radius * 0.42
		FX.run(FALL, math.max(d.wait - FALL, 0), function(q, t)
			if dead then return end
			local at = ground + slant * (1 - q)
			body.show(math.floor(t / 0.07) % 4, CFrame.lookAt(at, at - slant) * CFrame.Angles(0, 0, -t * 8), V3(big, big, big * 1.25))
		end, function()
			body.destroy()
			if dead then return end
			crown(ground, d.radius / 4.3, 0.75)
			local host = FX.host(CFrame.new(ground + V3(0, 0.6, 0)), V3(d.radius, 0.4, d.radius), 1.6)
			mist(host, { life = { 0.5, 0.9 }, speed = { 5, 12 }, size = { 1.1, 2.2 }, clear = 0.5, drag = 5 }):Emit(7)
			FX.shake(ground, 0.4, 0.22)
			FX.sound(ground, "waterHit", 0.8, r(0.65, 0.8), nil, nil, nil, nil, 5)
		end)
		return { stop = function() dead = true rain.Enabled = false end }
	end

	---------------------------------------------------------------- RIVER DRAGON: a river that got up; the same surface as the other water, spray off its whole length
	View.Fly.Water_Dragon = function(d)
		for h in W.growing do if (h.Position - d.from).Magnitude < 9 then h:Destroy() end end
		local hosts, flow = {}, nil
		return View.dragon(d, {
			scale = 1.2, pieces = 15,
			dress = function(p, name)
				p.CastShadow = false
				if name == "eyes" then
					p.Material, p.Color = Enum.Material.Neon, C(226, 252, 255)
				else
					p.Material, p.Color = Enum.Material.SmoothPlastic, BLUE
					if SKIN then SKIN:Clone().Parent = p end
				end
			end,
			born = function()
				local time = d.range / d.speed + 6
				for i = 1, 6 do
					local host = FX.host(CFrame.new(d.from), V3(2.2, 1.8, 4.6), time)
					local spray = drops(host, { life = { 0.35, 0.7 }, speed = { 2, 9 }, size = 0.2, spread = WIDE, pull = V3(0, -42, 0) })
					hosts[i] = { host = host, on = { spray, mist(host, { life = { 0.35, 0.65 }, speed = { 1, 4 }, size = { 0.9, 1.8 }, rate = 0, clear = 0.62 }) } }
				end
				flow = running(hosts[1].host, 1.1, 0.7, 240)
				local ground = FX.ground(d.from, 5)
				crown(ground, 1.2, 1.1)
				View.splash(d.from, 5, d.dir, true, false)
				FX.sound(d.from, "waterGo", 1.1, 0.6)
				FX.sound(d.from, "waterHit", 1, 0.65)
				FX.shake(d.from, 0.5, 0.4)
			end,
			each = function(me)
				for i, x in hosts do
					local at = me.at((i - 0.5) / #hosts * me.long * 0.95)
					x.on[1].Rate = 24
					if typeof(x.on[2]) == "Instance" then x.on[2].Rate = 12 x.on[2].Enabled = at ~= nil end
					x.on[1].Enabled = at ~= nil
					if at then x.host.CFrame = at end
				end
			end,
			burst = function(_, at, dir, hit)
				FX.Tween(flow, 0.4, { Volume = 0 })
				View.splash(at, 12, dir, false, hit)
				local ground = FX.ground(at, 6)
				if at.Y - ground.Y < 9 then
					task.delay(0.05, crown, ground, 1.9, 1.2)
					local host = FX.host(CFrame.new(ground + V3(0, 1, 0)), V3(6, 1, 6), 2)
					mist(host, { life = { 0.7, 1.2 }, speed = { 8, 18 }, size = { 1.8, 3.4 }, clear = 0.42, drag = 5 }):Emit(12)
				end
				FX.shake(at, 0.95, 0.5)
				FX.sound(at, "waterHit", 1.3, 0.55, nil, nil, nil, nil, 7)
			end,
			gone = function() for _, x in hosts do for _, e in x.on do if typeof(e) == "Instance" then e.Enabled = false end end task.delay(1, function() x.host:Destroy() end) end end,
		})
	end

	---------------------------------------------------------------- WATER DOUBLE and TWIN CURRENTS: himself made of water; at the end he loses his shape and falls down as a splash
	local function double(d)
		local host, on
		return View.copy(d, {
			dress = function(m, parts)
				for _, x in m:GetDescendants() do
					if x:IsA("Clothing") or x:IsA("ShirtGraphic") or x:IsA("BodyColors") or x:IsA("SurfaceAppearance") then x:Destroy() elseif x:IsA("SpecialMesh") then x.TextureId = "" end
				end
				for _, p in parts do
					p.Material, p.Color, p.Transparency, p.Reflectance = Enum.Material.Glass, BLUE:Lerp(C(40, 120, 140), 0.45), 0.34, 0.2
					if p:IsA("MeshPart") then
						p.TextureID = ""
						if SKIN then SKIN:Clone().Parent = p end
					end
				end
				local lit = Instance.new("Highlight")
				lit.FillColor, lit.FillTransparency, lit.OutlineColor, lit.OutlineTransparency, lit.DepthMode = C(110, 190, 205), 0.9, C(224, 244, 248), 0.3, Enum.HighlightDepthMode.Occluded
				lit.Parent = m
			end,
			born = function(body)
				local at = body.root.Position
				host = FX.host(CFrame.new(at), V3(2.4, 4.2, 1.5), d.time + 2)
				on = { drops(host, { life = { 0.3, 0.6 }, speed = { 0, 4 }, size = 0.16, spread = WIDE, pull = V3(0, -44, 0) }) }
				on[1].Rate, on[1].Enabled = 36, true
				crown(FX.ground(at, 4), 0.7, 1.2)
				FX.sound(at, "waterHit", d.k == 1 and 0.8 or 0.35, 1.05)
				FX.sound(at, "waterIn", 0.4, 1)
			end,
			each = function(_, body) host.CFrame = body.root.CFrame end,
			blow = function(_, goal)
				task.delay(0.08, function() View.splash(goal, 3.4, goal - host.Position, true, true) end)
			end,
			gone = function(body)
				off(on)
				local at = body.root.Position
				local ground = FX.ground(at, 4)
				crown(ground, 0.95, 0.8)
				local flat, gone = pool(ground, 3)
				FX.run(0.7, 0, function(q, t) flat(t, ss(0, 0.2, q), ss(0.45, 1, q)) end, gone)
				FX.sound(at, "waterHit", 0.8, 0.9)
			end,
		})
	end
	View.Set.Water_Double, View.Set.Water_Twins = double, double

	---------------------------------------------------------------- SEAL OF FIVE RIVERS: a pool turns on every seal, a ball of water climbs out of it and is thrown
	View.Set.Water_Seals = function(d)
		return View.seals(d, {
			color = C(120, 206, 226), glow = 1.6,
			born = function(k, ground, _, _, left)
				local flat, dry = pool(ground, 2.9)
				local ball, yaw = solid("wball", 4), r(0, TAU)
				local host = FX.host(CFrame.new(ground + V3(0, 1, 0)), V3(1, 1, 1), left + 1)
				local drip = drops(host, { life = { 0.25, 0.5 }, speed = { 0, 3 }, size = 0.15, spread = WIDE, pull = V3(0, -44, 0) })
				drip.Rate, drip.Enabled = 22, true
				FX.sound(ground, "waterIn", 0.4, 1 + 0.1 * k)
				FX.run(left + 0.35, 0, function(_, t)
					flat(t, out(t / (left * 0.6), 1.8), ss(left, left + 0.33, t))
					if t > left then return ball.destroy() end
					local q = math.clamp((t - 0.1) / (left * 0.7), 0, 1)
					local wide = 0.15 + 1.0 * out(q, 1.7)
					local at = ground + V3(0, 0.2 + 1.8 * out(q, 2) + 0.1 * math.sin(t * 7), 0)
					host.CFrame = CFrame.new(at)
					-- round, turning ever faster
					ball.show(math.floor(t / 0.07) % 4, CFrame.new(at) * CFrame.Angles(0, yaw + t * (5 + 9 * q), 0) * CFrame.Angles(0.5, 0, 0), V3(wide, wide, wide * 0.55))
				end, function() drip.Enabled = false dry() ball.destroy() end)
			end,
			go = function(k, g)
				crown(g, 0.6, 0.8)
				if k == 1 then
					FX.shake(d.at, 0.4, 0.3)
					FX.sound(d.at, "waterHit", 1, 0.8)
					FX.sound(d.at, "waterGo", 0.8, 1)
				end
			end,
		})
	end
	View.Fly.Water_Seals = View.Fly.Water_Drop
end
