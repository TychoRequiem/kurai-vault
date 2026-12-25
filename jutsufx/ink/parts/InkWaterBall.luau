-- KuraiInkJutsu 2026-12-23: WATER. The water ball (Water_Drop) and the wave (Water_Tide).
-- The ball is drawn from its own source clip, the splash from real crowns of water: vfx-models/elemental-3d/ww_src.py, ww_splash.py.
-- Small and calm (owner): one glossy body, one splash at the hit, a few drops. Nothing stays on the floor.
local Debris = game:GetService("Debris")
return function(View)
	local FX, Kit = View.FX, View.Kit
	local ss, out, V3, C = FX.ss, FX.out, Vector3.new, Color3.fromRGB
	FX.Sheet.waterSide = "rbxasset://n2r/ww/waterSide2.png"
	FX.Sheet.waterQuarter = "rbxasset://n2r/ww/waterQuarter2.png"
	FX.Sheet.waterFront = "rbxasset://n2r/ww/waterFront2.png"
	FX.Sheet.waterBack = "rbxasset://n2r/ww/waterBack2.png"
	FX.Sheet.waterBurst = "rbxasset://n2r/ww/waterBurst2.png"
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
		o.color = DROPS
		return FX.flecks(host, o)
	end
	-- one big shape: kind, how wide its whole picture is, seconds, pictures a second (nil = the whole strip once over its life).
	-- The pictures carry the clip's own colours, already turned back for the game's grading: only right at Brightness 1.5, LightEmission 0.
	local function shape(host, kind, wide, life, rate, z)
		local e = FX.dust(host, kind, { fire = 1, life = { life, life }, speed = { 0, 0 }, size = { wide / 2, wide / 2 }, turn = 0, roll = 0, drag = 0, spread = Vector2.zero, z = z })
		e.LightEmission, e.Brightness, e.Transparency = 0, 1.5, NumberSequence.new(0)
		e.Size, e.FlipbookBlendFrames = NumberSequence.new(wide / 2), true
		if rate then e.FlipbookMode, e.FlipbookFramerate = Enum.ParticleFlipbookMode.Loop, NumberRange.new(rate) end
		return e
	end
	-- the picture stands up along the up axis of the attachment it sits in
	local function along(e)
		e.Orientation, e.Speed, e.Rotation, e.LockedToPart = Enum.ParticleOrientation.VelocityParallel, NumberRange.new(0.02), LAID, true
	end

	---------------------------------------------------------------- the breath in: two threads of water run to the mouth and a small ball grows there
	View.Charge.Water_Drop = function(d)
		local head, root = d.char:FindFirstChild("Head"), d.char:FindFirstChild("HumanoidRootPart")
		if not head or not root then return end
		local _, ground = Kit.flatOn(root.Position)
		local mouth = function() return head.Parent and (head.CFrame * CFrame.new(0, -0.15, -1.5)).Position or ground + V3(0, 4.5, 0) end
		for k = 0, 1 do
			local a0, far, low = k / 2 * TAU + r(-0.3, 0.3), r(3.2, 4.4), r(0.8, 2)
			FX.ribbon({ time = d.time * 0.95 + 0.1, delay = 0.03 * k, width = r(0.24, 0.36), color = STREAM, path = function(x)
				local m, w = mouth(), (1 - x) ^ 1.3
				local a = a0 + 3 * x
				return V3(m.X + math.cos(a) * far * w, ground.Y + low + (m.Y - ground.Y - low) * x ^ 1.6 + 0.35 * math.sin(x * 7) * w, m.Z + math.sin(a) * far * w)
			end })
		end
		local host = FX.host(CFrame.new(mouth()), Vector3.one * 0.2, d.time + 0.6)
		local e = shape(host, "waterFront", 1, d.time + 0.08, 24, 0.6)
		e.LockedToPart, e.Size = true, key({ 0, 0.1 }, { 0.25, 0.6 }, { 0.85, 1.45 }, { 1, 1.9 })
		e:Emit(1)
		FX.sound(head.Position, "waterIn", 0.45, 1.15)
		FX.run(d.time, 0, function() host.CFrame = CFrame.new(mouth()) end)
	end

	---------------------------------------------------------------- the ball
	View.Fly.Water_Drop = function(d)
		local life = d.range / d.speed + 1
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 3)
		-- one body, drawn from the side, from three quarters, coming and going; only the one that fits the camera shows, turned to it.
		-- wide: whole picture for a ball one stud across, low: how far the ball's middle lies below the picture's middle
		local across, swell = d.size, math.min(0.14 / life, 0.4)
		local views = {}
		for k, o in { { "waterSide", 3.3, 0.307 }, { "waterQuarter", 2.76, 0.239 }, { "waterFront", 1.7, 0.065 }, { "waterBack", 1.7, 0.065 } } do
			local at = Instance.new("Attachment")
			at.Parent = host
			local wide = across * o[2]
			local e = shape(at, o[1], wide, life, 24, 2 + k * 0.1)
			along(e)
			e.Size = key({ 0, wide * 0.15 }, { swell, wide * 0.5 }, { 1, wide * 0.5 })
			views[k] = { at = at, e = e, low = wide * o[3], clear = -1 }
		end
		local back = -d.dir
		local function face(pos)
			local see = pos - workspace.CurrentCamera.CFrame.Position
			see = see.Magnitude > 0.1 and see.Unit or d.dir
			local on = d.dir:Dot(see)
			local flat = -d.dir + see * on
			if flat.Magnitude > 0.12 then back = flat.Unit end
			local right = back:Cross(see)
			local q, f = ss(0.5, 0.62, math.abs(on)), ss(0.93, 0.975, math.abs(on))
			for k, v in views do
				v.at.CFrame = CFrame.fromMatrix(back * v.low, right.Magnitude > 0.01 and right.Unit or Vector3.xAxis, back)
				local clear = 1
				if k == 1 then clear = q < 1 and 0 or 1 elseif k == 2 then clear = f < 1 and 1 - q or 1 elseif (k == 4) == (on > 0) then clear = 1 - f end
				if math.abs(clear - v.clear) > 0.02 or clear % 1 == 0 and clear ~= v.clear then
					v.clear, v.e.Transparency = clear, NumberSequence.new(clear)
				end
			end
		end
		face(d.from)
		for _, v in views do v.e:Emit(1) end
		local trail = drops(host, { life = { 0.3, 0.55 }, speed = { 1, 5 }, size = 0.13, spread = WIDE, pull = V3(0, -22, 0), shape = BALL })
		trail.Rate, trail.Enabled = 9, true
		local l = light(host, 11, 0.5)
		FX.sound(d.from, "waterGo", 0.7, 1.15)

		local at0, stopped = d.from, false
		local moving = FX.run(life, 0, function(_, t)
			at0 = d.from + d.dir * math.min(d.speed * t, d.range)
			host.CFrame = CFrame.new(at0)
			face(at0)
		end)
		return { stop = function(e)
			if stopped then return end
			stopped = true
			FX.stop(moving)
			trail.Enabled = false
			for _, v in views do v.e:Destroy() end
			l:Destroy()
			Debris:AddItem(host, 0.8)
			View.splash(e.at or at0, d.size)
		end }
	end

	---------------------------------------------------------------- the splash: the ball opens into a crown of water that tears into drops. Nothing is left on the floor.
	function View.splash(pos, size)
		local _, ground = Kit.flatOn(pos)
		local wide = size * 3.1
		local low = pos.Y - ground.Y
		local mid = pos
		if low > -3 and low < wide * 0.30 then mid = V3(pos.X, ground.Y + wide * 0.30, pos.Z) end
		local host = FX.host(CFrame.new(mid), Vector3.one * 0.3, 2)
		local a = shape(host, "waterBurst", wide, 0.8, nil, 3)
		a.LockedToPart = true
		a:Emit(1)
		drops(host, { life = { 0.35, 0.7 }, speed = { 10, 20 }, size = 0.15, spread = WIDE, drag = 1.6, pull = V3(0, -40, 0), shape = BALL }):Emit(8)
		FX.flash(mid, GLOW, 13, 0.9, 0.35)
		FX.shake(pos, 0.3, 0.22)
		FX.sound(pos, "waterHit", 0.7, 1.15)
	end
--WAVE--
end

