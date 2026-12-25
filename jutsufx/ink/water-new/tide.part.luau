	---------------------------------------------------------------- THE WAVE, KuraiSolidTide 2026-12-25 (style of Water Lash, like the ball): a curling wall of water with a torn lip of foam. It rolls
	-- in six shapes that go round, the crest running along sideways; then the lip comes down, the water leaps up in front of it, spreads, tears into patches and ends as drops.
	-- Shapes and its own paint: vfx-models/elemental-3d/water-new/tide.py, as modelled 16 wide and 9 high.
	local PACE = 0.085 -- seconds per rolling shape
	local BREAKS = { 0, 0.08, 0.18, 0.3, 0.46, 0.66, 0.94 } -- when each of the six shapes of the crash begins, and the end

	-- a paint that nothing shows is thrown out of memory and comes too late: one tiny, all but clear piece of each stays inside the own body (as InkView does)
	local kept = {}
	local function keep(char)
		local root = char:WaitForChild("HumanoidRootPart", 20)
		if not root then return end
		for _, p in kept do p:Destroy() end
		kept = {}
		for _, name in { "wball0", "wtide0" } do
			local p = FX.stone(name)
			p.Size *= 0.85 / math.max(p.Size.X, p.Size.Y, p.Size.Z)
			p.Transparency, p.Anchored, p.Massless, p.CastShadow = 0.98, false, true, false
			p.CFrame = root.CFrame
			local w = Instance.new("WeldConstraint")
			w.Part0, w.Part1, w.Parent = root, p, p
			table.insert(kept, p)
		end
	end
	-- a shape is missing for one frame the first time it is drawn: all of them once, all but clear, far off in front of the camera
	local function once()
		local cam = workspace.CurrentCamera
		while cam.CameraType ~= Enum.CameraType.Custom do task.wait(1) end
		task.wait(1)
		local body = {}
		for _, set in { { "wball", 3 }, { "wsplash", 5 }, { "wjet", 3 }, { "wjethead", 3 }, { "wpool", 2 }, { "wspring", 5 }, { "wtide", 5 }, { "wcrash", 5 } } do
			for k = 0, set[2] do
				local p = FX.stone(set[1] .. k)
				p.Size *= 7 / math.max(p.Size.X, p.Size.Y, p.Size.Z)
				p.Transparency, p.CastShadow = 0.97, false
				table.insert(body, p)
			end
		end
		FX.run(2.4, 0, function()
			for n, p in body do p.CFrame = cam.CFrame * CFrame.new((n % 7 - 3) * 9, (n // 7 - 2.5) * 9, -70) end
		end, function() for _, p in body do p:Destroy() end end)
	end
	local me = game:GetService("Players").LocalPlayer
	if me then
		me.CharacterAdded:Connect(keep)
		if me.Character then task.spawn(keep, me.Character) end
		task.spawn(once)
	end

	-- water wells up out of the ground at the caster's feet and gathers into a low swell in front of them
	local swells = {}
	View.Charge.Water_Tide = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local look = root.CFrame.LookVector * V3(1, 0, 1)
		look = look.Magnitude > 0.1 and look.Unit or -Vector3.zAxis
		local ground = FX.ground(root.Position + look * 4.5)
		local flat = CFrame.lookAt(ground, ground + look)
		local body = solid("wtide", 6)
		local swell = { at = ground }
		swells[swell] = true
		swell.run = FX.run(d.time + 0.3, 0, function(_, t)
			local q = math.min(1, t / math.max(0.1, d.time))
			local wide, fade = out(q, 1.6), 1 - ss(d.time + 0.04, d.time + 0.28, t)
			body.show(math.floor(t / PACE) % 6, flat * CFrame.new(0, 0, 3.6 * (1 - ss(0.25, 1, q))), V3(0.12 + 0.53 * wide, (0.03 + 0.31 * q * q) * fade + 0.005, 0.15 + 0.45 * wide))
		end, function()
			swells[swell] = nil
			body.destroy()
		end)
		FX.sound(root.Position, "waterIn", 0.5, 0.85)
	end

	View.Fly.Water_Tide = function(d)
		for swell in swells do
			if (swell.at - d.from).Magnitude < 9 then FX.stop(swell.run) end
		end
		local s, h = d.width / 16, d.height / 9
		local turn = CFrame.lookAt(Vector3.zero, d.dir)
		local wave, fall = solid("wtide", 6), solid("wcrash", 6)
		local life = d.range / d.speed + 2.5
		local crest = FX.host(CFrame.new(d.from), V3(11 * s, 0.6, 1), life)
		local spray = drops(crest, { life = { 0.35, 0.7 }, speed = { 6, 15 }, size = 0.2 * s, spread = Vector2.new(60, 60), pull = V3(0, -40, 0) })
		spray.Rate, spray.Enabled = 34, true
		local y = d.from.Y
		local endAt, endT, slide, last = nil, nil, 0, #BREAKS - 2
		local function where(t) return math.min(d.speed * t, d.range) end
		FX.sound(d.from, "waterGo", 0.9, 0.75)
		FX.shake(d.from, 0.35, 0.35)

		local function draw(t, dt)
			local far = where(t)
			if endT then
				slide += dt * 9 * (1 - math.min(1, (t - endT) / 0.45))
				far = endAt + slide
			end
			local at = d.from + d.dir * far
			local ground = FX.ground(V3(at.X, y, at.Z), 7)
			y += (ground.Y - y) * math.min(1, dt * 16)
			local cf = CFrame.new(at.X, y, at.Z) * turn
			if not endT then
				local q = out(t / 0.4, 2)
				local size = V3(s * (0.65 + 0.35 * q), h * (0.34 + 0.66 * q) * (1 + 0.02 * math.sin(t * 7)), s * (0.6 + 0.4 * q))
				wave.show(math.floor(t / PACE) % 6, cf, size)
				crest.CFrame = cf * CFrame.new(0, 8 * size.Y, -4 * size.Z)
			else
				local x = t - endT
				local k = last
				while x < BREAKS[k + 1] do k -= 1 end
				local q = math.clamp((x - BREAKS[k + 1]) / (BREAKS[k + 2] - BREAKS[k + 1]), 0, 1)
				-- it sinks towards the next shape, the drops of the last one fall
				local sink = k == last and 1.2 * q + 2.6 * q * q or 0
				fall.show(k, cf - V3(0, sink, 0), V3(s, h * (k == 4 and 1 - 0.55 * q or k < last and 1 - 0.12 * q or 1), s), k == last and ss(0.55, 1, q) or 0)
			end
		end
		draw(0, 0)
		local moving
		moving = FX.run(life, 0, function(_, t, dt)
			draw(t, dt)
			if endT and t - endT > BREAKS[#BREAKS] then FX.stop(moving) end
		end, function()
			wave.destroy()
			fall.destroy()
		end)

		return { stop = function()
			if endT then return end
			local t = os.clock() - moving.t0
			endT, endAt = t, where(t)
			spray.Enabled = false
			Debris:AddItem(crest, 1.2)
			wave.destroy()
			draw(t, 0)
			-- the lip meets the ground
			task.delay(BREAKS[2], function()
				local at = d.from + d.dir * (endAt + 5 * s)
				local p = V3(at.X, y, at.Z)
				local host = FX.host(CFrame.new(p + V3(0, 1, 0)) * turn, V3(13 * s, 0.6, 1.5), 1.4)
				drops(host, { life = { 0.4, 0.8 }, speed = { 14, 28 }, size = 0.26 * s, spread = Vector2.new(40, 40), pull = V3(0, -56, 0) }):Emit(16)
				FX.sound(p, "waterHit", 1, 0.8)
				FX.shake(p, 0.5, 0.4)
			end)
		end }
	end

