-- KuraiInkJutsu 2026-12-24: EARTH, Rising Thorns: a short row of stone spikes that breaks out of the soil towards the target, one after
-- the other. Stones: vfx-models/elemental-3d/thorn.py (InkParts.Thorn), in the ground's own rock like the Earth Wall. No marks stay behind.
-- The server lets something unseen run over the ground (move "Wave"): it decides who is hit, each one once.
return function(View)
	local FX, Kit = View.FX, View.Kit
	local ss, out, V3 = FX.ss, FX.out, Vector3.new
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local AWAY = CFrame.new(0, -5000, 0)
	local THORNS = FX.Parts:FindFirstChild("Thorn")
	if not THORNS then return end
	THORNS = THORNS:GetChildren()
	local RISE, STAND, SINK = 0.13, 0.95, 0.4
	-- studs from the start, aside, how tall against the last one
	local ROW = { { 1.5, -0.5, 0.5 }, { 6, 0.55, 0.62 }, { 10.8, -0.45, 0.74 }, { 16, 0.5, 0.87 }, { 21.4, 0, 1 } }

	-- one stone: made tall and pointed, comes up along its own lean, a small overshoot, stands, sinks back the same way
	local function stone(foot, tall, wide, rock, delay)
		local p = THORNS[rng:NextInteger(1, #THORNS)]:Clone()
		p.Size = V3(wide, tall, wide)
		FX.skin(p, rock)
		p.Color = p.Color:Lerp(Color3.fromRGB(196, 184, 168), 0.2) -- it has to stand out from its own soil
		p.CFrame = AWAY
		p.Parent = FX.Home
		local whole = RISE + STAND + SINK
		FX.run(whole, delay, function(_, t)
			local e = out(t / RISE, 2.4) + 0.07 * math.sin(math.clamp((t - RISE * 0.7) / 0.16, 0, 1) * math.pi)
			local shake = t < RISE and 0.05 or 0
			p.CFrame = foot * CFrame.new(shake * math.sin(t * 150), tall * (0.42 - 1.0 * (1 - e) - 1.0 * ss(RISE + STAND, whole, t)), 0)
		end, function() p:Destroy() end)
	end

	local function thorn(at, dir, tall, delay)
		local ground, _, rock = FX.ground(at, 4)
		local base = CFrame.lookAt(ground, ground + dir)
		local lean = CFrame.Angles(-r(0.2, 0.32), 0, r(-0.1, 0.1)) -- the point looks towards the target
		stone(base * lean * CFrame.Angles(0, r(-0.5, 0.5), 0), tall * 1.25, tall * 0.42, rock, delay)
		for k = -1, 1, 2 do
			local foot = base * CFrame.new(k * tall * 0.2, 0, tall * r(0.02, 0.16)) * CFrame.Angles(-r(0.1, 0.35), 0, -k * r(0.35, 0.6))
			stone(foot * CFrame.Angles(0, r(0, 6), 0), tall * r(0.5, 0.7), tall * r(0.22, 0.28), rock, delay + 0.03)
		end
		task.delay(delay, function()
			local tone = Kit.stone[rock.Dust].Dust:Lerp(rock.Color, 0.75):Lerp(Color3.fromRGB(120, 106, 94), 0.35):Lerp(Color3.new(), 0.3) -- dark, like the soil it comes from
			local ring = FX.host(CFrame.new(ground + V3(0, 0.3, 0)), V3(tall * 0.5, 0.3, tall * 0.5), 2)
			FX.dust(ring, "rockDust", { life = { 0.45, 0.75 }, speed = { 3, 7 }, size = { tall * 0.2, tall * 0.34 }, color = tone, turn = 40, roll = 24, spread = Vector2.new(55, 55), pull = V3(0, 2, 0), z = 0.3 }):Emit(3)
			Kit.bits(CFrame.new(ground), V3(tall * 0.16, 0, tall * 0.16), rock, 6, { 2, 6 }, { 6, 13 }, { 0.12, 0.28 }, 0)
			FX.sound(ground, "earthHit", 0.3 + tall * 0.05, r(1.05, 1.25))
		end)
	end

	View.Fly.Earth_Thorns = function(d)
		local dir = (d.dir * V3(1, 0, 1)).Unit
		local side = V3(-dir.Z, 0, dir.X)
		for _, o in ROW do
			local far = o[1]
			if far > d.range + 0.5 then break end -- a house or a cliff stops the row
			thorn(d.from + dir * far + side * o[2], dir, d.height * o[3], far / d.speed)
		end
		FX.shake(d.from + dir * d.range * 0.6, 0.3, 0.3, d.range * 0.6 / d.speed)
		-- the row has its own end; nothing is left to stop
		return { stop = function() end }
	end
end
