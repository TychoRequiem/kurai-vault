-- KuraiInkJutsu 2026-12-23: WIND. The cutting gust (Wind_Gust): one thin crisp sickle of air with long wisps that sweep back along its arc.
-- The coiled wind (Wind_Coil): a hollow ball wound of a few bands of air, that comes undone at the hit.
-- Drawn in the white and clear green of the wind ball: vfx-models/elemental-3d/ww_wind.py. The hit: three thin cuts cross, open and are gone.
-- Small and calm (owner): few shapes, transparent, nothing on the floor.
local Debris = game:GetService("Debris")
return function(View)
	local FX, Kit = View.FX, View.Kit
	local ss, out, V3, C = FX.ss, FX.out, Vector3.new, Color3.fromRGB
	FX.Sheet.gustSide = "rbxassetid://132612643288185"
	FX.Sheet.gustQuarter = "rbxassetid://121257067033623"
	FX.Sheet.gustFront = "rbxassetid://134597441913642"
	FX.Sheet.gustBack = "rbxassetid://122567874187540"
	FX.Sheet.gustBurst = "rbxassetid://115003530571855"
	FX.Sheet.galeA = "rbxassetid://72912878471618"
	FX.Sheet.galeB = "rbxassetid://94136875268296"
	FX.Sheet.orbSide = "rbxassetid://125397148512898"
	FX.Sheet.orbQuarter = "rbxassetid://129512434723458"
	FX.Sheet.orbFront = "rbxassetid://133462311011532"
	FX.Sheet.orbBack = "rbxassetid://72166843732887"
	FX.Sheet.orbBurst = "rbxassetid://117830525559753"
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local BALL, TAU, WIDE = Enum.ParticleEmitterShape.Sphere, math.pi * 2, Vector2.new(180, 180)
	local AIR = ColorSequence.new(C(244, 255, 251), C(150, 226, 204))
	local LAID = NumberRange.new(-90) -- pictures along the flight lie on their side

	local function flecks(host, o)
		o.color = AIR
		return FX.flecks(host, o)
	end
	-- one big shape: kind, how wide its whole picture is, seconds, pictures a second (nil = the whole strip once over its life).
	-- The pictures carry their own colours, already turned back for the game's grading: only right at Brightness 1.5, LightEmission 0.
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

	---------------------------------------------------------------- the air winds itself round the caster: three thin threads that close in on the hand
	local function gather(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		local hand = d.char:FindFirstChild("Right Arm") or root
		if not root then return end
		for k = 0, 2 do
			local a0, far, low = k / 3 * TAU + r(-0.3, 0.3), r(2.8, 3.8), r(-1.6, 0.4)
			FX.ribbon({ time = d.time * 0.95 + 0.12, delay = 0.03 * k, width = r(0.14, 0.24), color = AIR, path = function(x)
				local m = hand.Parent and (hand.CFrame * CFrame.new(0, -1, 0)).Position or root.Position
				local w, a = (1 - x) ^ 1.2, a0 - 4.2 * x
				return V3(m.X + math.cos(a) * far * w, m.Y + low * w + 0.3 * math.sin(x * 6) * w, m.Z + math.sin(a) * far * w)
			end })
		end
		FX.sound(root.Position, "gustIn", 0.45, 1.1)
	end
	View.Charge.Wind_Gust, View.Charge.Wind_Coil, View.Charge.Wind_Sickle = gather, gather, gather

	---------------------------------------------------------------- where it cuts into something
	local function burst(pos, s, kind)
		local _, ground = Kit.flatOn(pos)
		local wide = 11 * s
		local low = pos.Y - ground.Y
		if low > -3 and low < wide * 0.32 then pos = V3(pos.X, ground.Y + wide * 0.32, pos.Z) end
		local host = FX.host(CFrame.new(pos), V3(1, 1, 1) * s, 1.2)
		local e = shape(host, kind or "gustBurst", wide, kind and 0.52 or 0.5, nil, 3)
		e.LockedToPart, e.Rotation = true, NumberRange.new(-18, 18)
		e:Emit(1)
		flecks(host, { life = { 0.2, 0.42 }, speed = { 14, 30 }, size = 0.13 * s, spread = WIDE, pull = Vector3.zero, shape = BALL }):Emit(7)
	end

	---------------------------------------------------------------- the sickle
	-- set: its four pictures; rate: pictures a second; near, gap: from where on the picture from behind is used; lift: how far it is raised when seen from the side
	local flights = {}
	local function fly(d, set, rate, near, lift, hit)
		local life = d.range / d.speed + 1
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 2)
		-- one sickle, drawn from the side, from three quarters, coming and going; only the one that fits the camera shows, turned to it.
		-- wide: whole picture for a sickle one stud across, low: how far its middle lies below the picture's middle
		local views = {}
		for k, o in set do
			local at = Instance.new("Attachment")
			at.Parent = host
			local wide = d.size * o[2]
			local e = shape(at, o[1], wide, life, rate, 2 + k * 0.1)
			e.Orientation, e.Speed, e.Rotation, e.LockedToPart = Enum.ParticleOrientation.VelocityParallel, NumberRange.new(0.02), LAID, true
			e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, wide * 0.12), NumberSequenceKeypoint.new(math.min(0.1 / life, 0.4), wide * 0.5), NumberSequenceKeypoint.new(1, wide * 0.5) })
			views[k] = { at = at, e = e, low = wide * o[3], clear = -1 }
		end
		local back, gone = -d.dir, 0
		local function face(pos)
			local see = pos - workspace.CurrentCamera.CFrame.Position
			see = see.Magnitude > 0.1 and see.Unit or d.dir
			local on = d.dir:Dot(see)
			local flat = -d.dir + see * on
			if flat.Magnitude > 0.12 then back = flat.Unit end
			local right = back:Cross(see)
			local q, f = ss(0.5, 0.6, math.abs(on)), ss(near, near + 0.06, math.abs(on))
			for k, v in views do
				v.at.CFrame = CFrame.fromMatrix(back * v.low + V3(0, (1 - f) * lift, 0), right.Magnitude > 0.01 and right.Unit or Vector3.xAxis, back)
				local clear = 1
				if k == 1 then clear = q < 1 and 0 or 1 elseif k == 2 then clear = f < 1 and 1 - q or 1 elseif (k == 4) == (on > 0) then clear = 1 - f end
				clear = 1 - (1 - clear) * (1 - gone)
				if math.abs(clear - v.clear) > 0.02 or clear % 1 == 0 and clear ~= v.clear then
					v.clear, v.e.Transparency = clear, NumberSequence.new(clear)
				end
			end
		end
		face(d.from)
		for _, v in views do v.e:Emit(1) end
		FX.sound(d.from, "gustGo", 0.9, 1.05)

		-- KuraiOneBall 2026-12-24: the server's hit is ahead of the drawn picture; it first flies on to the point of the hit and breaks there
		local at0, far, goal, stopped = d.from, 0, nil, false
		local moving
		local me = { from = d.from, dir = d.dir, speed = d.speed, far = function() return far end }
		flights[me] = true
		local function finish(at)
			FX.stop(moving)
			flights[me] = nil
			at0 = at
			host.CFrame = CFrame.new(at)
			Debris:AddItem(host, 0.4)
			-- at the end of its reach it thins out; against something it breaks
			local free = far > d.range - 3
			FX.run(free and 0.2 or 0.07, 0, function(x, t)
				gone = x
				if free then host.CFrame = CFrame.new(at0 + d.dir * d.speed * 0.6 * t) end
				face(host.Position)
			end, function() host:Destroy() end)
			if free then return end
			hit(at)
			FX.sound(at, "gustHit", 0.8, 1)
		end
		moving = FX.run(life, 0, function(_, t)
			far = math.min(d.speed * t, goal or d.range)
			at0 = d.from + d.dir * far
			if goal and far >= goal then return finish(at0) end
			host.CFrame = CFrame.new(at0)
			face(at0)
		end, function() flights[me] = nil end)
		return { stop = function(e)
			if stopped then return end
			stopped = true
			local reach = e.at and (e.at - d.from):Dot(d.dir) or far
			local ahead = reach - far
			if ahead > 0.5 and ahead < d.speed * 0.25 then
				goal = reach
			else
				finish(math.abs(ahead) < 4 and at0 or e.at)
			end
		end }
	end
	local SICKLE = { { "gustSide", 0.58 * 1.564, 0.198 }, { "gustQuarter", 0.66 * 1.382, 0.132 }, { "gustFront", 1.382, 0.026 }, { "gustBack", 1.527, 0.065 } }
	View.Fly.Wind_Gust = function(d)
		return fly(d, SICKLE, 20, 0.8, 0.5, function(at) burst(at, d.size / 10) end)
	end
	-- the ball is three across in its pictures
	local BALLS = { { "orbSide", 8.4 / 3, 0.262 }, { "orbQuarter", 7.4 / 3, 0.216 }, { "orbFront", 4.6 / 3, 0.043 }, { "orbBack", 4.6 / 3, 0.043 } }
	View.Fly.Wind_Coil = function(d)
		return fly(d, BALLS, 26, 0.9, 0, function(at)
			burst(at, d.size / 4, "orbBurst")
			FX.shake(at, 0.25, 0.2)
		end)
	end

	---------------------------------------------------------------- PASSING SICKLE: a wide crescent that lies flat and sweeps past at waist height, slower than the gust.
	-- It is the gust's own picture seen from the side, laid down: one lying sheet, its nose ahead and the thin ends trailing. It leans towards the
	-- camera only as far as needed to stay readable.
	local function sheet(p) -- one picture of the strip on top of a part
		local gui, img = Instance.new("SurfaceGui"), Instance.new("ImageLabel")
		-- the canvas is no larger than one picture is loaded: finer only makes the thin ends jagged from afar
		gui.Face, gui.CanvasSize, gui.LightInfluence, gui.Brightness, gui.ClipsDescendants = Enum.NormalId.Top, Vector2.new(256, 256), 0, 1.5, true
		-- the whole strip, four times too large, slid behind the window: a cut-out in pixels goes wrong, the game may load the picture smaller
		img.Size, img.BackgroundTransparency, img.Image = UDim2.fromScale(4, 4), 1, FX.Sheet.gustSide
		img.Parent, gui.Parent = gui, p
		return img
	end
	-- the picture stays loaded only while something shows it: one tiny, all but clear sheet stays inside the own body, as the wave does it
	local kept
	local function keep(char)
		local root = char:WaitForChild("HumanoidRootPart", 20)
		if not root then return end
		if kept then kept:Destroy() end
		kept = Instance.new("Part")
		kept.Size, kept.Transparency, kept.Massless, kept.CFrame = V3(0.6, 0.05, 0.6), 1, true, root.CFrame
		kept.CanCollide, kept.CanQuery, kept.CanTouch, kept.CastShadow = false, false, false, false
		local w = Instance.new("WeldConstraint")
		w.Part0, w.Part1, w.Parent = root, kept, kept
		sheet(kept).ImageTransparency = 0.98
		kept.Parent = FX.Home
	end
	local me = game:GetService("Players").LocalPlayer
	if me then
		me.CharacterAdded:Connect(keep)
		if me.Character then task.spawn(keep, me.Character) end
	end
	local LEAN = math.rad(58) -- the sheet is never seen flatter than this from its own upright
	View.Fly.Wind_Sickle = function(d)
		local life = d.range / d.speed + 1
		local wide, long = d.size / 0.65, d.size * 0.86 -- the crescent fills 0.65 of the picture's width
		local p = FX.host(CFrame.new(d.from), V3(long, 0.05, wide), life + 2)
		local img = sheet(p)
		local gone, last = 0, -1
		local function draw(pos, t)
			local see = workspace.CurrentCamera.CFrame.Position - pos
			see = see.Magnitude > 0.1 and see.Unit or Vector3.yAxis
			local up, a = Vector3.yAxis, math.acos(math.clamp(see.Y, -1, 1))
			local side = see - up * see.Y
			if a > LEAN and side.Magnitude > 0.01 then up = up * math.cos(a - LEAN) + side.Unit * math.sin(a - LEAN) end
			local ahead = d.dir - up * d.dir:Dot(up)
			ahead = ahead.Magnitude > 0.05 and ahead.Unit or d.dir
			local grown = 0.35 + 0.65 * out(math.min(1, t / 0.16), 2)
			p.Size = V3(long * grown, 0.05, wide * grown)
			-- the foot of a picture on a top face lies on the part's right: that is where the nose points. The nose is 0.37 of the picture ahead of
			-- its middle and flies three studs before the hit point, because the server's hit reaches ahead as well
			p.CFrame = CFrame.fromMatrix(pos + ahead * (3 - long * grown * 0.37), ahead, up)
			local n = math.floor(t * 18) % 16
			if n ~= last then last, img.Position = n, UDim2.fromScale(-(n % 4), -(n // 4)) end
			img.ImageTransparency = 1 - (1 - gone) * math.min(1, t / 0.08)
		end
		draw(d.from, 0)
		FX.sound(d.from, "gustGo", 0.9, 0.85)

		local far, goal, stopped, moving = 0, nil, false, nil
		local me = { from = d.from, dir = d.dir, speed = d.speed, wide = d.size / 2 + 3, far = function() return far + 3 end }
		flights[me] = true
		local function finish(at)
			FX.stop(moving)
			flights[me] = nil
			local t0 = far / d.speed
			local free = far > d.range - 3
			FX.run(free and 0.22 or 0.1, 0, function(x, t)
				gone = x
				draw(free and at + d.dir * d.speed * 0.6 * t or at, t0 + t)
			end, function() p:Destroy() end)
			if free then return end
			burst(at, 0.9)
			FX.sound(at, "gustHit", 0.8, 0.9)
		end
		moving = FX.run(life, 0, function(_, t)
			far = math.min(d.speed * t, goal or d.range)
			local at = d.from + d.dir * far
			if goal and far >= goal then return finish(at) end
			draw(at, t)
		end, function() flights[me] = nil end)
		return { stop = function(e)
			if stopped then return end
			stopped = true
			local reach = e.at and (e.at - d.from):Dot(d.dir) or far
			local ahead = reach - far
			if ahead > 0.5 and ahead < d.speed * 0.25 then
				goal = reach
			else
				finish(math.abs(ahead) < 4 and d.from + d.dir * far or e.at)
			end
		end }
	end
	-- it goes through somebody and on
	View.Hit.Wind_Gust = function(d)
		-- wait until the drawn sickle is there as well
		local late = 0
		for f in flights do
			local off = d.at - f.from
			local reach = off:Dot(f.dir)
			if (off - f.dir * reach).Magnitude < (f.wide or 7) then late = math.max(late, (reach - f.far()) / f.speed) end
		end
		task.delay(math.clamp(late - 0.05, 0, 0.25), function()
			burst(d.at, 0.9)
			FX.sound(d.at, "gustHit", 0.7, 1.15)
			FX.shake(d.at, 0.25, 0.2)
		end)
	end
	View.Hit.Wind_Sickle = View.Hit.Wind_Gust

	---------------------------------------------------------------- LONG GALE (KuraiLongGale 2026-12-24): one broad soft gust at body height, four long streaks side by side that
	-- run on together, swaying. It pushes whoever stands in it and goes on. Pictures: vfx-models/elemental-3d/ww_gale.py. Nothing loose, nothing on the floor.
	View.Charge.Wind_Gale = gather
	-- picture, aside, up, ahead of the others, how long, how wide the picture is, its own beat (for a gust nine across)
	local STREAKS = { { "galeA", -3.3, 0.9, -1.5, 24, 5, 0 }, { "galeB", -1.1, -0.7, 2, 28, 5.6, 1.9 }, { "galeA", 1.2, 0.5, 0.4, 26, 5.4, 3.7 }, { "galeB", 3.4, -0.3, -2.6, 23, 4.8, 5.2 } }
	-- seen from behind or in front: three see-through crescents one behind the other, each the sickle's picture, laid down and leaning to the camera.
	-- how far behind the first, how wide, how clear
	local FRONTS = { { 0, 10, 0.4 }, { 5.5, 8.8, 0.5 }, { 11, 7.6, 0.6 } }
	View.Fly.Wind_Gale = function(d)
		local life, k = d.range / d.speed + 1, d.size / 9
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 1)
		local right = d.dir:Cross(Vector3.yAxis)
		right = right.Magnitude > 0.05 and right.Unit or Vector3.xAxis
		local up = right:Cross(d.dir)
		local list = {}
		for i, o in STREAKS do
			local head, tail, b = Instance.new("Attachment"), Instance.new("Attachment"), Instance.new("Beam")
			head.Parent, tail.Parent = host, host
			b.Texture, b.TextureMode, b.TextureLength, b.TextureSpeed = FX.Sheet[o[1]], Enum.TextureMode.Stretch, 1, 0
			b.LightInfluence, b.LightEmission, b.Brightness, b.Color, b.Transparency = 0, 0, 1.5, ColorSequence.new(Color3.new(1, 1, 1)), NumberSequence.new(0)
			b.Attachment0, b.Attachment1, b.FaceCamera, b.Segments, b.ZOffset, b.Parent = head, tail, true, 16, 0.5 + i * 0.1, host -- the top of the picture is its head
			list[i] = { head = head, tail = tail, b = b, o = o }
		end
		local fronts = {}
		for i, o in FRONTS do
			local p = FX.host(CFrame.new(d.from), V3(1, 0.05, 1), life + 1)
			fronts[i] = { p = p, img = sheet(p), o = o }
			p.Parent = host
		end
		local function front(i, s, far, t, stop, clear)
			local x = math.min(far - s.o[1] * k, stop)
			clear = 1 - (1 - clear) * (1 - s.o[3]) * ss(0.5, 4, x)
			s.img.ImageTransparency = clear
			if clear > 0.99 then return end
			local pos, grown = d.from + d.dir * x, 0.4 + 0.6 * ss(0, 11, x)
			local see = workspace.CurrentCamera.CFrame.Position - pos
			see = see.Magnitude > 0.1 and see.Unit or Vector3.yAxis
			local up, a = Vector3.yAxis, math.acos(math.clamp(see.Y, -1, 1))
			local flat = see - up * see.Y
			if a > LEAN and flat.Magnitude > 0.01 then up = up * math.cos(a - LEAN) + flat.Unit * math.sin(a - LEAN) end
			local ahead = d.dir - up * d.dir:Dot(up)
			ahead = ahead.Magnitude > 0.05 and ahead.Unit or d.dir
			local wide = s.o[2] / 0.65 * k * grown -- the crescent fills 0.65 of the picture's width
			s.p.Size = V3(wide * 0.6, 0.05, wide)
			s.p.CFrame = CFrame.fromMatrix(pos - ahead * wide * 0.22, ahead, up)
			local n = math.floor(t * 18 + i * 5) % 16
			s.img.Position = UDim2.fromScale(-(n % 4), -(n // 4))
		end
		local function draw(far, t, stop, gone)
			-- seen along its length a streak gets short: then it is drawn longer, thinner and straighter, so it stays a line and not a leaf
			local see = d.from + d.dir * math.max(far - 10, 0) - workspace.CurrentCamera.CFrame.Position
			local side = see.Magnitude > 0.1 and d.dir:Cross(see.Unit).Magnitude or 1
			local more, sway = 1 + 1.1 * (1 - side), 0.35 * side
			local shown = ss(0.45, 0.75, side) -- from the side only the streaks
			for i, s in fronts do front(i, s, far, t, stop, 1 - (1 - shown) * (1 - gone)) end
			for _, s in list do
				local o = s.o
				local h = math.min(math.max(far + o[4] * k, 0.4), stop)
				local e = math.clamp(far + (o[4] - o[5] * more) * k, 0, h - 0.3)
				local function spot(x)
					local fan = 0.12 + 0.88 * ss(0, 11, x) -- narrow at the hands, soon broad
					return d.dir * x + right * o[2] * k * fan + up * (o[3] * fan + sway * math.sin(x * 0.28 - t * 7 + o[7])) * k
				end
				local a, z = spot(h), spot(e)
				s.head.Position, s.tail.Position = a, z
				s.head.Axis, s.tail.Axis = (a - spot(h - 0.5)).Unit, (spot(e + 0.5) - z).Unit
				local long = h - e
				s.b.CurveSize0, s.b.CurveSize1 = -long / 3, -long / 3
				local wide = o[6] * k * (0.1 + 0.9 * side ^ 1.5) * (0.25 + 0.75 * math.min(1, long / (o[5] * k * 0.7))) * (1 + 0.5 * gone)
				s.b.Width0, s.b.Width1 = wide, wide
				local clear = 1 - (1 - 0.6 * (1 - shown)) * (1 - gone)
				if math.abs(clear - (s.clear or 0)) > 0.02 then s.clear, s.b.Transparency = clear, NumberSequence.new(clear) end
			end
		end
		draw(0, 0, math.huge, 0)
		FX.sound(d.from, "gustGo", 0.9, 0.7)
		local far, goal, stopped, moving = 0, nil, false, nil
		local me = { from = d.from, dir = d.dir, speed = d.speed, wide = d.size / 2 + 3, far = function() return far end }
		flights[me] = true
		local function finish(at)
			FX.stop(moving)
			flights[me] = nil
			local free, t0 = at > d.range - 3, far / d.speed
			-- at the end of its reach it thins out as it goes; against a wall it runs up and is gone
			FX.run(free and 0.3 or 0.22, 0, function(x, t)
				draw(at + d.speed * (free and 0.7 or 1) * t, t0 + t, free and math.huge or at, x)
			end, function() host:Destroy() end)
			if not free then FX.sound(d.from + d.dir * at, "gustHit", 0.5, 0.8) end
		end
		moving = FX.run(life, 0, function(_, t)
			far = math.min(d.speed * t, goal or d.range)
			if goal and far >= goal then return finish(goal) end
			draw(far, t, math.huge, 0)
		end, function() flights[me] = nil end)
		return { stop = function(e)
			if stopped then return end
			stopped = true
			local reach = e.at and (e.at - d.from):Dot(d.dir) or far
			if reach - far > 0.5 and reach - far < d.speed * 0.25 then goal = reach else finish(math.abs(reach - far) < 4 and far or reach) end
		end }
	end
	View.Hit.Wind_Gale = function(d)
		FX.sound(d.at, "gustHit", 0.45, 0.85)
		FX.shake(d.at, 0.2, 0.2)
	end
end
