	---------------------------------------------------------------- WELLSPRING, KuraiSolidSpring 2026-12-25 (style of Water Lash, like the ball): a swirling pool spreads as far as it hits, heaves,
	-- and one twisting column shoots up out of it, throws off lumps, sinks back and falls as drops; the pool drains away. Shapes: vfx-models/elemental-3d/water-new/spring.py.
	local RISES = { 0, 0.05, 0.12, 0.24, 0.4, 0.54, 0.84 } -- when each of the six shapes begins, and the end
	local TALLER = { { 0.7, 1.2 }, { 0.9, 1.12 }, { 0.95, 1.04 }, { 1.02, 0.92 }, { 1.06, 0.72 }, { 1, 1 } } -- how each grows or sinks towards the next
	View.Strike.Water_Spring = function(d)
		local ground, W = FX.ground(d.at + V3(0, 1, 0)), d.wait
		local s, yaw = d.radius / 4.5, r(0, TAU)
		local pool = solid("wpool", 3)
		local off, offT
		local function lie(t)
			if off then offT = offT or t end
			local gone = offT and ss(offT, offT + 0.16, t) or ss(W + 0.3, W + 0.85, t)
			local q = out(math.min(1, t / W), 1.8)
			local wide = 5.05 * s * (0.25 + 0.75 * q) * (1 - 0.97 * gone) -- its rim lies at 0.89 of the shape: 4.5 studs, as far as it hits; at the end it drains into its middle
			local tall = s * (1 + 2.6 * q * q * (1 - ss(W, W + 0.2, t) * 0.6)) * (1 - 0.75 * gone)
			pool.show(math.floor(t / 0.09) % 3, CFrame.new(ground) * CFrame.Angles(0, yaw + 3 * t + 5 * t * t, 0), V3(wide, tall, wide))
		end
		lie(0)
		local moving
		moving = FX.run(W + 0.87, 0, function(_, t)
			lie(t)
			if offT and t - offT > 0.17 then FX.stop(moving) end
		end, pool.destroy)
		FX.sound(ground, "waterIn", 0.5, 0.8)
		task.delay(W - 0.04, function()
			if off then return end
			local column, last = solid("wspring", 6), #RISES - 2
			local function draw(t)
				local k = last
				while t < RISES[k + 1] do k -= 1 end
				local q = math.clamp((t - RISES[k + 1]) / (RISES[k + 2] - RISES[k + 1]), 0, 1)
				local tall = TALLER[k + 1][1] + (TALLER[k + 1][2] - TALLER[k + 1][1]) * q
				local fall = k == last and 1.5 * q + 4 * q * q or 0
				column.show(k, CFrame.new(ground - V3(0, fall, 0)) * CFrame.Angles(0, yaw + 3.2 * t, 0), V3(s, s * tall, s), k == last and ss(0.6, 1, q) or 0)
			end
			draw(0)
			FX.run(RISES[#RISES], 0, function(_, t) draw(t) end, column.destroy)
			local host = FX.host(CFrame.new(ground + V3(0, 3 * s, 0)), V3(2, 3, 2) * s, 1.6)
			drops(host, { life = { 0.5, 0.85 }, speed = { 14, 30 }, size = 0.24, spread = Vector2.new(24, 24), pull = V3(0, -62, 0) }):Emit(12)
			FX.shake(ground, 0.4, 0.28)
			FX.sound(ground, "waterHit", 0.75, 0.9)
		end)
		return { stop = function() off = true end }
	end
