-- KuraiOldForms 2026-12-25 (SmexyWaffles: "redo all the old moves"): one dragon for all elements, and the Storm Dragon. Client only. Server: Move Dragon in InkJutsu.InkForms.
-- Shapes: InkParts.Dragon (vfx-models/elemental-3d/dragon/dragon.py). It comes out of his hands, swims through the air after its prey, and its whole body pours into the place where it strikes.
return function(View)
	local FX, Kit, B = View.FX, View.Kit, View.Bolt
	local V3, C = Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local SET = FX.Parts:FindFirstChild("Dragon")
	if not SET then return end
	local AWAY, STEP, HINGE = CFrame.new(0, -5000, 0), 1.9, CFrame.new(0, -0.45, 0.6)

	-- o: scale, pieces (of the body), dress(part, name), born(me), each(me, t, dt), burst(me, at, dir, hit), gone(me), lamp (Color3)
	-- me: at(s) -> CFrame of the body s studs behind the nose, or nil where there is nothing yet; model, pos, dir, long
	function View.dragon(d, o)
		local k, n = o.scale or 1.1, o.pieces or 15
		local model = Instance.new("Model")
		model.Name = "KuraiInkDragon"
		local function make(name, size)
			local src = SET[name]
			local p = src:Clone()
			p.Size = src.Size * k * (size or 1)
			p.CFrame = AWAY
			o.dress(p, name)
			p.Parent = model
			local off = CFrame.new(src:GetAttribute("Mid") * k * (size or 1))
			return { part = p, put = function(cf) p.CFrame = cf and cf * off or AWAY end }
		end
		local head, eyes, jaw, body = make("head"), make("eyes"), make("jaw"), {}
		-- a neck a little thinner than the chest, then slowly thinner to the tail
		local function girth(i) return i <= 3 and 0.84 + 0.05 * i or 1 - 0.42 * ((i - 3) / (n - 3)) ^ 1.6 end
		local back = 2.5 * k
		for i = 1, n do
			local g = girth(i)
			body[i] = { it = make("body", g), s = back }
			back += STEP * k * (g + girth(math.min(i + 1, n))) / 2
		end
		local tail = { it = make("tail", girth(n)), s = back + 2.4 * k * girth(n) }
		model.Parent = FX.Home

		-- the way the nose has gone: { place, how far along }
		local dir, pos = d.dir, d.from
		local way = { { pos - dir * 0.1, 0 }, { pos, 0.1 } }
		local gone, me = 0.1, { model = model, pos = pos, dir = dir, long = tail.s, target = d.target }
		local flow, seek, error, fix, dead = 0, #way, nil, Vector3.zero, false
		local function place(far)
			if far < 0.1 then return nil end
			local hi = #way
			while hi > 2 and way[hi - 1][2] > far do hi -= 1 end
			local a, b = way[hi - 1], way[hi]
			return a[1]:Lerp(b[1], math.clamp((far - a[2]) / math.max(b[2] - a[2], 1e-3), 0, 1))
		end
		-- it swims: the further back, the wider it swings
		local clock = 0
		local function swim(s)
			local far = gone + flow - s
			if far > gone then return nil end
			local p = place(far)
			if not p then return nil end
			local q = place(math.min(far + 0.8, gone)) or p
			local run = q - p
			run = run.Magnitude > 0.05 and run.Unit or me.dir
			local side = run:Cross(math.abs(run.Y) > 0.95 and Vector3.xAxis or Vector3.yAxis).Unit
			local wide = 0.3 + 2.4 * FX.ss(0, 14 * k, s)
			local a = clock * 6.5 - s * 0.3 / k
			return p + side * math.sin(a) * wide + side:Cross(run) * math.cos(a * 0.8) * wide * 0.55
		end
		function me.at(s)
			local p = swim(s)
			if not p then return nil end
			local q = swim(math.max(s - 0.9, 0)) or p + me.dir
			local up = swim(s + 0.9)
			local run = up and q - up or q - p
			if run.Magnitude < 0.02 then run = me.dir end
			return CFrame.lookAt(p, p + run, math.abs(run.Unit.Y) > 0.97 and Vector3.xAxis or Vector3.yAxis)
		end
		if o.born then o.born(me) end

		local run
		run = FX.run(d.range / d.speed + 4, 0, function(_, t, dt)
			clock = t
			if dead then
				-- all of it runs on into the place where it struck
				flow += d.speed * 2.1 * dt
				if flow > me.long + 4 * k then return FX.stop(run) end
			else
				local prey = me.target and me.target.Parent and me.target:FindFirstChild("HumanoidRootPart")
				if prey then
					local to = prey.Position - pos
					if to.Magnitude > 0.5 then dir = dir:Lerp(to.Unit, math.min(1, (d.homing or 0) * dt)).Unit end
				end
				local mend = fix * math.min(dt * 7, 1)
				fix -= mend
				local step = dir * d.speed * dt + mend
				pos += step
				gone += step.Magnitude
				me.pos, me.dir = pos, dir
				table.insert(way, { pos, gone })
				while #way > 3 and way[2][2] < gone - me.long - 8 * k do table.remove(way, 1) end
			end
			local shown = not dead
			local cf = shown and me.at(0)
			head.put(cf)
			eyes.put(cf)
			-- it opens its mouth as it comes near
			local prey = me.target and me.target.Parent and me.target:FindFirstChild("HumanoidRootPart")
			local near = prey and 1 - math.clamp(((prey.Position - pos).Magnitude - 6) / 22, 0, 1) or 0
			jaw.put(cf and cf * CFrame.new(HINGE.Position * k) * CFrame.Angles(-math.rad(20 + 20 * near + 6 * math.sin(t * 8)), 0, 0))
			for _, x in body do x.it.put(me.at(x.s)) end
			tail.it.put(me.at(tail.s))
			if o.each then o.each(me, t, dt, dead) end
		end, function()
			if o.gone then o.gone(me) end
			model:Destroy()
		end)
		return {
			poke = function(e)
				if dead then return end
				me.target = e.target
				local off = e.at + e.dir * d.speed * 0.04 - pos
				fix = off.Magnitude > 12 and off or off * 0.8
				dir = dir:Lerp(e.dir, 0.5).Unit
			end,
			stop = function(e)
				if dead then return end
				dead = true
				local at = e.at or pos
				if (at - pos).Magnitude > 1 and (at - pos).Magnitude < 30 then
					gone += (at - pos).Magnitude
					table.insert(way, { at, gone })
				end
				pos = at
				me.pos = at
				if o.burst then o.burst(me, at, dir, e.hit) end
			end,
		}
	end

	---------------------------------------------------------------- STORM DRAGON
	local AIR = B.AIR
	View.Charge.Lightning_Dragon = function(d)
		View.Charge.Lightning_Spark(d)
		-- a coil of lightning winds up round him
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local coil = {}
		for i = 1, 4 do coil[i] = B.living(FX.host(root.CFrame, Vector3.one * 0.2, d.time + 1), 3.2, 1.2) end
		local function turn(x, q)
			local a = x * 9 + q * 7
			local wide = 3.1 - 1.3 * x
			return root.Position + V3(math.cos(a) * wide, -2.6 + 6.4 * x, math.sin(a) * wide)
		end
		FX.run(d.time, 0, function(q, t)
			local reach = FX.ss(0, 0.8, q)
			for i, b in coil do b.draw(turn((i - 1) / 4 * reach, q), turn(math.max(i / 4 * reach, 0.02), q), t + i * 0.3, 0.1) end
		end, function()
			for i, b in coil do b.melt(0.25, function() return turn((i - 1) / 4, 1), turn(i / 4, 1) end) end
		end)
	end

	View.Fly.Lightning_Dragon = function(d)
		local ropes, tuft, lamp, hum, last = {}, nil, nil, nil, 0
		return View.dragon(d, {
			scale = 1.15, pieces = 15,
			dress = function(p, name)
				p.CastShadow = false
				if name == "eyes" then
					p.Material, p.Color = Enum.Material.Neon, C(255, 255, 255)
				else
					p.Material, p.Color, p.Transparency = Enum.Material.SmoothPlastic, C(46, 92, 214), 0.12
				end
			end,
			born = function(me)
				local lit = Instance.new("Highlight")
				lit.FillColor, lit.FillTransparency, lit.OutlineColor, lit.OutlineTransparency, lit.DepthMode = C(80, 150, 255), 0.86, C(196, 224, 255), 0.1, Enum.HighlightDepthMode.Occluded
				lit.Parent = me.model
				-- bolts that run along its back, from one bend to the next
				for i = 1, 7 do ropes[i] = B.living(FX.host(CFrame.new(d.from), Vector3.one * 0.2, d.range / d.speed + 5), 7, 3) end
				local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, d.range / d.speed + 5)
				tuft = B.knots(host, 5.5, 0)
				tuft.LockedToPart, tuft.Rotation, tuft.ZOffset = false, NumberRange.new(-180, 180), 3
				lamp = B.light(host, 30, 2.4)
				lamp.Color = AIR
				hum = Instance.new("Sound")
				hum.SoundId, hum.Looped, hum.Volume, hum.PlaybackSpeed, hum.TimePosition = "rbxassetid://" .. FX.Sound.boltBuzz, true, 1.6, 0.6, 0.5
				hum.RollOffMinDistance, hum.RollOffMaxDistance, hum.RollOffMode, hum.Parent = 22, 260, Enum.RollOffMode.InverseTapered, host
				hum:Play()
				B.land(d.from, { star = 8, life = 0.26, sparks = 14, speed = 38, hops = { { 0.1, 0.06, 5 }, { 0.24, 0.05, 3.6 } } })
				FX.flash(d.from, AIR, 28, 3.2, 0.26)
				FX.shake(d.from, 0.6, 0.35)
				FX.sound(d.from, "boltBurst", 1.2, 0.6, 0.13, 0.14, 0.35, nil, 6)
				FX.sound(d.from, "boltThunder", 2, 0.5, 0.574, 0.6, 1.6, nil, 10)
				FX.crackle(d.from, 0.5, 0.5, 2)
			end,
			each = function(me, t, _, dead)
				local host = tuft.Parent
				host.CFrame = CFrame.new(me.pos)
				lamp.Brightness = dead and lamp.Brightness * 0.9 or 2.2 + 0.8 * math.noise(t * 9, 4)
				local part = me.long * 0.92 / #ropes
				for i, b in ropes do
					local p, q = me.at((i - 1) * part + 1), me.at(i * part + 1)
					if p and q then
						-- on the side that this player sees, now higher, now lower
						local eye = workspace.CurrentCamera.CFrame.Position
						local function on(cf, x) return cf.Position + (eye - cf.Position).Unit * 1.5 + cf.UpVector * math.sin(x * 2.3 + t * 5) * 0.9 end
						b.draw(on(q, i + 1), on(p, i), t + i * 0.37, 0)
					else
						b.draw(me.pos, me.pos + V3(0, 0.1, 0), t, 1)
					end
				end
				if t - last > 0.045 then
					last = t
					local at = me.at(r(0, me.long))
					if at then
						host.CFrame = at * CFrame.new(r(-0.8, 0.8), r(-0.4, 1.2), 0)
						tuft:Emit(1)
					end
				end
			end,
			burst = function(_, at, _, hit)
				FX.Tween(hum, 0.25, { Volume = 0 })
				local _, ground, rock = Kit.flatOn(at)
				if at.Y - ground.Y < 9 then
					View.boltBurst(ground, 6.5, rock)
				else
					B.land(at, { star = 12, life = 0.3, sparks = 18, speed = 44, hops = { { 0.2, 0.06, 7 }, { 0.34, 0.05, 5 }, { 0.5, 0.05, 3.4 } } })
					FX.flash(at, AIR, 34, 3.4, 0.28)
				end
				if hit then
					local on = FX.host(CFrame.new(at), Vector3.one * 0.2, 1)
					B.glow(on, B.key({ 0, 7 }, { 0.4, 5 }, { 1, 0 }), 0.3, 3):Emit(1)
				end
				FX.shake(at, 1, 0.45)
				FX.sound(at, "boltCrack", 1.4, 0.55, 0.03, 0.09, 0.2, nil, 6)
				FX.sound(at, "boltThunder", 2.2, 0.42, 0.574, 0.6, 2, nil, 10)
			end,
			gone = function()
				for _, b in ropes do b.draw(d.from, d.from + V3(0, 0.1, 0), 0, 1) end
				tuft.Parent:Destroy()
			end,
		})
	end
end
