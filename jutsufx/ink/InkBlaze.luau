-- KuraiOldForms 2026-12-25 (SmexyWaffles: "redo all the old moves"): the older fire jutsu out of the same filmed fire as Tongue of Flame. Client only. Server: InkJutsu and InkJutsu.InkForms.
-- Tools: InkFlame (View.Flame); the dragon, the copies and the seals: InkDragon, InkBolts, InkSeals. Nothing stays on the floor.
return function(View)
	local FX, Kit, F = View.FX, View.Kit, View.Flame
	local V3, C = Vector3.new, Color3.fromRGB
	local flame, sparks, smoke, lamp, flicker, day, GOLD, DRY = F.flame, F.sparks, F.smoke, F.lamp, F.flicker, F.day, F.GOLD, F.DRY
	local function r(a, b) return a + math.random() * (b - a) end
	local UP = CFrame.Angles(math.pi / 2, 0, 0) -- in here a host's box is: across, deep, high; its flames go up
	View.Set = View.Set or {}

	-- a fire that goes on burning somewhere: one looping recording
	local function burning(host, volume, speed, reach)
		local s = Instance.new("Sound")
		s.SoundId, s.Looped, s.Volume, s.PlaybackSpeed, s.TimePosition = "rbxassetid://" .. FX.Sound.crackle, true, 0, speed or 1, F.anywhere()
		s.RollOffMinDistance, s.RollOffMaxDistance, s.RollOffMode, s.Parent = 14, reach or 140, Enum.RollOffMode.InverseTapered, host
		F.dry(s)
		s:Play()
		FX.Tween(s, 0.25, { Volume = volume })
		return s
	end
	local function off(list) for _, e in list do e.Enabled = false end end
	local function roar(at, volume, speed, hold, fade) FX.sound(at, "body", volume, speed, F.anywhere(), hold, fade, 0.05, -2) end

	---------------------------------------------------------------- fire catches in the hand and grows there
	local function palm(d, big)
		local hand = d.char:FindFirstChild("Right Arm") or d.char:FindFirstChild("RightHand")
		if not hand then return end
		local function at() return CFrame.new(hand.CFrame * V3(0, -hand.Size.Y / 2 - 0.2, 0)) * UP end
		local host = FX.host(at(), V3(0.5, 0.5, 0.3), d.time + 1)
		local on = {
			flame(host, "rlickA", { rate = 30, life = { 0.22, 0.36 }, speed = { 3, 6 }, size = { { 0, 0.2 * big }, { 0.4, 0.85 * big, 0.15 }, { 1, 0.35 * big } }, along = true, spread = 14, z = 0.7 }),
			flame(host, "rball", { tint = GOLD, rate = 12, life = { 0.24, 0.34 }, speed = { 0, 0.3 }, size = { { 0, 0.35 * big }, { 1, 0.75 * big } }, lock = true, z = 0.6 }),
			sparks(host, { rate = 22, life = { 0.25, 0.6 }, speed = { 4, 9 }, size = 0.07, spread = 35, pull = V3(0, 5, 0) }),
		}
		local l, seed = lamp(host, 13), math.random() * 99
		FX.sound(host.Position, "crackle", 7, 1.1, F.anywhere(), d.time, 0.35, d.time * 0.7, DRY)
		FX.run(d.time, 0, function(q, t)
			if not hand.Parent then return end
			host.CFrame = at()
			l.Brightness = 0.9 * day() * q * flicker(t, seed)
		end, function() off(on) l:Destroy() end)
	end
	for _, n in { "Screen", "Tide", "Mantle", "Rain", "Twins", "Seals" } do View.Charge["Fire_" .. n] = function(d) palm(d, 1) end end

	---------------------------------------------------------------- FURNACE BREATH: a steady stream from deep in the lungs, twice as far as Tongue of Flame. d: char, from, dir, range, speed, time
	View.Charge.Fire_Breath = function(d) F.gather(d, 1.25) end
	View.Fly.Fire_Breath = function(d)
		local head = d.char and d.char:FindFirstChild("Head") or F.mouthOf(d.from)
		local function mouth() return head and head.Parent and (head.CFrame * CFrame.new(0, -0.15, -0.75)).Position or d.from end
		local far = d.from + d.dir * d.range
		local host = FX.host(CFrame.lookAt(mouth(), far), V3(0.35, 0.35, 0.3), d.time + 2.2)
		local function set(share) -- how far it can go: a wall holds it back
			local k, w = d.range / 20 * share, 0.7 + 0.6 * share
			return {
				flame(host, "rlickA", { rate = 56, life = { 0.42, 0.6 }, speed = { 37 * k, 46 * k }, size = { { 0, 0.6 }, { 0.12, 1.15 * w, 0.2 }, { 0.7, 2.5 * w, 0.4 }, { 1, 2.9 * w, 0.5 } }, along = true, spread = 6, drag = 1.3, pull = V3(0, 6, 0), z = 0.4 }),
				flame(host, "rlickB", { rate = 56, life = { 0.4, 0.58 }, speed = { 34 * k, 45 * k }, size = { { 0, 0.6 }, { 0.12, 1.1 * w, 0.2 }, { 0.7, 2.4 * w, 0.4 }, { 1, 2.7 * w, 0.5 } }, along = true, spread = 7, drag = 1.3, pull = V3(0, 6, 0), z = 0.5 }),
				flame(host, "rball", { tint = GOLD, rate = 30, life = { 0.5, 0.68 }, speed = { 30 * k, 42 * k }, size = { { 0, 0.4 }, { 0.15, 1.2 * w, 0.2 }, { 1, 2.9 * w, 0.5 } }, spread = 5, drag = 1.3, pull = V3(0, 8, 0) }),
				flame(host, "rember", { rate = 10, life = { 0.45, 0.65 }, speed = { 26 * k, 38 * k }, size = { { 0, 0.6 }, { 1, 3.2 * w } }, spread = 6, drag = 1.5, pull = V3(0, 7, 0), glow = 0.5, bright = 1.5, z = 1 }),
				sparks(host, { rate = 70, life = { 0.4, 1 }, speed = { 20 * k, 44 * k }, size = 0.09, spread = 11, pull = V3(0, -5, 0) }),
			}
		end
		local share = math.clamp(F.free(mouth(), far - mouth()) / d.range, 0.12, 1)
		local on = set(share)
		local lamps = {}
		for i = 1, 3 do lamps[i] = lamp(FX.host(host.CFrame, Vector3.one * 0.2, d.time + 2), 22) end
		local fire = burning(host, 9, 0.9, 200)
		roar(mouth() + d.dir * 4, 2.4, 1.25, d.time, 0.7)
		FX.shake(mouth(), 0.16, d.time)
		local over, seed = false, math.random() * 99
		local function let()
			if over then return end
			over = true
			off(on)
			FX.Tween(fire, 0.7, { Volume = 0 })
			local mid = mouth() + d.dir * d.range * share * 0.5
			smoke(FX.host(CFrame.lookAt(mid, mid + d.dir), V3(2, 2, d.range * share * 0.8), 2), { life = { 0.8, 1.3 }, speed = { 1, 3 }, size = { { 0, 1.6 }, { 1, 3.6, 0.6 } } }):Emit(8)
		end
		FX.run(d.time + 0.7, 0, function(_, t)
			local m = mouth()
			if not over then
				host.CFrame = CFrame.lookAt(m, far)
				if t >= d.time then let() end
			end
			local much = math.min(1, t / 0.12) * (1 - FX.ss(d.time, d.time + 0.6, t))
			for i, l in lamps do
				l.Parent.CFrame = CFrame.new(m:Lerp(far, math.min(share, t * 2.4) * (i - 0.5) / 3))
				l.Brightness = 1.2 * day() * much * flicker(t, seed + i * 7)
			end
		end)
		return { stop = function(e) if not e.quiet then let() end end }
	end

	---------------------------------------------------------------- FLAME SCREEN: a wall of fire. It runs out from the middle to both sides and stands. d: at (CFrame), width, height, time, age
	View.Set.Fire_Screen = function(d)
		local age = d.age or 0
		local left, half = d.time - age, d.width / 2
		local base = d.at
		local host = FX.host(base * UP, V3(2, 1.6, 0.6), left + 3)
		local h = d.height / 15
		local on = {
			flame(host, "rlickA", { rate = 0, life = { 0.55, 0.85 }, speed = { 13 * h, 20 * h }, size = { { 0, 1.2 }, { 0.3, 3.3, 0.5 }, { 0.75, 3, 0.6 }, { 1, 1.2 } }, along = true, spread = 5, z = 0.3 }),
			flame(host, "rlickB", { rate = 0, life = { 0.5, 0.8 }, speed = { 12 * h, 19 * h }, size = { { 0, 1.2 }, { 0.3, 3.1, 0.5 }, { 0.75, 2.8, 0.6 }, { 1, 1.1 } }, along = true, spread = 5, z = 0.5 }),
			-- the glowing foot of it, so there is no gap to look through
			flame(host, "rball", { tint = GOLD, rate = 0, life = { 0.4, 0.6 }, speed = { 3, 7 }, size = { { 0, 1.3 }, { 0.5, 2.6, 0.4 }, { 1, 2 } }, spread = 8, z = 0 }),
			flame(host, "rember", { rate = 0, life = { 0.7, 1.1 }, speed = { 9, 15 }, size = { { 0, 1 }, { 1, 3.2 } }, spread = 8, glow = 0.5, bright = 1.5, z = 1 }),
			sparks(host, { rate = 0, life = { 0.8, 1.6 }, speed = { 9, 20 }, size = 0.09, spread = 14, pull = V3(0, 3, 0) }),
		}
		local RATE = { 44, 44, 28, 6, 26 }
		local lamps = {}
		for i = -1, 1 do table.insert(lamps, lamp(FX.host(base * CFrame.new(i * half * 0.66, 4, 0), Vector3.one * 0.2, left + 2), 26)) end
		local fire = burning(host, 9, 0.85, 180)
		if age < 0.5 then
			roar(base.Position, 2.2, 1.2, 0.35, 0.8)
			FX.shake(base.Position, 0.3, 0.35)
		end
		local ending, clock, weak, seed = nil, 0, 1, math.random() * 99
		local run = FX.run(left + 1, 0, function(_, t)
			clock = t
			local open = age > 1 and 1 or FX.out(t / 0.4, 2)
			host.Size = V3(math.max(d.width * open - 2, 1), 1.6, 0.6)
			weak += (1 - weak) * 0.04
			local much = open * (ending and 0 or 1) * weak
			for i, e in on do e.Rate, e.Enabled = RATE[i] * d.width / 24 * much, much > 0.02 end
			local shine = ending and 1 - FX.ss(ending, ending + 0.6, t) or math.min(1, t / 0.2)
			for i, l in lamps do l.Brightness = 1.3 * day() * shine * flicker(t, seed + i * 5) end
		end)
		return {
			-- a jutsu ends in it: the fire tears open for a moment
			poke = function(e)
				weak = 0.35
				View.realBurst(e.at, base.LookVector, 1.5, false)
			end,
			stop = function()
				if ending then return end
				ending = clock
				FX.Tween(fire, 0.6, { Volume = 0 })
				smoke(FX.host(base * CFrame.new(0, 4, 0) * UP, V3(d.width * 0.8, 1, 4), 2.4), { life = { 1, 1.6 }, speed = { 1, 3 }, size = { { 0, 2 }, { 1, 4.4, 0.6 } } }):Emit(9)
				task.delay(0.8, function() FX.stop(run) end)
			end,
		}
	end

	---------------------------------------------------------------- BONFIRE SPHERE: the Fireball, grown; it gathers at the mouth and bursts wide
	View.Charge.Fire_Bonfire = View.Charge.Fire_Ember and function(d)
		F.gather(d, 1.6)
	end
	View.Fly.Fire_Bonfire = function(d)
		local life = d.range / d.speed + 1
		local ball = View.Fly.Fire_Ember(d) -- the approved ball itself, as big as it hits
		-- flames that it loses on the way, over the ground under it
		local host = FX.host(CFrame.lookAt(d.from, d.from - d.dir), V3(0.6, 0.6, 0.4) * d.size, life + 2)
		local s = d.size / 4.2
		local on = {
			flame(host, "rlickA", { rate = 34, life = { 0.3, 0.55 }, speed = { 2, 8 }, size = { { 0, 0.9 * s }, { 0.35, 1.5 * s, 0.3 }, { 1, 0.5 * s } }, along = true, spread = 24, pull = V3(0, 7, 0), z = 0.2 }),
			flame(host, "rember", { rate = 10, life = { 0.5, 0.8 }, speed = { 1, 5 }, size = { { 0, 0.8 * s }, { 1, 2 * s } }, spread = 30, glow = 0.5, bright = 1.5, z = 1 }),
			sparks(host, { rate = 44, life = { 0.5, 1.1 }, speed = { 4, 16 }, size = 0.1, spread = 40 }),
		}
		local l, seed, over = lamp(host, 30), math.random() * 99, false
		local fire = burning(host, 9, 0.8, 200)
		roar(d.from, 1.8, 0.95, 0.3, 0.8)
		local run = FX.run(life, 0, function(_, t)
			local at = d.from + d.dir * math.min(d.speed * t, d.range)
			host.CFrame = CFrame.lookAt(at, at - d.dir)
			l.Brightness = 1.3 * day() * flicker(t, seed)
		end)
		return { stop = function(e)
			if over then return end
			over = true
			ball.stop(e)
			FX.stop(run)
			off(on)
			l:Destroy()
			FX.Tween(fire, 0.2, { Volume = 0 })
			local at = e.at or host.Position
			local spent = not e.hit and (e.quiet or (at - d.from).Magnitude > d.range - 3)
			View.realBurst(at, d.dir, spent and 1.5 or 2.6, spent)
			if not spent then
				FX.shake(at, 0.6, 0.4)
				roar(at, 2.4, 0.8, 0.3, 1)
			end
		end }
	end

	---------------------------------------------------------------- CINDER TIDE: a low wave of fire that rolls over the ground. d: from, dir, speed, range, width, height
	View.Fly.Fire_Tide = function(d)
		local life, wide, h = d.range / d.speed + 1, d.width, d.height / 5
		local along = CFrame.lookAt(Vector3.zero, d.dir)
		-- its flames stand up and lean the way it goes
		local host = FX.host(CFrame.new(d.from) * along * CFrame.Angles(math.rad(58), 0, 0), V3(wide, 1.6, 0.6), life + 2.5)
		local on = {
			flame(host, "rlickA", { rate = 74, life = { 0.3, 0.52 }, speed = { 8, 15 }, size = { { 0, 0.8 }, { 0.35, 2.3 * h, 0.4 }, { 1, 0.9 } }, along = true, spread = 10, pull = V3(0, 9, 0), z = 0.5 }),
			flame(host, "rlickB", { rate = 74, life = { 0.3, 0.5 }, speed = { 7, 14 }, size = { { 0, 0.8 }, { 0.35, 2.1 * h, 0.4 }, { 1, 0.8 } }, along = true, spread = 10, pull = V3(0, 9, 0), z = 0.7 }),
			flame(host, "rball", { tint = GOLD, rate = 60, life = { 0.3, 0.46 }, speed = { 4, 9 }, size = { { 0, 0.9 }, { 0.5, 2 * h, 0.4 }, { 1, 1.6 } }, spread = 12, z = 0.2 }),
			flame(host, "rember", { rate = 14, life = { 0.5, 0.9 }, speed = { 4, 9 }, size = { { 0, 0.8 }, { 1, 2.6 } }, spread = 20, glow = 0.5, bright = 1.5, z = 1 }),
			sparks(host, { rate = 60, life = { 0.5, 1.1 }, speed = { 8, 24 }, size = 0.09, spread = 30, pull = V3(0, -10, 0) }),
		}
		local lamps = { lamp(FX.host(host.CFrame, Vector3.one * 0.2, life + 2), 24), lamp(FX.host(host.CFrame, Vector3.one * 0.2, life + 2), 24) }
		local fire, seed = burning(host, 10, 0.9, 190), math.random() * 99
		roar(d.from, 2.2, 1.1, 0.4, 0.9)
		FX.shake(d.from, 0.3, 0.4)
		return Kit.flight(d, life, function(at, t)
			local ground = FX.ground(at, 5)
			local cf = CFrame.new(ground + V3(0, 0.3, 0)) * along
			host.CFrame = cf * CFrame.Angles(math.rad(58), 0, 0)
			host.Size = V3(wide * math.min(1, 0.35 + t * 3.5), 1.6, 0.6)
			for i, l in lamps do
				l.Parent.CFrame = cf * CFrame.new((i * 2 - 3) * wide * 0.27, 2.4, 0)
				l.Brightness = 1.2 * day() * math.min(1, t / 0.1) * flicker(t, seed + i * 5)
			end
		end, function(at)
			off(on)
			FX.Tween(fire, 0.5, { Volume = 0 })
			for _, l in lamps do FX.Tween(l, 0.5, { Brightness = 0 }) end
			-- it falls over itself and burns out
			local ground = FX.ground(at, 5)
			local last = FX.host(CFrame.new(ground + V3(0, 0.5, 0)) * along * CFrame.Angles(math.rad(40), 0, 0), V3(wide, 1.4, 0.6), 2.4)
			flame(last, "rlickA", { life = { 0.4, 0.7 }, speed = { 10, 20 }, size = { { 0, 1 }, { 0.4, 2.6 * h, 0.4 }, { 1, 1 } }, along = true, spread = 14, drag = 2, pull = V3(0, 8, 0), z = 0.6 }):Emit(14)
			flame(last, "rball", { tint = GOLD, life = { 0.5, 0.75 }, speed = { 4, 12 }, size = { { 0, 1 }, { 0.4, 2.2 * h, 0.4 }, { 1, 2.6 } }, spread = 25, drag = 2, pull = V3(0, 6, 0), z = 0.4 }):Emit(9)
			task.delay(0.3, function() if last.Parent then smoke(last, { life = { 0.9, 1.4 }, speed = { 1, 3 }, size = { { 0, 1.6 }, { 1, 3.4, 0.5 } } }):Emit(7) end end)
			roar(at, 1.6, 1, 0.2, 0.8)
		end)
	end
	View.Hit.Fire_Tide = function(d) View.realBurst(d.at, d.dir, 1.1, false) end

	---------------------------------------------------------------- flames all over a body, as long as draw is called. big: 1 = Burning Mantle itself
	local function coat(char, time, big)
		local root = char:FindFirstChild("HumanoidRootPart")
		if not root then return nil end
		local host = FX.host(CFrame.new(root.Position) * UP, V3(2.3, 1.3, 4.2), time + 1.5)
		local RATE = { 30, 38, 12, 5, 16 }
		local on = {
			flame(host, "rlickA", { rate = 1, life = { 0.36, 0.6 }, speed = { 3, 6.5 }, size = { { 0, 0.4 }, { 0.35, 1.35, 0.3 }, { 1, 0.5 } }, along = true, spread = 9, z = 1 }),
			flame(host, "rlickB", { rate = 1, life = { 0.3, 0.5 }, speed = { 3, 6 }, size = { { 0, 0.5 }, { 0.35, 1.4, 0.3 }, { 1, 0.5 } }, along = true, spread = 9, z = 1.2, lock = true }),
			-- a deep glow behind him, like a coat
			flame(host, "rball", { tint = GOLD, rate = 1, life = { 0.3, 0.5 }, speed = { 1, 3 }, size = { { 0, 0.7 }, { 0.5, 1.5, 0.3 }, { 1, 1.2 } }, spread = 12, z = -1.4 }),
			flame(host, "rember", { rate = 1, life = { 0.6, 1 }, speed = { 3, 7 }, size = { { 0, 0.5 }, { 1, 1.9 } }, spread = 18, glow = 0.5, bright = 1.5, z = 1.4 }),
			sparks(host, { rate = 1, life = { 0.5, 1.1 }, speed = { 4, 10 }, size = 0.075, spread = 24, pull = V3(0, 4, 0) }),
		}
		local l, seed = lamp(host, 16), math.random() * 99
		return {
			host = host, root = root,
			draw = function(t, much)
				host.CFrame = CFrame.new(root.Position) * UP
				for i, e in on do e.Rate, e.Enabled = RATE[i] * big * much, much > 0.02 end
				l.Brightness = 1.1 * day() * much * big * flicker(t, seed)
			end,
			stop = function() off(on) FX.Tween(l, 0.3, { Brightness = 0 }) end,
		}
	end

	---------------------------------------------------------------- BURNING MANTLE
	View.Set.Fire_Mantle = function(d)
		if not d.char then return end
		local age = d.age or 0
		local left = d.time - age
		local skin = coat(d.char, left + 1, 1)
		if not skin then return end
		local fire = burning(skin.host, 8, 1, 130)
		if age < 0.5 then
			local at = skin.root.Position
			View.realBurst(at - V3(0, 1, 0), V3(0, 1, 0), 1.7, false)
			roar(at, 1.6, 1.2, 0.2, 0.7)
		end
		local ending, clock = nil, 0
		local run = FX.run(left + 1.5, 0, function(_, t)
			clock = t
			if not skin.root.Parent then return end
			skin.draw(t, FX.ss(0, 0.25, t) * (ending and 1 - FX.ss(ending, ending + 0.4, t) or 1) * (not ending and t > left - 1.2 and 0.6 or 1))
		end, function() skin.stop() end)
		return {
			-- it reaches out for whoever stands too close
			poke = function(e)
				if not skin.root.Parent or not e.at then return end
				local from = skin.root.Position
				local arm = FX.host(CFrame.lookAt(from, e.at), V3(1, 1.6, 0.4), 1.4)
				local far = (e.at - from).Magnitude
				flame(arm, "rlickA", { life = { 0.28, 0.42 }, speed = { far * 2.6, far * 3.6 }, size = { { 0, 0.5 }, { 0.4, 1.4, 0.2 }, { 1, 0.8 } }, along = true, spread = 9, z = 1.3 }):Emit(9)
				task.delay(0.12, function() View.realBurst(e.at, (e.at - from).Unit, 1, false) end)
			end,
			stop = function()
				if ending then return end
				ending = clock
				FX.Tween(fire, 0.4, { Volume = 0 })
				task.delay(0.5, function()
					if skin.host.Parent then smoke(skin.host, { life = { 0.8, 1.2 }, speed = { 1, 2.5 }, size = { { 0, 1 }, { 1, 2.2, 0.4 } } }):Emit(4) end
					FX.stop(run)
				end)
			end,
		}
	end

	---------------------------------------------------------------- RAIN OF CINDERS: burning lumps come down and go on burning where they land. d: at, wait, radius, stay
	View.Strike.Fire_Rain = function(d)
		local lie, ground = Kit.flatOn(d.at)
		local slant = V3(r(-9, 9), 46, r(-9, 9))
		local way = -slant.Unit
		local host = FX.host(CFrame.lookAt(ground + slant, ground + slant * 2), V3(0.9, 0.9, 0.6), d.wait + 1.2)
		local on = {
			flame(host, "rball", { tint = GOLD, rate = 20, life = { 0.2, 0.28 }, speed = { 0, 0.5 }, size = { { 0, 1.1 }, { 1, 1.6, 0.2 } }, lock = true, z = 0.6 }),
			flame(host, "rlickA", { rate = 130, life = { 0.14, 0.27 }, speed = { 2, 9 }, size = { { 0, 1.7 }, { 0.4, 1.9, 0.3 }, { 1, 0.5 } }, along = true, spread = 7, z = 0.4 }),
			sparks(host, { rate = 30, life = { 0.3, 0.8 }, speed = { 4, 14 }, size = 0.09, spread = 24 }),
		}
		local l, seed, dead = lamp(host, 22), math.random() * 99, false
		FX.run(d.wait, 0, function(q, t)
			local at = ground + slant * (1 - q)
			host.CFrame = CFrame.lookAt(at, at - way)
			l.Brightness = (0.4 + 0.9 * q) * day() * flicker(t, seed)
		end, function()
			off(on)
			l:Destroy()
			if dead then return end
			View.realBurst(ground + V3(0, 1.2, 0), V3(0, 1, 0), 1.7, false)
			if not d.stay then return end
			-- what goes on burning, no wider than where it burns you
			local tilt = CFrame.fromMatrix(ground, lie.RightVector, lie.UpVector)
			local bed = FX.host(tilt * CFrame.new(0, 0.9, 0) * UP, V3(d.radius * 1.25, d.radius * 1.25, 0.3), d.stay + 1.5)
			local low = {
				flame(bed, "rlickA", { rate = 17, life = { 0.5, 0.8 }, speed = { 1.5, 3.5 }, size = { { 0, 0.9 }, { 0.3, 2, 0.4 }, { 1, 1 } }, along = true, spread = 8, z = 0.3 }),
				flame(bed, "rlickB", { rate = 17, life = { 0.5, 0.8 }, speed = { 1.5, 3 }, size = { { 0, 0.9 }, { 0.3, 1.8, 0.4 }, { 1, 0.9 } }, along = true, spread = 8, z = 0.4 }),
				sparks(bed, { rate = 6, life = { 0.6, 1.2 }, speed = { 3, 8 }, size = 0.07, spread = 20, pull = V3(0, 3, 0) }),
			}
			local glow = lamp(bed, 14)
			local fire = burning(bed, 3, 1.1, 80)
			FX.run(d.stay, 0, function(q, t)
				local much = 1 - 0.65 * FX.ss(0.55, 1, q)
				low[1].Rate, low[2].Rate = 17 * much, 17 * much
				glow.Brightness = 0.7 * day() * much * flicker(t, seed)
			end, function()
				off(low)
				FX.Tween(glow, 0.4, { Brightness = 0 })
				FX.Tween(fire, 0.4, { Volume = 0 })
			end)
		end)
		return { stop = function() dead = true off(on) end }
	end

	---------------------------------------------------------------- KILN DRAGON: scales like glowing clay, burning along its whole back
	View.Charge.Fire_Dragon = function(d) F.gather(d, 1.5) palm(d, 1.4) end
	View.Fly.Fire_Dragon = function(d)
		local mane, glow, fire = {}, nil, nil
		local seed = math.random() * 99
		return View.dragon(d, {
			scale = 1.15, pieces = 15,
			dress = function(p, name)
				p.CastShadow = false
				if name == "eyes" then
					p.Material, p.Color = Enum.Material.Neon, C(255, 244, 200)
				else
					p.Material, p.Color = Enum.Material.SmoothPlastic, C(58, 24, 16)
				end
			end,
			born = function(me)
				local lit = Instance.new("Highlight")
				lit.FillColor, lit.FillTransparency, lit.OutlineColor, lit.OutlineTransparency, lit.DepthMode = C(255, 120, 24), 0.9, C(255, 176, 80), 0.35, Enum.HighlightDepthMode.Occluded
				lit.Parent = me.model
				local time = d.range / d.speed + 6
				for i = 1, 8 do
					local host = FX.host(CFrame.new(d.from), V3(1.5, 1.3, 1.2), time)
					local on = {
						flame(host, "rlickA", { rate = 0, life = { 0.26, 0.5 }, speed = { 3, 9 }, size = { { 0, 0.9 }, { 0.35, 2, 0.4 }, { 1, 0.6 } }, along = true, spread = 12, pull = V3(0, 8, 0), z = 1.3 }),
						flame(host, "rlickB", { rate = 0, life = { 0.22, 0.36 }, speed = { 2, 5 }, size = { { 0, 0.9 }, { 0.35, 1.8, 0.4 }, { 1, 0.7 } }, along = true, spread = 12, z = 1.5, lock = true }),
						sparks(host, { rate = 0, life = { 0.5, 1.2 }, speed = { 4, 14 }, size = 0.1, spread = 50, pull = V3(0, -4, 0) }),
					}
					mane[i] = { host = host, on = on }
				end
				glow = lamp(FX.host(CFrame.new(d.from), Vector3.one * 0.2, time), 34)
				fire = burning(glow.Parent, 11, 0.8, 240)
				View.realBurst(d.from, d.dir, 1.8, false)
				roar(d.from, 2.8, 0.75, 0.8, 1.4)
				FX.shake(d.from, 0.5, 0.4)
			end,
			each = function(me, t, dt, dead)
				glow.Parent.CFrame = CFrame.new(me.pos)
				glow.Brightness = dead and glow.Brightness * 0.92 or 1.6 * day() * flicker(t, seed)
				-- fire from everywhere on it, blown back the way it came. A piece that is not there does not burn
				for i, x in mane do
					local at = me.at((i - 0.6) / #mane * me.long * 0.95)
					local w = 1 - 0.45 * (i / #mane) ^ 2
					x.on[1].Rate, x.on[2].Rate, x.on[3].Rate = at and 44 * w or 0, at and 30 * w or 0, at and 9 or 0
					for _, e in x.on do e.Enabled = at ~= nil end
					if at then
						x.host.CFrame = at * CFrame.Angles(math.rad(128), 0, 0)
						x.host.Size = V3(1.5 * w, me.long / #mane * 0.9, 1.1 * w)
					end
				end
			end,
			burst = function(_, at, dir, hit)
				FX.Tween(fire, 0.4, { Volume = 0 })
				View.burst(at, dir, 6.4, false)
				View.realBurst(at, dir, hit and 3 or 2.2, false)
				FX.shake(at, 0.9, 0.5)
				roar(at, 3, 0.7, 0.5, 1.4)
			end,
			gone = function()
				for _, x in mane do off(x.on) task.delay(1, function() x.host:Destroy() end) end
				glow:Destroy()
			end,
		})
	end

	---------------------------------------------------------------- BLAZING TWINS
	View.Set.Fire_Twins = function(d)
		local skin, fire
		return View.copy(d, {
			dress = function(m, parts)
				for _, p in parts do p.Color = p.Color:Lerp(C(120, 34, 12), 0.45) end
				local lit = Instance.new("Highlight")
				lit.FillColor, lit.FillTransparency, lit.OutlineColor, lit.OutlineTransparency, lit.DepthMode = C(255, 84, 14), 0.72, C(255, 176, 80), 0.35, Enum.HighlightDepthMode.Occluded
				lit.Parent = m
			end,
			born = function(body)
				local at = body.root.Position
				skin = coat(body.model, d.time + 1, 1)
				fire = burning(skin.host, 5, 1.05, 110)
				View.realBurst(at, d.look, 1.2, false)
				if d.k == 1 then roar(at, 1.8, 1, 0.25, 0.8) end
			end,
			each = function(t, _) if skin then skin.draw(t, 1) end end,
			blow = function(_, goal)
				task.delay(0.08, function() View.realBurst(goal, d.look, 1, false) end)
			end,
			gone = function(body)
				if skin then skin.stop() skin = nil end
				if fire then FX.Tween(fire, 0.3, { Volume = 0 }) end
				View.realBurst(body.root.Position, V3(0, 1, 0), 1.6, false)
			end,
		})
	end

	---------------------------------------------------------------- SEAL OF FIVE FIRES
	View.Set.Fire_Seals = function(d)
		return View.seals(d, {
			color = C(255, 150, 64), glow = 3,
			born = function(_, ground, tilt, _, left)
				local bed = FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.2, 0) * UP, V3(4.6, 4.6, 0.3), left + 1.4)
				local on = {
					flame(bed, "rlickA", { rate = 0, life = { 0.35, 0.6 }, speed = { 3, 7 }, size = { { 0, 0.35 }, { 0.35, 1.2, 0.3 }, { 1, 0.4 } }, along = true, spread = 7, z = 0.4 }),
					sparks(bed, { rate = 0, life = { 0.5, 1 }, speed = { 4, 11 }, size = 0.08, spread = 16, pull = V3(0, 4, 0) }),
				}
				local l, seed = lamp(bed, 15), math.random() * 99
				FX.run(left, 0, function(q, t)
					on[1].Rate, on[2].Rate, on[1].Enabled, on[2].Enabled = 6 + 40 * q * q, 6 + 26 * q, true, true
					l.Brightness = 1.3 * q * day() * flicker(t, seed)
				end, function() off(on) l:Destroy() end)
			end,
			-- fire runs from seal to seal
			all = function(g, left)
				for k = 1, #g do
					local p, q = g[k], g[k % #g + 1]
					local line = FX.host(CFrame.lookAt(p, q), Vector3.one * 0.3, left + 1.4)
					local e = flame(line, "rlickB", { rate = 60, life = { 0.3, 0.5 }, speed = { 3, 6 }, size = { { 0, 0.3 }, { 0.35, 0.95, 0.25 }, { 1, 0.3 } }, along = true, spread = 7, z = 0.5 })
					e.Enabled = false
					FX.run(left * 0.6, left * 0.4, function(x)
						local to = p:Lerp(q, math.max(FX.ss(0, 0.5, x), 0.03))
						e.Enabled = true
						line.Size = V3(0.4, (to - p).Magnitude, 0.3)
						line.CFrame = CFrame.lookAt((p + to) / 2 + V3(0, 0.2, 0), to + V3(0, 0.2, 0)) * UP
					end, function() e.Enabled = false end)
				end
				FX.sound(d.at, "crackle", 9, 1, F.anywhere(), left, 0.5, left * 0.5, DRY)
			end,
			go = function(k, g)
				View.realBurst(g + V3(0, 1.8, 0), V3(0, 1, 0), 1.3, false)
				if k == 1 then roar(d.at, 2.4, 0.9, 0.25, 0.9) FX.shake(d.at, 0.45, 0.3) end
			end,
		})
	end
	View.Fly.Fire_Seals = View.Fly.Fire_Sparks
end
