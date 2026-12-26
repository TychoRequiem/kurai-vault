-- KuraiClanJutsu 2026-12-25 (SmexyWaffles): what the jutsu of the clans look like. Client only. Server: moves Tread, Mantle, Ram in InkJutsu.InkForms; who may learn them: JutsuService (Clan in JutsuBook).
-- RAI, lightning in the blood: Thunder Tread, Stormblood, Storm Ram. Tools and pictures: InkLightning and InkBolts (View.Bolt).
return function(View)
	local FX, Kit, B = View.FX, View.Kit, View.Bolt
	local V3, C = Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local key, AIR, TAU = B.key, B.AIR, math.pi * 2
	View.Set, View.Hit = View.Set or {}, View.Hit or {}
	local function tiltOf(up) return up.Y < 0.9998 and up.Y > 0.3 and CFrame.fromAxisAngle(Vector3.yAxis:Cross(up).Unit, math.acos(up.Y)) or CFrame.identity end

	-- lightning crawls over him from the ground up, before all three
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
	View.Charge.Rai_Tread = function(d) wake(d, { "Right Leg", "RightFoot" }) end
	View.Charge.Rai_Blood = function(d) wake(d) end
	View.Charge.Rai_Ram = function(d) wake(d, { "Right Arm", "RightHand" }) end

	---------------------------------------------------------------- THUNDER TREAD: one stamp; a ring of lightning runs out over the ground as far as it hits. d: at, radius
	View.Hit.Rai_Tread = function(d)
		local lie, ground, rock = Kit.flatOn(d.at)
		local tilt, R = tiltOf(lie.UpVector), d.radius
		local up = tilt.UpVector
		View.boltBurst(ground, 6, rock)
		B.creep(ground, tilt, R * 2.1, 0.5)
		-- the ring: bolts from post to post that all run outwards, and spokes that follow them
		local n, first, ring = 9, r(0, TAU), {}
		for k = 1, n do ring[k] = B.living(FX.host(CFrame.new(ground), Vector3.one * 0.2, 1.6), 4.6, 0.7) end
		local function post(k, far, t)
			local a = first + k / n * TAU
			local here = FX.ground(ground + tilt * (V3(math.cos(a), 0, math.sin(a)) * far), 4)
			return here + up * (0.5 + 0.5 * math.abs(math.sin(k * 2.4 + t * 30)))
		end
		local posts = {}
		local function set(far, t) for k = 1, n do posts[k] = post(k, far, t) end end
		FX.run(0.26, 0, function(q, t)
			set(math.max(R * FX.out(q, 1.7), 1), t)
			for k, bolt in ring do bolt.draw(posts[k], posts[k % n + 1], t + k * 0.2, 0) end
		end, function()
			set(R, 0.26)
			for k, bolt in ring do bolt.melt(0.32, function() return posts[k], posts[k % n + 1] end) end
		end)
		for k = 1, 6 do
			task.delay(0.05 + k * 0.035, function()
				local a = r(0, TAU)
				local spot = FX.ground(ground + V3(math.cos(a), 0, math.sin(a)) * R * r(0.45, 0.95), 4)
				B.land(spot + V3(0, 0.6, 0), { sparks = 4, speed = 20, hops = { { 0.02, 0.06, 3 }, { 0.14, 0.05, 2.2 } } })
			end)
		end
		FX.flash(ground + V3(0, 3, 0), AIR, 40, 3.6, 0.3)
		FX.shake(ground, 1, 0.4)
		FX.sound(ground, "earthHit", 1, 0.7, nil, nil, nil, nil, 8)
		FX.sound(ground, "boltThunder", 2, 0.5, 0.574, 0.5, 1.6, nil, 10)
	end

	---------------------------------------------------------------- STORMBLOOD: the clan's own state. Thunder Skin's arcs, and where he runs his own light stays hanging behind him
	View.Set.Rai_Blood = function(d)
		if not d.char then return end
		local age = d.age or 0
		local left = d.time - age
		local skin = B.coat(d.char, left + 1, 1)
		if not skin then return end
		local root = skin.root
		-- two streaks from his shoulders, only as long as he is fast
		local tails = {}
		for i, x in { -0.9, 0.9 } do tails[i] = { bolt = B.living(FX.host(root.CFrame, Vector3.one * 0.2, left + 2), 2.8, 0.7), side = x, at = root.Position } end
		local soles = FX.host(CFrame.new(root.Position), V3(2.6, 0.2, 2.6), left + 1.5)
		local sparks = B.knots(soles, 1.9, 0)
		sparks.LockedToPart, sparks.Shape, sparks.ShapeStyle, sparks.Enabled = false, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume, true
		local buzz = Instance.new("Sound")
		buzz.SoundId, buzz.Looped, buzz.Volume, buzz.PlaybackSpeed, buzz.TimePosition = "rbxassetid://" .. FX.Sound.boltBuzz, true, 0.6, 0.8, 0.5
		buzz.RollOffMinDistance, buzz.RollOffMaxDistance, buzz.RollOffMode, buzz.Parent = 12, 130, Enum.RollOffMode.InverseTapered, skin.host
		buzz:Play()
		if age < 0.5 then
			local _, ground, rock = Kit.flatOn(root.Position)
			View.boltBurst(ground, 5, rock)
			B.creep(ground, CFrame.identity, 11, 0.5)
			FX.flash(root.Position, AIR, 30, 3.2, 0.3)
			FX.shake(root.Position, 0.5, 0.35)
			FX.sound(root.Position, "boltThunder", 1.8, 0.6, 0.574, 0.4, 1.4, nil, 9)
		end
		local ending, clock = nil, 0
		local run = FX.run(left + 1.5, 0, function(_, t, dt)
			clock = t
			if not root.Parent then return end
			local much = FX.ss(0, 0.2, t) * (ending and 1 - FX.ss(ending, ending + 0.45, t) or 1)
			if not ending and t > left - 1.5 then much *= 0.45 + 0.55 * math.abs(math.sin(t * 8)) end
			skin.draw(t, much)
			local here = FX.ground(root.Position, 2)
			soles.CFrame = CFrame.new(here + V3(0, 0.5, 0))
			sparks.Rate = 16 * much
			for i, x in tails do
				local at = root.CFrame * V3(x.side, 0.7, 0.4)
				x.at = x.at:Lerp(at, 1 - math.exp(-dt * 6))
				local back = x.at - at
				if back.Magnitude > 8 then x.at = at + back.Unit * 8 end
				x.bolt.draw(x.at, at, t + i * 0.4, 1 - 0.92 * much * FX.ss(0.6, 2, back.Magnitude), true)
			end
		end, function()
			skin.destroy()
			soles:Destroy()
			for _, x in tails do x.bolt.draw(root.Position, root.Position + V3(0, 0.1, 0), 0, 1) end
		end)
		return {
			-- he is struck: it answers with a spray of sparks
			poke = function(e) if e.at then B.land(e.at, { star = 4, life = 0.16, sparks = 8, speed = 28, hops = { { 0.12, 0.05, 2.8 } } }) end end,
			stop = function()
				if ending then return end
				ending = clock
				FX.Tween(buzz, 0.4, { Volume = 0 })
				task.delay(0.6, function() FX.stop(run) end)
			end,
		}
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
