-- KuraiFire10 2026-12-24: FIRE, the great ball, after the owner's reference clip, in layers: the head (from the side, or the round ball), a torn tail from an
-- own fire simulation laid over its back, and the hit in 30 moments over two sheets. Plus a few sparks, a little dark smoke, one lamp.
-- One body, one burst. No marks, cracks or rings on the floor. Pictures: vfx-models/elemental-3d/fire_v10.py (head, ball, hit) and tools/vfx/warp-fire/tail_v10.py (tail).
local Debris = game:GetService("Debris")
return function(View)
	local FX, Kit = View.FX, View.Kit
	local V3, C = Vector3.new, Color3.fromRGB
	local WIDE = Vector2.new(180, 180)
	FX.Sheet.f9side, FX.Sheet.f9smoke, FX.Sheet.f9glow = "rbxassetid://107114684961607", "rbxassetid://128330263831238", "rbxassetid://116708927256421"
	FX.Sheet.f10head, FX.Sheet.f10ball, FX.Sheet.f10tail = "rbxassetid://93558348760453", "rbxassetid://101278764574956", "rbxassetid://95542936590914"
	FX.Sheet.f10hitA, FX.Sheet.f10hitB = "rbxassetid://126167629714075", "rbxassetid://75630079124093"
	FX.Sheet.f10hitC = "rbxassetid://104369000034402" -- KuraiFire10b: the burn-out
	-- KuraiFireReal 2026-12-25: real recordings from the Creator Store (Pro Sound Effects). Film: progress/jutsu/fireball-v12-real-sound.mp4
	FX.Sound.ballIn, FX.Sound.ballGo, FX.Sound.ballFly, FX.Sound.ballHit = 9114445674, 9114442751, 9112825494, 9114429501
	-- KuraiZonito 2026-12-25: sparks and lingering smoke from the ZonitoVisuals library (origin: vfx-textures/zonito/used.md)
	FX.Sheet.zspark, FX.Sheet.zfog = "rbxassetid://16879603071", "rbxassetid://16509877465"
	local HOT = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(255, 238, 200)), ColorSequenceKeypoint.new(0.18, C(255, 176, 78)), ColorSequenceKeypoint.new(0.38, C(236, 104, 36)), ColorSequenceKeypoint.new(1, C(120, 40, 20)) })
	local LAMP, HALO = C(255, 158, 84), C(255, 116, 36)
	local LAID = NumberRange.new(-90) -- pictures along the flight lie on their side
	local BODY = 1.5 -- brightness the pictures were made for
	local BIG = 1.22 -- the ball as drawn, against the size in the book
	local UNIT = 1 / 3.5 -- the pictures were drawn in units; the ball is three and a half of them wide
	local RATE = 17.9 -- pictures a second of the looping fire
	local flatOn = Kit.flatOn

	local function key(...)
		local list = {}
		for _, k in { ... } do table.insert(list, NumberSequenceKeypoint.new(k[1], k[2])) end
		return NumberSequence.new(list)
	end
	local function light(parent, bright, range)
		local l = Instance.new("PointLight")
		l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = LAMP, range or 9, bright, false, parent
		return l
	end
	View.fireLight = light
	-- the lamp has to beat the sun by day; after dark a third of it is enough
	local function lamp() local t = game:GetService("Lighting").ClockTime return (t > 6.2 and t < 17.8) and 1 or 0.35 end
	-- one big burning shape: kind, how wide its whole picture is, seconds, pictures a second (nil = the whole strip once over its life). An emitter's Size is half the width it draws.
	local function shape(host, kind, wide, life, rate, z)
		local e = FX.dust(host, kind, { fire = 1, life = { life, life }, speed = { 0, 0 }, size = { wide / 2, wide / 2 }, turn = 0, roll = 0, drag = 0, spread = Vector2.zero, z = z })
		e.LightEmission, e.Brightness, e.Transparency = 0, BODY, NumberSequence.new(0)
		e.FlipbookBlendFrames = true -- the moments melt into each other
		e.Orientation = Enum.ParticleOrientation.FacingCameraWorldUp -- KuraiSolidLook: the usual way goes see-through where it touches a body
		if rate then e.FlipbookMode, e.FlipbookFramerate, e.FlipbookStartRandom = Enum.ParticleFlipbookMode.Loop, NumberRange.new(rate), true end
		return e
	end
	-- a soft round light, added to what is behind it
	local function glow(host, color, wide, life, clear, bright, z)
		local at = Instance.new("Attachment") -- locked pictures only travel along inside an attachment
		at.Parent = host
		local e = Instance.new("ParticleEmitter")
		e.Texture, e.Color, e.Lifetime, e.Speed = FX.Sheet.f9glow, ColorSequence.new(color), NumberRange.new(life), NumberRange.new(0)
		e.Size = typeof(wide) == "NumberSequence" and wide or NumberSequence.new(wide / 2)
		e.Transparency = typeof(clear) == "NumberSequence" and clear or NumberSequence.new(clear)
		e.LightEmission, e.LightInfluence, e.Brightness, e.ZOffset = 1, 0, bright, z
		e.LockedToPart, e.Rate, e.Enabled, e.Parent = true, 0, false, at
		return e
	end
	local function sparks(host, life, speed, size)
		local e = FX.flecks(host, { life = life, speed = speed, size = size, spread = WIDE, drag = 2, pull = V3(0, -7, 0) })
		e.LightEmission, e.Brightness, e.ZOffset = 1, 4, 3
		-- KuraiZonito: a streak that breaks into beads. Its strip has eight moments and eight empty ones, so it lives twice as long to be seen just as long
		e.Texture, e.FlipbookLayout, e.FlipbookMode = FX.Sheet.zspark, Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
		e.Lifetime, e.Rotation, e.Squash, e.Color = NumberRange.new(life[1] * 1.9, life[2] * 1.9), LAID, NumberSequence.new(0), HOT
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, size * 2.4, size * 0.96), NumberSequenceKeypoint.new(1, size * 1.92, size * 0.72) })
		return e
	end
	-- Below some 16 pictures a second Roblox plays a particle's strip and curves too slowly, yet takes it away on time: a fire would vanish at its
	-- biggest. So what has to burn out is faded by the clock (FX.run), and its strip runs faster by just as much.
	local seen, pace = 0, 1 / 60
	local function watch()
		local now = tick()
		if now - seen < 0.004 then return end -- several balls in one frame count once
		if now - seen < 0.5 then pace += (now - seen - pace) * 0.4 end
		seen = now
	end
	-- thin dark smoke, torn into threads (KuraiZonito). The strip fades by itself; the clock only closes the very end
	local function smoke(host, wide, life, clear, z)
		local e = shape(host, "zfog", wide, life, nil, z)
		e.Color, e.LightInfluence, e.Brightness = ColorSequence.new(C(50, 50, 55)), 1, 1
		e.Transparency, e.Rotation, e.Acceleration = NumberSequence.new(1), NumberRange.new(-180, 180), V3(0, 3, 0)
		FX.run(life, 0, function(q) e.Transparency = NumberSequence.new(1 - (1 - clear) * FX.ss(0, 0.22, q) * (1 - FX.ss(0.8, 1, q))) end)
		e.Size = key({ 0, wide * 0.63 }, { 1, wide * 1.155 })
		return e
	end
	-- the picture stands up along the up axis of the attachment it sits in
	local function along(e)
		e.Orientation, e.Speed, e.Rotation, e.LockedToPart = Enum.ParticleOrientation.VelocityParallel, NumberRange.new(0.02), LAID, true
	end
	---------------------------------------------------------------- the breath in: a small ball lights up at the mouth and grows
	View.Charge.Fire_Ember = function(d)
		local head, root = d.char:FindFirstChild("Head"), d.char:FindFirstChild("HumanoidRootPart")
		if not head or not root then return end
		local mouth = function() return head.Parent and (head.CFrame * CFrame.new(0, -0.15, -1.5)).Position or root.Position + V3(0, 1.5, 0) end
		local host = FX.host(CFrame.new(mouth()), Vector3.one * 0.2, d.time + 0.6)
		local life = d.time + 0.08
		local e = shape(host, "f10ball", 1, life, RATE, 0.6)
		e.LockedToPart, e.Size = true, key({ 0, 0.1 }, { 0.25, 0.6 }, { 0.85, 1.5 }, { 1, 2 })
		e:Emit(1)
		glow(host, HALO, key({ 0, 0.2 }, { 1, 3.2 }), life, 0.55, 1, 0.5):Emit(1)
		local l = light(host, 0, 12)
		FX.sound(head.Position, "ballIn", 2.2, 1, 0.33, 0.65, 0.1) -- KuraiFireReal: it catches fire at the mouth and burns on until the ball has left
		FX.run(d.time, 0, function(q)
			host.CFrame = CFrame.new(mouth())
			l.Brightness = 1.8 * lamp() * q * q
		end, function() l:Destroy() end)
	end

	---------------------------------------------------------------- the ball
	View.Fly.Fire_Ember = function(d)
		local life = d.range / d.speed + 1
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 3)
		local across, swell = d.size * BIG, math.min(0.16 / life, 0.4)
		local U = across * UNIT
		-- wide: whole picture in units, back: how far its middle lies behind the ball's middle
		local parts = {}
		for k, o in { { "f10head", 7.4, 0.55, 2 }, { "f10ball", 5.6, 0, 2.05 }, { "f10tail", 8.8, 2.8, 3 } } do
			local at = Instance.new("Attachment")
			at.Parent = host
			local e = shape(at, o[1], o[2] * U, life, RATE, o[4])
			if k == 2 then e.LockedToPart = true else along(e) end
			e.Size = key({ 0, o[2] * U * 0.2 }, { swell, o[2] * U * 0.5 }, { 1, o[2] * U * 0.5 })
			parts[k] = { at = at, e = e, wide = o[2] * U, back = o[3] * U, clear = -1, z = o[4] }
		end
		local tail = parts[3]
		local grown = 0.4 -- (the pictures start at the same share) it swells for a moment: the ball stays where it is while the picture grows
		-- side on: head and tail. Turning away the head becomes the round ball and the tail shortens by itself; right from behind only the ball is left
		local function face(pos)
			local see = pos - workspace.CurrentCamera.CFrame.Position
			see = see.Magnitude > 0.1 and see.Unit or d.dir
			local right = d.dir:Cross(see)
			right = right.Magnitude > 0.02 and right.Unit or Vector3.xAxis
			local on = d.dir:Dot(see)
			local q, f = FX.ss(0.3, 0.5, math.abs(on)), FX.ss(0.87, 0.97, math.abs(on))
			local z = on > -0.5 and 3 or 1 -- coming at you the tail hides behind the ball
			if z ~= tail.z then tail.z, tail.e.ZOffset = z, z end
			for k, v in parts do
				if k ~= 2 then v.at.CFrame = CFrame.fromMatrix(d.dir * -v.back * grown, right, d.dir) end
				-- the ball comes up before the head goes, so the sky never shines through
				local clear = k == 1 and FX.ss(0.5, 1, q) or k == 2 and 1 - FX.ss(0, 0.5, q) or f
				if math.abs(clear - v.clear) > 0.02 or clear % 1 == 0 and clear ~= v.clear then
					v.clear, v.e.Transparency = clear, NumberSequence.new(clear)
				end
			end
		end
		face(d.from)
		for _, v in parts do v.e:Emit(1) end
		local full = across * 0.5
		local halo = glow(host, HALO, key({ 0, full }, { swell, full * 2.4 }, { 1, full * 2.4 }), life, 0.8, 1, 1)
		halo:Emit(1)
		local bits = sparks(host, { 0.3, 0.55 }, { 2, 6 }, 0.1)
		local l = light(host, 1.2 * lamp(), across * 4.5)
		FX.sound(d.from, "ballGo", d.size > 3 and 1.1 or 0.6, d.size > 3 and 1 or 1.3, 0.26, 0.45, 0.1) -- KuraiFireReal
		local roar = Instance.new("Sound") -- KuraiFireSound: the roar flies along with the ball and dies away in the hit
		roar.SoundId, roar.Looped, roar.Volume = "rbxassetid://" .. FX.Sound.ballFly, true, 0
		roar.PlaybackSpeed, roar.TimePosition = d.size > 3 and 1 or 1.3, 1 + math.random() * 29 -- KuraiFireReal: anywhere in the 36 s of fire
		roar.RollOffMinDistance, roar.RollOffMaxDistance, roar.RollOffMode = 14, 160, Enum.RollOffMode.InverseTapered
		roar.Parent = host
		roar:Play()
		FX.Tween(roar, 0.15, { Volume = d.size > 3 and 1.2 or 0.65 })
		local gone, last = 0, d.from

		-- KuraiFireStays 2026-12-24 (owner: it must not vanish when it hits): the same fire stays where it hit. Its tail runs into it while the burst
		-- swells out of it, then it tears open, burns out and leaves thin smoke. At the end of its range it burns out the same way, only small and quiet.
		local spent = false
		local f = Kit.flight(d, life, function(at, t)
			watch()
			grown = 0.4 + 0.6 * math.min((t or 1) / (swell * life), 1)
			host.CFrame = CFrame.new(at)
			face(at)
			gone += (at - last).Magnitude
			last = at
			if gone > across then -- a spark for every ball's length it flies
				gone -= across
				bits:Emit(1)
			end
		end, function(at)
			host.CFrame = CFrame.new(at)
			local from, bright = grown, l.Brightness
			FX.Tween(roar, 0.22, { Volume = 0 })
			local peak = spent and bright or bright * 1.8
			FX.run(0.26, 0, function(q)
				grown = from * (1 - 0.5 * q)
				face(at)
				for _, v in parts do
					v.e.Size = NumberSequence.new(v.wide * 0.5 * grown)
					v.e.Transparency = NumberSequence.new(1 - (1 - math.max(v.clear, 0)) * (1 - FX.ss(0.35, 1, q)))
				end
			end, function()
				for _, v in parts do v.e:Destroy() end
			end)
			FX.run(1.4, 0, function(_, t) -- glow and lamp go out together with the fire (KuraiFire10b: a last weak shine for as long as it burns out)
				local q = math.min(t / 0.9, 1)
				halo.Transparency = NumberSequence.new(0.8 + 0.2 * FX.ss(0.1, 0.8, q))
				l.Brightness = q < 0.08 and bright + (peak - bright) * q / 0.08 or peak * math.max(1 - FX.ss(0.08, 1, q), 0.14 * (1 - FX.ss(0.7, 1.4, t)))
			end, function()
				halo:Destroy()
				l:Destroy()
			end)
			Debris:AddItem(host, 1.8)
			View.burst(at, d.dir, d.size, spent)
		end)
		return { stop = function(e)
			spent = not e.hit and (e.quiet or e.at and (e.at - d.from).Magnitude > d.range - 3) or false
			f.stop(e)
		end }
	end

	-- SCATTERING SPARKS: three of them, half as big, one after the other
	View.Charge.Fire_Sparks, View.Fly.Fire_Sparks = View.Charge.Fire_Ember, View.Fly.Fire_Ember

	---------------------------------------------------------------- the burst: swells out of the ball, tears open into tongues, burns out into thin smoke. Nothing stays on the floor.
	-- spent: nothing was hit, the ball has only come to its end
	function View.burst(pos, dir, size, spent)
		local _, ground = flatOn(pos)
		local small = size < 3 or spent
		local across = size * BIG
		local wide = across * UNIT * 13.2 * (spent and 0.6 or small and 0.85 or 1)
		local mid = pos + V3(0, wide * 0.087, 0) -- the fire rises: its picture stands a little higher than the hit
		if mid.Y > ground.Y - 3 and mid.Y < ground.Y + wide * 0.3 then mid = V3(pos.X, ground.Y + wide * 0.3, pos.Z) end
		if spent then mid += dir * 2 end
		local host = FX.host(CFrame.new(pos), Vector3.one * 0.3, 2.6)
		FX.run(0.35, 0, function(q) host.CFrame = CFrame.new(pos:Lerp(mid, FX.out(q))) end) -- it starts exactly where the ball is
		-- thirty moments over two sheets; the second starts with the last two of the first and takes over there
		-- KuraiFire10b 2026-12-24 (owner: "it just goes from red flames to nothingness too quick"): from moment 25 a third sheet, 16 slower moments in which
		-- the fire itself tears into ever smaller dark red shreds and goes out. Only the thin smoke that is left then fades. From hit to gone: 1.43 seconds
		local speed, step = 1 / math.clamp(1 / (pace * 16), 0.25, 1), 0.94 / 30
		for k, o in { { "f10hitA", 0, 15.2, step }, { "f10hitB", 14, 12.2, step }, { "f10hitC", 25, 20.6, 0.042 } } do
			local a = shape(host, o[1], wide, 1.05, speed / o[4], 3 + k * 0.1)
			a.FlipbookStartRandom, a.LockedToPart, a.Transparency, a.Size = false, true, NumberSequence.new(1), NumberSequence.new(wide / 2)
			local lasts = o[3] * step
			FX.run(lasts, o[2] * step, function(q, t)
				local on = FX.ss(0, k == 1 and 0.05 or step, t)
				if k == 3 then on *= 1 - FX.ss(0.8, 1, q) elseif t > lasts - step * 0.3 then on = 0 end
				if not a:GetAttribute("Lit") then a:SetAttribute("Lit", true) a:Emit(1) end
				a.Transparency = NumberSequence.new(1 - on)
			end, function() a:Destroy() end)
		end
		if not spent then
			glow(host, C(255, 214, 140), key({ 0, wide * 0.2 }, { 1, wide * 0.36 }), 0.14, key({ 0, 0.35 }, { 0.3, 0.3 }, { 1, 1 }), 1.2, 4):Emit(1)
			sparks(host, { 0.35, 0.85 }, { 16, 34 }, 0.16):Emit(small and 4 or 11)
			FX.shake(pos, small and 0.15 or 0.35, 0.25)
		end
		FX.run(0.45, 0, function() end, function()
			if host.Parent then smoke(host, wide * 0.55, small and 1.2 or 1.75, 0.1, 2):Emit(1) end
		end)
		-- KuraiFireReal: softer and lower (owner, 2026-12-25); silent at 1.43 s, together with the fire
		FX.sound(pos, "ballHit", spent and 0.18 or small and 0.39 or 0.7, small and 1.14 or 0.88, 1.72, 0.7, 0.73)
	end

	---------------------------------------------------------------- whoever burns: a few small flames on the body, for as long as it burns (DamageService sends it)
	function View.burn(d)
		local body = d.char and (d.char:FindFirstChild("Torso") or d.char:FindFirstChild("UpperTorso"))
		local marks = d.char and d.char:FindFirstChild("Effects")
		if not body or not marks then return end
		local host = FX.host(CFrame.new(body.Position), V3(1.7, 2.4, 0.9), d.time + 1.5)
		local wide = 2.7
		local e = shape(host, "f9side", wide, 0.6, 24, 1.3)
		e.Orientation, e.LockedToPart, e.Rotation = Enum.ParticleOrientation.FacingCameraWorldUp, true, NumberRange.new(-9, 9)
		e.Shape, e.ShapeStyle, e.Lifetime = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume, NumberRange.new(0.45, 0.75)
		e.Size, e.Transparency = key({ 0, wide * 0.12 }, { 0.3, wide * 0.5 }, { 1, wide * 0.2 }), key({ 0, 0 }, { 0.7, 0 }, { 1, 1 })
		e.Rate, e.Enabled = 6, true
		local l = light(host, 0.8)
		local fire
		fire = FX.run(d.time, 0, function(_, t)
			host.CFrame = CFrame.new(body.Position)
			if body.Parent and (t < 0.4 or marks:FindFirstChild("Burn")) then return end
			FX.stop(fire)
		end, function()
			e.Enabled = false
			l:Destroy()
		end)
	end
end