-- KuraiInkJutsu 2026-12-23: WATER. The water ball (Water_Drop) and the wave (Water_Tide).
-- The ball is drawn from its own source clip, the splash from real crowns of water: vfx-models/elemental-3d/ww_src.py, ww_splash.py.
-- Small and calm (owner): one glossy body, one splash at the hit, a few drops. Nothing stays on the floor.
local Debris = game:GetService("Debris")
return function(View)
	local FX, Kit = View.FX, View.Kit
	local ss, out, V3, C = FX.ss, FX.out, Vector3.new, Color3.fromRGB
	FX.Sheet.waterSide = "rbxassetid://71728190457602"
	FX.Sheet.waterQuarter = "rbxassetid://132097645484589"
	FX.Sheet.waterFront = "rbxassetid://106954832146399"
	FX.Sheet.waterBack = "rbxassetid://114974288450582"
	FX.Sheet.waveBreak = "rbxassetid://84784887153203"
	FX.Sheet.waterSpring = "rbxassetid://121982946623403"
FX.Sheet.waterOpen = "rbxassetid://138652935674909"
	FX.Sheet.waterOpenOut = "rbxassetid://102207132299397"
	FX.Sheet.waterStream = "rbxassetid://127820611700612"
	FX.Sheet.waterThread = "rbxassetid://79408447208583"
	FX.Sheet.waterFoam = "rbxassetid://116833601276456"
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local BALL = Enum.ParticleEmitterShape.Sphere
	local WIDE, TAU = Vector2.new(180, 180), math.pi * 2
	local GLOW = C(96, 190, 255)
	local STREAM = ColorSequence.new(C(236, 250, 255), C(74, 170, 232))
	local DROPS = ColorSequence.new(C(232, 249, 255), C(96, 184, 236))
	local LAID = NumberRange.new(-90) -- pictures along the flight lie on their side

	local function key(...)
		local list = {}
		for _, k in { ... } do table.insert(list, NumberSequenceKeypoint.new(k[1], k[2])) end
		return NumberSequence.new(list)
	end
	local function light(parent, range, bright)
		local l = Instance.new("PointLight")
		l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = GLOW, range, bright, false, parent
		return l
	end
	local function drops(host, o)
		o.color, o.kind = DROPS, "drop" -- KuraiZonito 2026-12-25
		return FX.flecks(host, o)
	end
	-- one big shape: kind, how wide its whole picture is, seconds, pictures a second (nil = the whole strip once over its life).
	-- The pictures carry the clip's own colours, already turned back for the game's grading: only right at Brightness 1.5, LightEmission 0.
	local function shape(host, kind, wide, life, rate, z)
		local e = FX.dust(host, kind, { fire = 1, life = { life, life }, speed = { 0, 0 }, size = { wide / 2, wide / 2 }, turn = 0, roll = 0, drag = 0, spread = Vector2.zero, z = z })
		e.LightEmission, e.Brightness, e.Transparency = 0, 1.5, NumberSequence.new(0)
		e.Size, e.FlipbookBlendFrames = NumberSequence.new(wide / 2), true
		-- one mode for both: Loop and OneShot run alike. Below about 15 frames a second the engine's picture clock falls behind and the last pictures don't show
		e.FlipbookMode, e.FlipbookFramerate = Enum.ParticleFlipbookMode.Loop, NumberRange.new(rate or math.min(30, 14.4 / life))
		-- turned like this and not in the plain way: the plain one fades out against a body it touches, and turns the body grey
		e.Orientation = Enum.ParticleOrientation.FacingCameraWorldUp
		return e
	end
	-- the picture stands up along the up axis of the attachment it sits in
	local function along(e)
		e.Orientation, e.Speed, e.Rotation, e.LockedToPart = Enum.ParticleOrientation.VelocityParallel, NumberRange.new(0.02), LAID, true
	end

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

	---------------------------------------------------------------- RIVER JET, KuraiSolidJet 2026-12-25 (style of Water Lash, like the ball): one firm stream out of both hands, strands wound round
	-- it, behind a heavy head. The stream is stretched to the length it has; stream and head spin round the flight. Shapes: vfx-models/elemental-3d/water-new/jet.py. Once it has met
	-- something it bursts there and the rest of the water runs up behind it.
	View.Charge.Water_Jet = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local function hands() return root.CFrame * CFrame.new(0, 0.4, -2) end
		local host = FX.host(hands(), Vector3.one * 0.2, d.time + 0.35)
		local body = solid("wball", 4)
		growing[host] = true
		local run
		host.Destroying:Once(function()
			growing[host] = nil
			FX.stop(run)
			body.destroy()
		end)
		FX.sound(root.Position, "waterIn", 0.45, 1.3)
		run = FX.run(d.time + 0.3, 0, function(_, t)
			if not root.Parent then return end
			host.CFrame = hands()
			local wide = 0.1 + 0.65 * out(math.min(1, t / math.max(0.1, d.time)), 1.6)
			body.show(math.floor(t / FRAME) % 4, hands() * CFrame.Angles(0, 0, -t * 16), V3(wide, wide, wide * 0.55))
		end)
	end

	local LONG = 14 -- studs, the stream as it was modelled
	View.Fly.Water_Jet = function(d)
		for h in growing do if (h.Position - d.from).Magnitude < 8 then h:Destroy() end end
		local k, life = d.size / 2.2, d.range / d.speed + 0.8
		local root = d.from - d.dir * 0.9
		local host = FX.host(CFrame.new(d.from), Vector3.one * k, life + 1)
		local stream, head = solid("wjet", 4), solid("wjethead", 4)
		local spray = drops(host, { life = { 0.3, 0.55 }, speed = { 3, 10 }, size = 0.17, spread = WIDE, pull = V3(0, -36, 0), shape = BALL })
		spray.Rate, spray.Enabled = 30, true
		FX.sound(d.from, "waterGo", 0.7, 1.35)

		local far, goal, done, moving, met = 0, d.range, nil, nil, false
		local function draw(t)
			if not done then
				far = math.max(far, math.min(d.speed * t, goal))
				if far >= goal then
					done = t
					spray.Enabled = false
					head.destroy()
					View.splash(d.from + d.dir * far, 3.2 * k, d.dir, true, met)
				end
			end
			local gone = done and ss(0.06, 0.26, t - done) or 0
			local front = d.from + d.dir * far
			local tail = root:Lerp(front, gone)
			local long = (front - tail).Magnitude
			local shape, look = math.floor(t / FRAME) % 4, CFrame.lookAt(Vector3.zero, d.dir) * CFrame.Angles(0, 0, -t * 11)
			-- a short stream is a thin one, not a squeezed one
			local wide = k * math.min(1, 0.45 + long / 9) * (1 - 0.45 * gone)
			stream.show(shape, look + tail, V3(wide, wide, math.max(0.02, long / LONG)))
			if not done then
				host.CFrame = CFrame.new(front)
				head.show(shape, look + front, Vector3.one * k * (0.5 + 0.4 * out(t / 0.12, 2)))
			end
		end
		draw(0)
		moving = FX.run(life, 0, function(_, t)
			draw(t)
			if done and t - done > 0.26 then FX.stop(moving) end
		end, function()
			stream.destroy()
			head.destroy()
		end)
		return { stop = function(e)
			goal = math.max(far, e.at and (e.at - d.from):Dot(d.dir) or far)
			met = e.hit
		end }
	end

	---------------------------------------------------------------- THE WAVE: a rolling wall of water. 21 modelled moments in order: rise0-5, roll0-7 (goes round, the crest
	-- runs along sideways), fall0-6. Pieces and paint: vfx-models/elemental-3d/ww_tide.py. Splashes come from the same water as the ball's.

	local RISE, ROLL, FALL = 0.058, 0.075, 0.075 -- seconds per moment
	local AWAY = CFrame.new(0, -5000, 0)
	-- the wave has two paintings, and one that nothing shows comes too late: the wave would be grey for a moment. So one tiny, all but clear
	-- piece of each stays inside the own body (as InkView does for its own pictures)
	local kept = {}
	local function keep(char)
		local root = char:WaitForChild("HumanoidRootPart", 20)
		if not root then return end
		for _, p in kept do p:Destroy() end
		kept = {}
		local seen = {}
		for _, set in { { "trise", 5 }, { "troll", 7 }, { "tfall", 6 }, { "wball", 0 } } do
			for k = 0, set[2] do
				local from = FX.Parts[set[1] .. k]
				if not seen[from.TextureID] then
					seen[from.TextureID] = true
					local p = from:Clone()
					p.Size *= 0.85 / math.max(p.Size.X, p.Size.Y, p.Size.Z)
					p.Transparency, p.Anchored, p.Massless = 0.98, false, true
					p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = false, false, false, false
					p.CFrame = root.CFrame
					local w = Instance.new("WeldConstraint")
					w.Part0, w.Part1, w.Parent = root, p, p
					p.Parent = FX.Home
					table.insert(kept, p)
				end
			end
		end
	end
	-- a piece is missing for one frame the first time it is drawn: all of them once, all but clear, far off in front of the camera
	local function once()
		local cam = workspace.CurrentCamera
		while cam.CameraType ~= Enum.CameraType.Custom do task.wait(1) end
		task.wait(1)
		local body = {}
		for _, set in { { "trise", 5 }, { "troll", 7 }, { "tfall", 6 }, { "wball", 3 }, { "wsplash", 5 }, { "wjet", 3 }, { "wjethead", 3 }, { "wpool", 2 }, { "wspring", 5 } } do
			for k = 0, set[2] do
				local p = FX.stone(set[1] .. k)
				p.Size, p.Transparency = p.Size * 6, 0.97
				table.insert(body, p)
			end
		end
		FX.run(2.4, 0, function()
			for n, p in body do p.CFrame = cam.CFrame * CFrame.new((n % 7 - 3) * 9, (n // 7 - 3) * 9, -70) end
		end, function() for _, p in body do p:Destroy() end end)
	end
	local me = game:GetService("Players").LocalPlayer
	if me then
		me.CharacterAdded:Connect(keep)
		if me.Character then task.spawn(keep, me.Character) end
		task.spawn(once)
	end
	-- the crest comes down: one splash as wide as the wave, nearly crest high from its first picture, standing on the ground, facing the camera
	local function crash(at, wide, life)
		local host = FX.host(CFrame.new(at + V3(0, wide * 0.28, 0)), Vector3.one * 0.2, life + 0.8)
		local e = shape(host, "waveBreak", wide, life, nil, 2.5)
		e.LockedToPart = true
		e.Transparency = key({ 0, 0.15 }, { 0.06, 0 }, { 0.94, 0 }, { 1, 1 })
		e:Emit(1)
		return host
	end
	-- the moving water itself. show(name, cf, size) puts one moment on screen
	local function water()
		local parts, now, body = {}, nil, {}
		for _, set in { { "rise", 5 }, { "roll", 7 }, { "fall", 6 } } do
			for k = 0, set[2] do
				local p = FX.stone("t" .. set[1] .. k)
				parts[set[1] .. k] = { Part = p, Base = p.Size, Mid = p:GetAttribute("Mid") }
				p.CFrame = AWAY
			end
		end
		function body.show(name, cf, size, clear)
			local it = parts[name]
			if now and now ~= it then now.Part.CFrame = AWAY end
			now = it
			it.Part.Size, it.Part.Transparency = it.Base * size, clear or 0
			it.Part.CFrame = cf * CFrame.new(it.Mid * size)
		end
		function body.destroy() for _, it in parts do it.Part:Destroy() end end
		return body
	end

	-- water wells up out of the ground at the caster's feet, with a rim of foam round it, and gathers in front of them
	local swells = {}
	View.Charge.Water_Tide = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local look = root.CFrame.LookVector * V3(1, 0, 1)
		look = look.Magnitude > 0.1 and look.Unit or -Vector3.zAxis
		local ground = FX.ground(root.Position + look * 4.5)
		local flat = CFrame.lookAt(ground, ground + look)
		local body = water()
		local swell = { at = ground }
		swells[swell] = true
		swell.run = FX.run(d.time + 0.3, 0, function(_, t)
			local q = math.min(1, t / math.max(0.1, d.time))
			local wide, fade = out(q, 1.6), 1 - ss(d.time + 0.04, d.time + 0.28, t)
			local puls = 1 + 0.05 * math.sin(t * 16)
			-- first a thin round pool under the feet, then a low swell that slides forward
			body.show(q < 0.6 and "rise0" or "rise1", flat * CFrame.new(0, -0.1, 3.6 * (1 - ss(0.25, 1, q))), V3(1.6 + 5 * wide, 9 * (0.12 + 0.72 * q * q) * fade + 0.02, (2.2 + 3.6 * wide) * puls))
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
		local w, h = d.width, d.height
		local s, long = w / 16, h * 0.68
		local turn = CFrame.lookAt(Vector3.zero, d.dir)
		local body = water()
		local life = d.range / d.speed + 2.5
		local crest = FX.host(CFrame.new(d.from), V3(w * 0.7, 0.6, 1), life)
		local spray = drops(crest, { life = { 0.35, 0.7 }, speed = { 5, 13 }, size = 0.17 * s, spread = Vector2.new(60, 60), pull = V3(0, -40, 0) })
		spray.Rate, spray.Enabled = 26, true
		local y = d.from.Y
		local endAt, endT, slide = nil, nil, 0
		local function where(t) return math.min(d.speed * t, d.range) end
		FX.sound(d.from, "waterGo", 0.9, 0.75)
		FX.shake(d.from, 0.35, 0.35)

		local moving
		moving = FX.run(life, 0, function(_, t, dt)
			local far = where(t)
			if endT then
				slide += dt * 12 * (1 - math.min(1, (t - endT) / 0.5))
				far = endAt + slide
			end
			local at = d.from + d.dir * far
			local ground = FX.ground(V3(at.X, y, at.Z), 7)
			y += (ground.Y - y) * math.min(1, dt * 16)
			local cf = CFrame.new(at.X, y - 0.12, at.Z) * turn
			local name, sink = nil, 0
			local grow = 0.78 + 0.22 * out(t / 0.35, 2)
			local tall = h * (1 + 0.025 * math.sin(t * 7))
			if endT then
				name = "fall" .. math.min(6, math.floor((t - endT) / FALL))
				sink = ss(0.24, 0.42, t - endT)
			elseif t < 6 * RISE then
				name = "rise" .. math.floor(t / RISE)
			else
				name = "roll" .. math.floor((t - 6 * RISE) / ROLL) % 8
			end
			-- at the end it goes down into the ground behind the splash; fading would turn it grey
			body.show(name, cf * CFrame.new(0, -h * 0.4 * sink, 0), V3(w / 2 * grow, tall * (1 - 0.7 * sink), long))
			crest.CFrame = cf * CFrame.new(0, tall * 0.92, -long * 0.45)
			if endT and t - endT > 0.43 then FX.stop(moving) end
		end, body.destroy)

		return { stop = function()
			if endT then return end
			local t = os.clock() - moving.t0
			endT, endAt = t, where(t)
			spray.Enabled = false
			Debris:AddItem(crest, 1.2)
			-- the crest comes down: one splash along the whole lip
			task.delay(FALL * 1.2, function()
				local at = d.from + d.dir * (endAt + 2.5 * s + long * 0.4)
				local p = V3(at.X, y, at.Z)
				local see = p - workspace.CurrentCamera.CFrame.Position
				local across = see.Magnitude > 0.1 and math.abs(see.Unit:Dot(d.dir)) or 1
				local host = crash(p, w * (1.05 + 0.4 * across), 0.75)
				drops(host, { life = { 0.4, 0.75 }, speed = { 12, 24 }, size = 0.24 * s, spread = Vector2.new(50, 50), pull = V3(0, -52, 0) }):Emit(8)
				FX.sound(p, "waterHit", 1, 0.8)
				FX.shake(p, 0.5, 0.4)
			end)
		end }
	end

	-- somebody is caught by it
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
	View.Hit.Water_Tide = function(d) FX.sound(d.at, "waterHit", 0.5, 1.2) end -- the wave itself covers them: no second splash inside it
end
