-- KuraiRealFire 2026-12-25 (SmexyWaffles: "make them extremely realistic", "use real life fire"): Tongue of Flame and Scattering Sparks out of filmed fire.
-- Pictures: vfx-models/elemental-3d/fire-new/cut.py; where the film comes from: vfx-textures/real-fire/SOURCE.md. Many small flames, each a moving picture of real fire, so it has depth from
-- every side. The Fireball (InkFire) is not touched. No marks on the floor (owner). The server decides who is hit.
return function(View)
	local FX, Kit = View.FX, View.Kit
	local V3, C = Vector3.new, Color3.fromRGB
	FX.Sheet.rball, FX.Sheet.rlickA = "rbxassetid://79438892416507", "rbxassetid://121518193009546" -- a fireball that opens and burns out; tongues of flame, up = the way they blow
	FX.Sheet.rlickB, FX.Sheet.rember = "rbxassetid://116710955919138", "rbxassetid://90280048546803" -- more tongues; a cloud of embers
	-- KuraiFlameSound 2026-12-25 (SmexyWaffles: "more flame like and less wooshy"): Pro Sound Effects from the Creator Store. crackle: Fireplace, Crackly, Constant Burning Flame 2 (36 s);
	-- body: Lava Fire, Deep Rumbling, Sprinkling Crackles 1 (36 s). The launch and the roar of the Fireball, which are whooshes, are not used here.
	FX.Sound.crackle, FX.Sound.body = 9112780438, 9112822944
	local function anywhere() return 1 + math.random() * 30 end
	-- the crackle is high and dry: less bass, more top (the last argument of FX.sound does the same for single sounds)
	local DRY = -11
	local function dry(sound)
		local eq = Instance.new("EqualizerSoundEffect")
		eq.LowGain, eq.MidGain, eq.HighGain, eq.Parent = DRY, 0, -DRY / 2, sound
	end
	local FACE, ALONG = Enum.ParticleOrientation.FacingCamera, Enum.ParticleOrientation.VelocityParallel
	local BALL = Enum.ParticleEmitterShape.Sphere
	local ROUND, LAID = NumberRange.new(-180, 180), NumberRange.new(-98, -82) -- along the flight a picture has to be turned a quarter to stand up
	local LAMP, GOLD = C(255, 150, 72), C(255, 214, 168)

	local function key(...)
		local list = {}
		for _, k in { ... } do table.insert(list, NumberSequenceKeypoint.new(k[1], k[2], k[3] or 0)) end
		return NumberSequence.new(list)
	end
	local function range(t) return NumberRange.new(t[1], t[2]) end
	-- one kind of filmed flame. o: life, speed, size (keys, half the width it draws), along = it blows the way it flies, spread degrees, drag, pull, glow 0..1, bright, z, lock, shape, clear
	local function flame(parent, kind, o)
		local e = Instance.new("ParticleEmitter")
		e.Texture, e.FlipbookLayout, e.FlipbookMode, e.FlipbookBlendFrames = FX.Sheet[kind], Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot, true
		e.Lifetime, e.Speed, e.Size = range(o.life), range(o.speed), key(table.unpack(o.size))
		e.Orientation, e.Rotation = o.along and ALONG or FACE, o.along and LAID or ROUND
		e.RotSpeed = o.along and NumberRange.new(0) or NumberRange.new(-50, 50)
		e.LightInfluence, e.LightEmission, e.Brightness = 0, o.glow or 0.04, o.bright or 1.05 -- brighter than this and the film burns out to plain white
		e.Transparency, e.Color = o.clear or NumberSequence.new(0), ColorSequence.new(o.tint or C(255, 236, 214))
		e.SpreadAngle, e.Drag, e.Acceleration, e.ZOffset = Vector2.new(o.spread or 0, o.spread or 0), o.drag or 0, o.pull or Vector3.zero, o.z or 0
		e.LockedToPart = o.lock or false
		e.Shape, e.ShapeStyle = o.shape or Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
		e.EmissionDirection = Enum.NormalId.Front
		if o.lock then -- locked pictures only travel along inside an attachment
			local at = Instance.new("Attachment")
			at.Parent = parent
			parent = at
		end
		e.Rate, e.Enabled, e.Parent = o.rate or 0, o.rate ~= nil, parent
		return e
	end
	-- single glowing sparks that fly, fall and go out
	local function sparks(parent, o)
		local e = FX.flecks(parent, { life = o.life, speed = o.speed, size = o.size, spread = Vector2.new(o.spread, o.spread), drag = 1.6, pull = o.pull or V3(0, -14, 0) })
		e.LightEmission, e.Brightness, e.EmissionDirection = 1, 5, Enum.NormalId.Front
		if o.rate then e.Rate, e.Enabled = o.rate, true end
		return e
	end
	-- thin dark smoke after the fire
	local function smoke(parent, o)
		local e = flame(parent, "zfog", { life = o.life, speed = o.speed, size = o.size, spread = o.spread or 180, drag = 2, pull = V3(0, 5, 0), glow = 0, bright = 1, z = -0.5, clear = key({ 0, 1 }, { 0.25, 0.72 }, { 0.7, 0.8 }, { 1, 1 }) })
		e.Color, e.LightInfluence = ColorSequence.new(C(46, 44, 46)), 1
		return e
	end
	-- the light of a fire is never still
	local function flicker(t, seed) return 0.8 + 0.35 * math.noise(t * 11, seed) + 0.2 * math.noise(t * 27, seed + 9) end
	local function day() local t = game:GetService("Lighting").ClockTime return (t > 6.2 and t < 17.8) and 1 or 0.5 end
	local function lamp(parent, reach)
		local l = Instance.new("PointLight")
		l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = LAMP, reach, 0, false, parent
		return l
	end

	---------------------------------------------------------------- the breath in: fire catches at the mouth and is held there
	local mouths = {} -- the breath in tells whose mouth it is
	local function gather(d, big)
		local head, root = d.char:FindFirstChild("Head"), d.char:FindFirstChild("HumanoidRootPart")
		if not head or not root then return end
		table.insert(mouths, { head = head, till = os.clock() + d.time + 1.5 })
		local function at() return head.CFrame * CFrame.new(0, -0.15, -1.15) end
		local host = FX.host(at(), V3(0.35, 0.3, 0.35), d.time + 1)
		local up = FX.host(CFrame.new(at().Position) * CFrame.Angles(math.pi / 2, 0, 0), V3(0.4, 0.4, 0.2), d.time + 1)
		local licks = flame(up, "rlickB", { rate = 26, life = { 0.2, 0.32 }, speed = { 2, 4 }, size = { { 0, 0.15 * big }, { 0.4, 0.62 * big, 0.12 }, { 1, 0.3 * big } }, along = true, spread = 14, z = 0.6 })
		local core = flame(host, "rball", { tint = GOLD, rate = 12, life = { 0.24, 0.34 }, speed = { 0, 0.3 }, size = { { 0, 0.3 * big }, { 1, 0.62 * big } }, lock = true, z = 0.5 })
		local bits = sparks(up, { rate = 16, life = { 0.25, 0.5 }, speed = { 3, 7 }, size = 0.07, spread = 40, pull = V3(0, 4, 0) })
		local l, seed = lamp(host, 11), math.random() * 99
		FX.sound(head.Position, "crackle", 7, 1.15, anywhere(), d.time, 0.35, d.time * 0.7, DRY)
		FX.run(d.time, 0, function(q, t)
			if not head.Parent then return end
			host.CFrame = at()
			up.CFrame = CFrame.new(at().Position) * CFrame.Angles(math.pi / 2, 0, 0)
			l.Brightness = 0.8 * day() * q * flicker(t, seed)
		end, function()
			licks.Enabled, core.Enabled, bits.Enabled = false, false, false
			l:Destroy()
		end)
	end
	View.Charge.Fire_Tongue = function(d) gather(d, 1) end
	View.Charge.Fire_Sparks = function(d) gather(d, 0.8) end
	local function mouthOf(from)
		for i = #mouths, 1, -1 do
			local m = mouths[i]
			if os.clock() > m.till or not m.head.Parent then
				table.remove(mouths, i)
			elseif (m.head.Position - from).Magnitude < 8 then
				table.remove(mouths, i)
				return m.head
			end
		end
	end

	---------------------------------------------------------------- TONGUE OF FLAME: a breath of burning gas. It pours out of the mouth for a moment, opens on its way, and burns out in the air.
	local POUR, LAST = 0.42, 1.5 -- seconds it pours; until the last smoke is gone
	-- how far the fire can go: a wall holds it, people do not
	local params
	local function free(from, way)
		params = params or RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		params.FilterDescendantsInstances = { workspace:FindFirstChild("Alive"), FX.Home }
		local hit = workspace:Raycast(from, way, params)
		return hit and hit.Distance or way.Magnitude
	end
	View.Fly.Fire_Tongue = function(d)
		local dir = d.dir.Unit
		local head = mouthOf(d.from)
		local function mouth() return head and head.Parent and (head.CFrame * CFrame.new(0, -0.15, -0.75)).Position or d.from - dir * 2.4 end
		local far = d.from + dir * d.range
		dir = (far - mouth()).Unit
		local full = (far - mouth()).Magnitude
		local reach = math.clamp(free(mouth(), dir * full) / full, 0.2, 1)
		local k = full / 20 * reach -- everything was set for twenty studs
		local w = 0.55 + 0.45 * reach
		local host = FX.host(CFrame.lookAt(mouth(), mouth() + dir), V3(0.3, 0.3, 0.3), LAST + 0.6)
		local on = {
			flame(host, "rlickA", { rate = 27, life = { 0.42, 0.6 }, speed = { 37 * k, 46 * k }, size = { { 0, 0.3 }, { 0.3, 1.15 * w, 0.15 }, { 0.7, 2.1 * w, 0.35 }, { 1, 2.4 * w, 0.4 } }, along = true, spread = 7, drag = 1.3, pull = V3(0, 5, 0), z = 0.4 }),
			flame(host, "rlickB", { rate = 27, life = { 0.4, 0.58 }, speed = { 34 * k, 45 * k }, size = { { 0, 0.3 }, { 0.3, 1.1 * w, 0.15 }, { 0.7, 2 * w, 0.35 }, { 1, 2.2 * w, 0.4 } }, along = true, spread = 8, drag = 1.3, pull = V3(0, 5, 0), z = 0.5 }),
			-- billows, round from every side: they fill the stream and are all there is when you look along it
			flame(host, "rball", { tint = GOLD, rate = 17, life = { 0.5, 0.68 }, speed = { 30 * k, 40 * k }, size = { { 0, 0.35 }, { 0.35, 1.3 * w, 0.15 }, { 1, 2.3 * w, 0.4 } }, spread = 6, drag = 1.3, pull = V3(0, 7, 0) }),
			flame(host, "rember", { rate = 7, life = { 0.45, 0.62 }, speed = { 26 * k, 36 * k }, size = { { 0, 0.5 }, { 1, 2.6 * w } }, spread = 7, drag = 1.5, pull = V3(0, 6, 0), glow = 0.5, bright = 1.5, z = 1 }),
			sparks(host, { rate = 55, life = { 0.4, 0.9 }, speed = { 16 * k, 42 * k }, size = 0.085, spread = 13, pull = V3(0, -5, 0) }),
		}
		local mid = FX.host(CFrame.new(mouth() + dir * 6 * k), Vector3.one * 0.2, LAST + 0.6)
		local l, seed = lamp(mid, 24), math.random() * 99
		local near = lamp(host, 10)
		FX.sound(mouth() + dir * 3 * k, "body", 1.8, 1.5, anywhere(), POUR, 0.7, 0.07, -5)
		for i = 1, 2 do -- two fires at once: denser
			FX.sound(mouth() + dir * (3 + 4 * i) * k, "crackle", 9, 0.85 + 0.3 * i, anywhere(), POUR + 0.3, 0.9, 0.05, DRY)
		end
		FX.shake(mouth(), 0.12, 0.3)
		local poured = false
		FX.run(LAST, 0, function(_, t)
			if t < POUR then
				local m = mouth()
				host.CFrame = CFrame.lookAt(m, m + dir)
			elseif not poured then
				poured = true
				for _, e in on do e.Enabled = false end
			end
			local burn = math.min(1, t / 0.12) * (1 - FX.ss(POUR + 0.1, POUR + 0.6, t))
			mid.CFrame = CFrame.new(host.Position + dir * math.min(4 + 26 * t, 13) * k)
			l.Brightness = 1.15 * day() * burn * flicker(t, seed)
			near.Brightness = 0.6 * day() * math.min(1, t / 0.06) * (1 - FX.ss(POUR - 0.05, POUR + 0.1, t)) * flicker(t, seed + 5)
		end)
		-- what is left over: a little smoke where the fire was
		task.delay(POUR + 0.05, function()
			local cloud = FX.host(CFrame.lookAt(host.Position + dir * 10 * k, host.Position + dir * 11 * k), V3(1.5, 1.5, 9 * k), 1.8)
			smoke(cloud, { life = { 0.8, 1.2 }, speed = { 1, 3 }, size = { { 0, 1.2 * w }, { 1, 2.8 * w, 0.4 } } }):Emit(5)
		end)
		return { stop = function() end } -- it burns out by itself; a wall has already been seen to
	end

	---------------------------------------------------------------- SCATTERING SPARKS: three burning shots out of one breath. Each drags real flames and embers behind it and bursts into a small fireball.
	View.Fly.Fire_Sparks = function(d)
		local life = d.range / d.speed + 1
		local s = d.size / 2.1
		local host = FX.host(CFrame.lookAt(d.from, d.from - d.dir), V3(0.5, 0.5, 0.4) * s, life + 2) -- it looks back: its flames blow that way
		local on = {
			flame(host, "rball", { tint = GOLD, rate = 18, life = { 0.2, 0.28 }, speed = { 0, 0.5 }, size = { { 0, 0.62 * s }, { 1, 0.95 * s, 0.1 } }, lock = true, z = 0.6 }),
			flame(host, "rlickB", { rate = 34, life = { 0.18, 0.28 }, speed = { 6, 10 }, size = { { 0, 0.75 * s }, { 0.5, 1.15 * s, 0.15 }, { 1, 0.6 * s } }, along = true, lock = true, spread = 7, z = 0.8 }),
			flame(host, "rlickA", { rate = 46, life = { 0.2, 0.4 }, speed = { 2, 7 }, size = { { 0, 0.8 * s }, { 0.35, 0.95 * s, 0.2 }, { 1, 0.3 * s } }, along = true, spread = 12, pull = V3(0, 5, 0), z = 0.3 }),
			flame(host, "rember", { rate = 14, life = { 0.35, 0.6 }, speed = { 1, 4 }, size = { { 0, 0.5 * s }, { 1, 1.1 * s } }, spread = 25, glow = 0.5, bright = 1.5, z = 1 }),
			sparks(host, { rate = 34, life = { 0.3, 0.75 }, speed = { 3, 12 }, size = 0.08, spread = 30 }),
		}
		local l, seed = lamp(host, 13), math.random() * 99
		local burning = Instance.new("Sound") -- it crackles along with the shot
		burning.SoundId, burning.Looped, burning.Volume = "rbxassetid://" .. FX.Sound.crackle, true, 7
		burning.PlaybackSpeed, burning.TimePosition = 1.25 + math.random() * 0.2, anywhere()
		burning.RollOffMinDistance, burning.RollOffMaxDistance, burning.RollOffMode, burning.Parent = 14, 160, Enum.RollOffMode.InverseTapered, host
		dry(burning)
		burning:Play()
		FX.sound(d.from, "body", 0.5, 1.7, anywhere(), 0.1, 0.25, 0.03, -5)
		local spent = false
		local f = Kit.flight(d, life, function(at, t)
			host.CFrame = CFrame.lookAt(at, at - d.dir)
			l.Brightness = 0.7 * day() * flicker(t or 0, seed)
		end, function(at)
			for _, e in on do
				e.Enabled = false
				if e.LockedToPart then e:Clear() end
			end
			l:Destroy()
			FX.Tween(burning, 0.15, { Volume = 0 })
			View.realBurst(at, d.dir, s, spent)
			game:GetService("Debris"):AddItem(host, 1)
		end)
		return { stop = function(e)
			spent = not e.hit and (e.quiet or e.at and (e.at - d.from).Magnitude > d.range - 3) or false
			f.stop(e)
		end }
	end

	-- a small real fireball: it opens, licks out to all sides, throws embers, burns out from its dark places and leaves thin smoke. spent: nothing was hit, it only goes out
	function View.realBurst(at, dir, s, spent)
		local g = s * (spent and 0.62 or 1)
		local host = FX.host(CFrame.lookAt(at, at + V3(0, 1, 0.01)), V3(0.7, 0.7, 0.7) * g, 2.6)
		flame(host, "rball", { tint = GOLD, life = { 0.6, 0.78 }, speed = { 0, 1.5 }, size = { { 0, 1.0 * g }, { 0.25, 2.0 * g, 0.1 }, { 1, 2.7 * g, 0.2 } }, spread = 180, pull = V3(0, 5, 0), z = 1.2 }):Emit(1)
		flame(host, "rlickA", { life = { 0.3, 0.52 }, speed = { 5 * g, 12 * g }, size = { { 0, 0.5 * g }, { 0.4, 1.2 * g, 0.2 }, { 1, 0.9 * g } }, along = true, spread = 75, drag = 3, pull = V3(0, 9, 0), z = 1.4 }):Emit(spent and 3 or 6)
		flame(host, "rlickB", { life = { 0.35, 0.6 }, speed = { 4 * g, 9 * g }, size = { { 0, 0.5 * g }, { 0.4, 1.3 * g, 0.2 }, { 1, 0.9 * g } }, along = true, spread = 60, drag = 3, pull = V3(0, 10, 0), z = 1.5 }):Emit(spent and 2 or 5)
		flame(host, "rember", { life = { 0.5, 0.75 }, speed = { 1, 4 }, size = { { 0, 0.8 * g }, { 0.3, 1.9 * g }, { 1, 2.9 * g } }, spread = 180, drag = 2, pull = V3(0, 4, 0), glow = 0.5, bright = 1.5, z = 1.8 }):Emit(spent and 1 or 2)
		sparks(host, { life = { 0.4, 1 }, speed = { 8, 26 }, size = 0.1, spread = 110, pull = V3(0, -24, 0) }):Emit(spent and 5 or 16)
		local l, seed = lamp(host, 18), math.random() * 99
		FX.run(0.75, 0, function(q, t) l.Brightness = (spent and 0.6 or 1.3) * day() * math.min(1, t / 0.03) * (1 - FX.ss(0.1, 1, q)) * flicker(t, seed) end, function() l:Destroy() end)
		task.delay(0.35, function()
			if host.Parent then smoke(host, { life = { 0.8, 1.3 }, speed = { 1, 2.5 }, size = { { 0, 1.1 * g }, { 1, 2.4 * g, 0.4 } } }):Emit(2) end
		end)
		if not spent then FX.shake(at, 0.18, 0.2) end
		-- a low thump of fire, then it goes on burning
		FX.sound(at, "body", spent and 0.6 or 1.8, 1.3, anywhere(), 0.14, 0.45, nil, -3)
		FX.sound(at, "crackle", spent and 4.5 or 10, 1, anywhere(), 0.5, 0.9, nil, DRY)
	end

	---------------------------------------------------------------- whoever burns, from any fire jutsu: real flames climb up the body for as long as it burns (DamageService sends it)
	function View.burn(d)
		local body = d.char and (d.char:FindFirstChild("Torso") or d.char:FindFirstChild("UpperTorso"))
		local marks = d.char and d.char:FindFirstChild("Effects")
		if not body or not marks then return end
		local UP = CFrame.Angles(math.pi / 2, 0, 0)
		local host = FX.host(CFrame.new(body.Position) * UP, V3(1.7, 0.9, 2.6), d.time + 1.5)
		local on = {
			flame(host, "rlickA", { rate = 7, life = { 0.4, 0.62 }, speed = { 1.5, 3.5 }, size = { { 0, 0.3 }, { 0.35, 0.95, 0.2 }, { 1, 0.5 } }, along = true, spread = 9, z = 1.3 }),
			flame(host, "rlickB", { rate = 7, life = { 0.4, 0.62 }, speed = { 1.5, 3.5 }, size = { { 0, 0.3 }, { 0.35, 0.85, 0.2 }, { 1, 0.45 } }, along = true, spread = 9, z = 1.2 }),
			sparks(host, { rate = 6, life = { 0.4, 0.8 }, speed = { 3, 7 }, size = 0.06, spread = 25, pull = V3(0, 3, 0) }),
		}
		local l, seed = lamp(host, 9), math.random() * 99
		local burning = Instance.new("Sound")
		burning.SoundId, burning.Looped, burning.Volume, burning.TimePosition = "rbxassetid://" .. FX.Sound.crackle, true, 4.5, anywhere()
		burning.RollOffMinDistance, burning.RollOffMaxDistance, burning.RollOffMode, burning.Parent = 10, 90, Enum.RollOffMode.InverseTapered, host
		dry(burning)
		burning:Play()
		local fire
		fire = FX.run(d.time, 0, function(_, t)
			host.CFrame = CFrame.new(body.Position) * UP
			l.Brightness = 0.5 * day() * flicker(t, seed)
			if body.Parent and (t < 0.4 or marks:FindFirstChild("Burn")) then return end
			FX.stop(fire)
		end, function()
			for _, e in on do e.Enabled = false end
			l:Destroy()
			FX.Tween(burning, 0.4, { Volume = 0 })
		end)
	end

	-- KuraiOldForms 2026-12-25: the same tools for InkBlaze
	View.Flame = { flame = flame, sparks = sparks, smoke = smoke, lamp = lamp, flicker = flicker, day = day, key = key, gather = gather, mouthOf = mouthOf, free = free, anywhere = anywhere, dry = dry, GOLD = GOLD, DRY = DRY }
end
