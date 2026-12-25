-- KuraiOldForms 2026-12-25 (SmexyWaffles: "redo all the old moves"): the ring of seals, and Seal of Five Storms. Client only. Server: Move Seals in InkJutsu.InkForms.
-- The circle is brushed: vfx-models/elemental-3d/dragon/seal.py. One picture for all elements, in the colour of each.
return function(View)
	local FX, Kit, B = View.FX, View.Kit, View.Bolt
	local V3, C = Vector3.new, Color3.fromRGB
	FX.Sheet.seal = "rbxassetid://111440977176994"
	local function tiltOf(up) return up.Y < 0.9998 and up.Y > 0.3 and CFrame.fromAxisAngle(Vector3.yAxis:Cross(up).Unit, math.acos(up.Y)) or CFrame.identity end

	-- one circle flat on the ground: it is written in, turns slowly, flares up at the end and is gone. o: color, glow (light of its own), clear, spin (degrees a second)
	local function circle(at, wide, time, o)
		local lie, ground = Kit.flatOn(at)
		local tilt = tiltOf(lie.UpVector)
		local host = FX.host(CFrame.new(ground) * tilt, V3(wide, 0.05, wide), time + 1)
		local pic = Instance.new("Decal")
		pic.Texture, pic.Face, pic.Color3, pic.Transparency, pic.Parent = FX.Sheet.seal, Enum.NormalId.Top, o.color, 1, host
		pcall(function() pic.EmissiveStrength = o.glow or 0 end)
		local first, clear = math.random() * 6.283, o.clear or 0
		FX.run(time, 0, function(q, t)
			local size = wide * (0.7 + 0.34 * FX.ss(0, 0.16, q) - 0.04 * FX.ss(0.16, 0.26, q) + 0.22 * FX.ss(0.84, 1, q))
			host.Size = V3(size, 0.05, size)
			host.CFrame = CFrame.new(ground) * tilt * CFrame.new(0, o.high or 0.06, 0) * CFrame.Angles(0, first + math.rad(o.spin or 40) * t * (1 + 2 * q * q), 0)
			pic.Transparency = 1 - (1 - clear) * FX.ss(0, 0.14, q) * (1 - FX.ss(0.86, 1, q))
		end, function() host:Destroy() end)
		return ground, tilt, host
	end
	-- d: at, spots, wait, age. o: circle's o, wide, each spot: born(k, ground, tilt, host), go(k, ground)
	function View.seals(d, o)
		local left = d.wait - (d.age or 0)
		if left < 0.1 then return { stop = function() end } end
		local grounds, over = {}, false
		circle(d.at, 15, left + 0.3, { color = o.color, glow = o.glow, clear = 0.4, spin = -25, high = 0.03 })
		for k, at in d.spots do
			local ground, tilt, host = circle(at, o.wide or 7.5, left + 0.25, { color = o.color, glow = o.glow, spin = 70 })
			grounds[k] = ground
			if o.born then o.born(k, ground, tilt, host, left) end
		end
		if o.all then o.all(grounds, left) end
		return { stop = function(e)
			if over then return end
			over = true
			if e.hit then for k, g in grounds do o.go(k, g) end end
		end }
	end

	---------------------------------------------------------------- SEAL OF FIVE STORMS
	View.Charge.Lightning_Seals = View.Charge.Lightning_Fork
	View.Set.Lightning_Seals = function(d)
		return View.seals(d, {
			color = C(112, 172, 255), glow = 3,
			born = function(_, ground, tilt, host, left)
				local up = FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.7, 0), V3(5, 0.2, 5), left + 0.6)
				local tuft = B.knots(up, 2.6, 0)
				tuft.LockedToPart, tuft.Shape, tuft.ShapeStyle, tuft.Enabled = false, Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume, true
				local l = B.light(up, 14, 0)
				l.Color = B.AIR
				FX.run(left, 0, function(q)
					tuft.Rate = 4 + 34 * q * q
					l.Brightness = 2.2 * q * (0.7 + 0.4 * math.noise(q * 40, 2))
				end, function() tuft.Enabled = false l:Destroy() end)
				FX.sound(ground, "boltSnap", 0.9, 1.2, 0, 0.05, 0.1, nil, 2)
			end,
			-- from seal to seal: the ring closes
			all = function(g, left)
				local n = #g
				for k = 1, n do
					local bolt = B.living(FX.host(CFrame.new(g[k]), Vector3.one * 0.2, left + 1), 3.6, 0.6)
					local p, q = g[k] + V3(0, 0.6, 0), g[k % n + 1] + V3(0, 0.6, 0)
					FX.run(left * 0.55, left * 0.45, function(x, t) bolt.draw(p, p:Lerp(q, math.max(FX.ss(0, 0.4, x), 0.03)), t, 0.15) end, function() bolt.melt(0.25, function() return p, q end) end)
				end
				FX.sound(d.at, "boltCoil", 1.4, 0.8, 0.13, left, 0.4, left * 0.7)
				FX.crackle(d.at, left, 0.3, 2)
			end,
			go = function(k, g)
				B.land(g + V3(0, 1.6, 0), { star = 5.5, life = 0.2, sparks = 8, speed = 30, hops = { { 0.1, 0.06, 3.4 } } })
				FX.flash(g + V3(0, 2, 0), B.AIR, 20, 2.8, 0.2)
				if k == 1 then
					FX.shake(d.at, 0.5, 0.3)
					FX.sound(d.at, "boltCrack", 1.1, 0.8, 0.03, 0.07, 0.18, nil, 4)
					FX.sound(d.at, "boltThunder", 1.8, 0.6, 0.574, 0.4, 1.4, nil, 9)
				end
			end,
		})
	end
	View.Fly.Lightning_Seals = View.Fly.Lightning_Needle
end
