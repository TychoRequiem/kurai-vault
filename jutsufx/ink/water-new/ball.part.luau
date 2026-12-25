	---------------------------------------------------------------- KuraiSolidWater 2026-12-25 (SmexyWaffles: "use water lash as inspiration for the style"): solid bodies of
	-- water with torn edges and Water Lash's own paint, instead of pictures that turn to the camera. Shapes: vfx-models/elemental-3d/water-new/ball.py; one unit = the radius
	-- of the ball, flight along the look of the frame. The upload turned them half round: TURN puts that right.
	local TURN = CFrame.Angles(0, math.pi, 0)
	-- several shapes of one thing, one of them on screen at a time
	local function solid(kind, count)
		local parts, now, body = {}, nil, {}
		for k = 0, count - 1 do
			local p = FX.stone(kind .. k)
			p.CFrame = CFrame.new(0, -5000, 0)
			parts[k] = { Part = p, Base = p.Size, Mid = p:GetAttribute("Mid") }
		end
		function body.show(k, cf, size, clear)
			local it = parts[k]
			if now and now ~= it then now.Part.CFrame = CFrame.new(0, -5000, 0) end
			now = it
			it.Part.Size, it.Part.Transparency = it.Base * size, clear or 0
			it.Part.CFrame = cf * CFrame.new(it.Mid * size) * TURN
		end
		function body.destroy() for _, it in parts do it.Part:Destroy() end end
		return body
	end
	local FRAME, SPIN = 0.07, 8 -- seconds per shape, turns of the body round its flight in radians a second

	---------------------------------------------------------------- the breath in: two threads of water run to the mouth and a small ball grows there
	local growing = {} -- the small balls before a mouth; one goes the moment its flight begins
	View.Charge.Water_Drop = function(d)
		local head, root = d.char:FindFirstChild("Head"), d.char:FindFirstChild("HumanoidRootPart")
		if not head or not root then return end
		local _, ground = Kit.flatOn(root.Position)
		local mouth = function() return head.Parent and (head.CFrame * CFrame.new(0, -0.15, -1.5)).Position or ground + V3(0, 4.5, 0) end
		for k = 0, 1 do
			local a0, far, low = k / 2 * TAU + r(-0.3, 0.3), r(3.2, 4.4), r(0.8, 2)
			FX.ribbon({ time = d.time * 0.95 + 0.1, delay = 0.03 * k, width = r(0.34, 0.48), color = STREAM, path = function(x)
				local m, w = mouth(), (1 - x) ^ 1.3
				local a = a0 + 3 * x
				return V3(m.X + math.cos(a) * far * w, ground.Y + low + (m.Y - ground.Y - low) * x ^ 1.6 + 0.35 * math.sin(x * 7) * w, m.Z + math.sin(a) * far * w)
			end })
		end
		local host = FX.host(CFrame.new(mouth()), Vector3.one * 0.2, d.time + 0.35)
		local body = solid("wball", 4)
		growing[host] = true
		local run
		host.Destroying:Once(function()
			growing[host] = nil
			FX.stop(run)
			body.destroy()
		end)
		FX.sound(head.Position, "waterIn", 0.45, 1.15)
		run = FX.run(d.time + 0.3, 0, function(_, t)
			local at, q = mouth(), math.min(1, t / math.max(0.1, d.time))
			local look = root.Parent and root.CFrame.LookVector or -Vector3.zAxis
			host.CFrame = CFrame.new(at)
			local wide = 0.1 + 0.8 * out(q, 1.6)
			-- still round: its tail is pushed in, it only streams once it flies
			body.show(math.floor(t / FRAME) % 4, CFrame.lookAt(at, at + look) * CFrame.Angles(0, 0, -t * 13), V3(wide, wide, wide * 0.62))
		end)
	end

	---------------------------------------------------------------- the ball
	View.Fly.Water_Drop = function(d)
		for h in growing do if (h.Position - d.from).Magnitude < 8 then h:Destroy() end end
		local life = d.range / d.speed + 1
		local R = d.size / 2
		local host = FX.host(CFrame.new(d.from), Vector3.one * R * 0.8, life + 3)
		local body = solid("wball", 4)
		local up, floor, asked = 0, nil, 0
		local function lift(pos)
			-- the drawn ball rides over the floor instead of sinking into it when it is aimed at someone's feet
			if os.clock() - asked > 0.12 then
				asked = os.clock()
				local _, ground = Kit.flatOn(pos)
				floor = ground.Y
			end
			up = math.clamp(floor + R * 1.12 - pos.Y, 0, R * 1.2)
		end
		-- drawn at once, or there is no ball for one frame between the mouth and the flight
		lift(d.from)
		body.show(0, CFrame.lookAt(d.from, d.from + d.dir) + V3(0, up, 0), V3(R * 0.42, R * 0.42, R * 0.25))
		local trail = drops(host, { life = { 0.3, 0.6 }, speed = { 1, 6 }, size = 0.17, spread = WIDE, pull = V3(0, -30, 0), shape = BALL })
		trail.Rate, trail.Enabled = 18, true
		local l = light(host, 11, 0.35)
		FX.sound(d.from, "waterGo", 0.7, 1.15)

		-- KuraiOneBall 2026-12-24: the server's hit is ahead of the drawn ball by the ping and up to one slow frame. The ball first flies on
		-- to the point of the hit and bursts there, so there is never a second ball in front of it.
		local at0, far, goal, stopped, over, met = d.from, 0, nil, false, false, false
		local moving
		local function finish(at)
			if over then return end
			over = true
			FX.stop(moving)
			trail.Enabled = false
			lift(at)
			body.destroy()
			l:Destroy()
			Debris:AddItem(host, 0.8)
			View.splash(at + V3(0, up, 0), d.size, d.dir, false, met)
		end
		moving = FX.run(life, 0, function(_, t)
			far = math.min(d.speed * t, goal or d.range)
			at0 = d.from + d.dir * far
			if goal and far >= goal then return finish(at0) end
			lift(at0)
			local at = at0 + V3(0, up, 0)
			host.CFrame = CFrame.new(at)
			local wide = R * (0.42 + 0.58 * out(t / 0.13, 2))
			body.show(math.floor(t / FRAME) % 4, CFrame.lookAt(at, at + d.dir) * CFrame.Angles(0, 0, -t * SPIN), V3(wide, wide, wide * (0.6 + 0.4 * ss(0, 0.16, t))))
		end, body.destroy)
		return { stop = function(e)
			if stopped then return end
			stopped, met = true, e.hit
			local reach = e.at and (e.at - d.from):Dot(d.dir) or far
			local ahead = reach - far
			if ahead > 0.5 and ahead < d.speed * 0.25 then
				goal = reach
			else
				-- it was drawn a little past the hit: burst where it is. Far off: go there at once
				finish(math.abs(ahead) < 4 and at0 or e.at)
			end
		end }
	end
	---------------------------------------------------------------- the splash, KuraiSplashEnd 2026-12-25 (SmexyWaffles: "the end of the move feels weird"): six moments of one sheet of water.
	-- It lands on the body, opens, gets holes, tears into strands and ends as falling drops (water-new/splash.py). It reaches as far as it hits. Nothing is left on the floor.
	-- calm: not from a ball but from a head of foam (River Jet), so without the first shape. met: it met somebody, so it opens on them and not in front of them
	local OPEN = { 0, 0.04, 0.1, 0.17, 0.25, 0.34, 0.56 } -- when each of the six shapes begins, and the end
	function View.splash(pos, size, dir, calm, met)
		local _, ground = Kit.flatOn(pos)
		local low = pos.Y - ground.Y
		local mid = pos
		if low > -3 and low < size * 0.56 then mid = V3(pos.X, ground.Y + size * 0.56, pos.Z) end
		dir = dir and dir.Magnitude > 0.1 and dir.Unit or -Vector3.zAxis
		if math.abs(dir.Y) > 0.95 then dir = (dir + V3(0.35, 0, 0)).Unit end
		local host = FX.host(CFrame.new(mid), Vector3.one * 0.3, 2)
		local body, wide, late = solid("wsplash", 6), size * 0.36, calm and OPEN[2] or 0
		local frame, last = CFrame.lookAt(mid, mid + dir), #OPEN - 2
		local function draw(t)
			t += late
			local k = last
			while t < OPEN[k + 1] do k -= 1 end
			local q = math.clamp((t - OPEN[k + 1]) / (OPEN[k + 2] - OPEN[k + 1]), 0, 1)
			-- each shape grows towards the next one, so the change does not jump; the drops of the last one fall faster and faster
			local grow = k == 0 and 1.25 - 0.12 * q or k < last and 0.95 + 0.1 * q or 1 + 0.06 * q -- the first one is as big as the ball was
			local on = met and 1.6 * ss(0, 0.05, t) or 0 -- the water runs on into the body
			body.show(k, frame + dir * on - V3(0, k == last and 1.5 * q + 4 * q * q or 0, 0), Vector3.one * wide * grow, k == last and ss(0.6, 1, q) or 0)
		end
		draw(0) -- at once: a loop started now draws only in the next frame, and for one frame there would be no water at all
		FX.run(OPEN[#OPEN] - late, 0, function(_, t) draw(t) end, body.destroy)
		local heavy = drops(host, { life = { 0.35, 0.65 }, speed = { 9, 20 }, size = 0.26, spread = WIDE, drag = 0.6, pull = V3(0, -66, 0), shape = BALL })
		heavy:Emit(calm and 7 or 12)
		if not calm then FX.flash(mid, GLOW, 13, 0.6, 0.3) end
		FX.shake(pos, calm and 0.15 or 0.3, 0.22)
		FX.sound(pos, "waterHit", 0.7, 1.15)
	end

