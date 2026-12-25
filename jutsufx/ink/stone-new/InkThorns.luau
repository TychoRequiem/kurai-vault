-- KuraiRealStone 2026-12-25 (SmexyWaffles: extremely realistic): EARTH, Rising Thorns: blades of split rock break out of the soil towards the target, one after the other, each out of a crag
-- that it pushes up, with dirt and rubble. Stones and tools: InkRock (View.Stones), in the ground's own colour. No marks stay behind.
-- The server lets something unseen run over the ground (move "Wave"): it decides who is hit, each one once.
return function(View)
	local FX, S = View.FX, View.Stones
	if not S then return end
	local ss, out, V3 = FX.ss, FX.out, Vector3.new
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local RISE, STAND, SINK = 0.13, 0.95, 0.45
	-- studs from the start, aside, how tall against the last one
	local ROW = { { 1.5, -0.5, 0.5 }, { 6, 0.55, 0.62 }, { 10.8, -0.45, 0.74 }, { 16, 0.5, 0.87 }, { 21.4, 0, 1 } }

	-- one stone: comes up along its own lean with a jerk, a small overshoot, stands, sinks back the same way. deep: how much of it stays in the ground
	local function stone(name, foot, k, tall, deep, rock, delay, soil)
		local it
		local whole = RISE + STAND + SINK
		FX.run(whole, delay, function(_, t)
			it = it or S.make(name, k, rock, soil and S.tone(rock, true) or nil)
			local e = out(t / RISE, 2.4) + 0.06 * math.sin(math.clamp((t - RISE * 0.7) / 0.16, 0, 1) * math.pi)
			local shake = t < RISE * 1.4 and 0.06 or 0
			it.put(foot * CFrame.new(r(-shake, shake), tall * (-deep - 1.05 * (1 - e) - 1.05 * ss(RISE + STAND, whole, t)), r(-shake, shake)))
		end, function() if it then it.p:Destroy() end end)
	end

	local function thorn(at, dir, tall, delay)
		local ground, _, rock = FX.ground(at, 4)
		local base = CFrame.lookAt(ground, ground + dir)
		local lean = CFrame.Angles(-r(0.2, 0.34), 0, r(-0.12, 0.12)) -- the point looks towards the target
		local n = rng:NextInteger(0, 2)
		local h = tall * 1.22
		stone("sthorn" .. n, base * lean * CFrame.Angles(0, r(0, 6), 0), V3(h * 0.82, h, h * 0.82), h, 0.1, rock, delay)
		for k = -1, 1, 2 do
			local foot = base * CFrame.new(k * tall * 0.2, 0, tall * r(0.02, 0.16)) * CFrame.Angles(-r(0.1, 0.4), 0, -k * r(0.35, 0.65))
			local s = tall * r(0.5, 0.74)
			stone("sthorn" .. (n + (k > 0 and 1 or 2)) % 3, foot * CFrame.Angles(0, r(0, 6), 0), V3(s * 0.9, s, s * 0.9), s, 0.12, rock, delay + 0.03)
		end
		-- the crag it breaks out of, half in the ground
		local c = tall * r(0.62, 0.78)
		stone("scrag", base * CFrame.new(0, 0, tall * 0.08) * CFrame.Angles(0, r(0, 6), 0), V3(c, c * 0.7, c), c * 0.45, 0.08, rock, delay, true)
		stone("scrag", base * CFrame.new(-tall * 0.12, 0, -tall * 0.2) * CFrame.Angles(0.3, r(0, 6), 0.2), V3(c, c * 0.6, c) * 0.7, c * 0.3, 0.1, rock, delay + 0.02, true)
		task.delay(delay, function()
			local ring = FX.host(CFrame.new(ground + V3(0, 0.3, 0)), V3(tall * 0.55, 0.3, tall * 0.55), 2.4)
			S.dust(ring, rock, { life = { 0.55, 1 }, speed = { 4, 10 }, size = { tall * 0.18, tall * 0.33 }, spread = Vector2.new(60, 60), shape = Enum.ParticleEmitterShape.Disc, clear = 0.12, z = 0.3 }):Emit(5)
			S.grit(ring, rock, { life = { 0.5, 0.9 }, speed = { 9, 15 + tall * 2 }, size = 0.18, spread = Vector2.new(34, 34), shape = Enum.ParticleEmitterShape.Box }):Emit(12)
			S.chips(ground, rock, 3, { 0.05 * tall, 0.11 * tall }, { 3, 7 }, { 9, 17 })
			FX.sound(ground, "stoneBreak" .. rng:NextInteger(1, 3), 0.7 + tall * 0.2, r(0.8, 1), nil, nil, nil, nil, 4)
			FX.sound(ground, "earthHit", 0.25 + tall * 0.05, r(1, 1.2))
		end)
		return ground
	end

	View.Fly.Earth_Thorns = function(d)
		local dir = (d.dir * V3(1, 0, 1)).Unit
		local side = V3(-dir.Z, 0, dir.X)
		FX.sound(d.from + dir * 6, "stoneSlide", 1.5, 1, nil, nil, nil, nil, 5) -- the ground tears open along the row
		for _, o in ROW do
			local far = o[1]
			if far > d.range + 0.5 then break end -- a house or a cliff stops the row
			thorn(d.from + dir * far + side * o[2], dir, d.height * o[3], far / d.speed)
		end
		FX.shake(d.from + dir * d.range * 0.6, 0.35, 0.35, d.range * 0.6 / d.speed)
		FX.sound(d.from + dir * d.range * 0.6, "stoneRoll", 0.8, 1)
		-- the row has its own end; nothing is left to stop
		return { stop = function() end }
	end
end
