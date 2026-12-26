-- KuraiOldForms 2026-12-25 (SmexyWaffles: "redo all the old moves"): Sleeping Thunder, Thunder Skin and Thunder Twins in the look of Thunderbolt. Client only.
-- Server: Moves Trap, Mantle, Twins in InkJutsu.InkForms. The tools come from InkLightning (View.Bolt), so do the pictures and sounds. Also: View.copy, the running copies for every element.
return function(View)
	local FX, Kit, B = View.FX, View.Kit, View.Bolt
	local V3, C = Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local key, spot, strip, facing, AIR = B.key, B.spot, B.strip, B.facing, B.AIR
	local BOX, VOLUME = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume
	View.Set = View.Set or {}

	local function hum(host, name, volume, speed)
		local s = Instance.new("Sound")
		s.SoundId, s.Looped, s.Volume, s.PlaybackSpeed, s.TimePosition = "rbxassetid://" .. FX.Sound[name], true, 0, speed, 0.5
		s.RollOffMinDistance, s.RollOffMaxDistance, s.RollOffMode, s.Parent = 12, 120, Enum.RollOffMode.InverseTapered, host
		s:Play()
		FX.Tween(s, 0.4, { Volume = volume })
		return s
	end
	-- a few arcs that leap from one place to another: at(k) -> p, q, out (the way it bows). They all share one loop with their owner
	local function hops(host, count, wide, z)
		local list = {}
		for k = 1, count do
			local a, b = spot(host), spot(host)
			local x = strip(host, a, b, "rcore" .. k % 2, 1, 1, z or 1.6)
			x.TextureMode, x.Transparency, x.Enabled = Enum.TextureMode.Wrap, key({ 0, 1 }, { 0.14, 0 }, { 0.82, 0.05 }, { 1, 1 }), false
			list[k] = { beam = x, from = a, to = b, next = r(0, 0.3), till = 0 }
		end
		return function(t, at, rest, much)
			for k, h in list do
				if h.beam.Enabled and t >= h.till then h.beam.Enabled = false end
				if t < h.next or much <= 0 then continue end
				local p, q, out = at(k)
				local run, long = q - p, (q - p).Magnitude
				if long < 0.2 then continue end
				run = run.Unit
				h.from.WorldCFrame, h.to.WorldCFrame = facing(p, (run + out * 0.9).Unit), facing(q, (run - out * 0.9).Unit)
				local x, w = h.beam, math.min(long * 1.5, wide)
				x.CurveSize0, x.CurveSize1, x.Width0, x.Width1, x.TextureLength = long * 0.38, long * 0.38, w, w * 0.75, w * 2
				x:SetTextureOffset(r(0, 1))
				x.Enabled, h.till = true, t + r(0.05, 0.1)
				h.next = h.till + r(rest[1], rest[2]) / much
			end
		end
	end
	local function tiltOf(up) return up.Y < 0.9998 and up.Y > 0.3 and CFrame.fromAxisAngle(Vector3.yAxis:Cross(up).Unit, math.acos(up.Y)) or CFrame.identity end
	-- the discharge that creeps over the ground
	local function creep(ground, tilt, wide, life)
		local e = B.shape(FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.16, 0), Vector3.one * 0.2, life + 0.5), "rground", wide, life, nil, 0.2)
		e.FlipbookLayout, e.FlipbookBlendFrames = Enum.ParticleFlipbookLayout.Grid2x2, true
		e.Orientation, e.Speed, e.EmissionDirection = Enum.ParticleOrientation.VelocityPerpendicular, NumberRange.new(0.01), Enum.NormalId.Top
		e.Brightness, e.LightEmission, e.Rotation, e.Transparency = 1.9, 0.3, NumberRange.new(-180, 180), key({ 0, 0.15 }, { 0.65, 0.3 }, { 1, 1 })
		e:Emit(1)
	end

	-- it breaks out of the ground, up and outwards on all sides; also where the Storm Dragon strikes
	function View.boltBurst(at, radius, rock)
		local lie, ground = Kit.flatOn(at)
		local tilt, s = tiltOf(lie.UpVector), radius / 7
		local up = tilt.UpVector
		-- it wakes: out of one point under the foot, up and outwards on all sides
		local base = ground + up * 0.2
		local jet = FX.host(CFrame.new(base), Vector3.one * 0.2, 1.6)
		local arms, first = {}, r(0, 6.283)
		for k = 1, 6 do
			local a = first + (k + r(-0.25, 0.25)) * 1.047
			local far = r(0.55, 0.9) * radius
			arms[k] = { bolt = B.living(FX.host(CFrame.new(base), Vector3.one * 0.2, 1.6), 5 * s, 1.5), to = base + tilt * V3(math.cos(a) * far, r(1.5, 5.5) * s, math.sin(a) * far) }
		end
		local a, b = spot(jet, base + up * 15 * s), spot(jet, base)
		local pillar = {}
		for k, name in { "rbolt0", "rbolt1", "rcore0", "rember0" } do pillar[k] = strip(jet, a, b, name, 9 * s, 9 * s, 1.7) pillar[k].Enabled = false end
		local WHEN = { { 0, 0.055 }, { 0.055, 0.12 }, { 0.12, 0.26 }, { 0.22, 0.5 } }
		local grow = 0
		FX.run(0.52, 0, function(_, t)
			grow = FX.ss(0, 0.05, t)
			a.WorldPosition = base + up * 15 * s * math.max(grow, 0.1)
			for k, x in pillar do
				local w = WHEN[k]
				local much = t >= w[1] and t < w[2] and (k < 3 and 1 or 1 - FX.ss(w[1] + (w[2] - w[1]) * 0.35, w[2], t)) or 0
				x.Enabled = much > 0.02
				-- its top thins out into the air
				if x.Enabled then x.Transparency = key({ 0, 1 }, { 0.45, 1 - much }, { 1, 1 - much }) end
			end
			if t < 0.22 then for _, m in arms do m.bolt.draw(base, base:Lerp(m.to, math.max(grow, 0.08)), t, 0) end end
		end, function() for _, x in pillar do x:Destroy() end end)
		task.delay(0.23, function() for _, m in arms do m.bolt.melt(0.4, function() return base, m.to end) end end)
		creep(ground, tilt, radius * 2.15, 0.45)
		local on = B.land(ground + V3(0, 1.4, 0), { star = 9 * s, life = 0.24, sparks = 16, speed = 42, hops = { { 0.24, 0.06, 5 }, { 0.38, 0.05, 3.6 }, { 0.55, 0.05, 2.6 } } })
		B.glow(on, key({ 0, 5 * s }, { 0.35, 3.4 * s }, { 1, 0 }), 0.24, 2.6):Emit(1)
		B.after(ground, s, rock, function() return false end, tilt)
		FX.flash(ground + V3(0, 3, 0), AIR, 34, 3.4, 0.28)
		FX.shake(ground, 0.75, 0.32)
		FX.sound(ground, "boltCrack", 1.1, 0.8, 0.03, 0.07, 0.18, nil, 4)
		FX.sound(ground, "boltThunder", 1.7, 0.65, 0.574, 0.4, 1.4, nil, 9)
	end

	---------------------------------------------------------------- SLEEPING THUNDER: it runs into the ground and lies there. Now and then something stirs. A foot wakes it
	View.Charge.Lightning_Snare = View.Charge.Lightning_Fork
	View.Set.Lightning_Snare = function(d)
		local lie, ground, rock = Kit.flatOn(d.at)
		local tilt, s = tiltOf(lie.UpVector), d.radius / 7
		local age = d.age or 0
		local host = FX.host(CFrame.new(ground) * tilt * CFrame.new(0, 0.5, 0), V3(5 * s, 0.2, 5 * s), d.time - age + 2)
		local tuft = B.knots(host, 1.5 * s, 0)
		tuft.LockedToPart, tuft.Shape, tuft.ShapeStyle = false, BOX, VOLUME
		local l = B.light(host, 9 * s, 0)
		l.Color = AIR
		local buzz = hum(host, "boltBuzz", 0.12, 0.7)
		if age < 0.5 then
			-- out of his hand along the ground to its place
			local run = FX.host(CFrame.new(d.from), Vector3.one * 0.2, 1.4)
			local bolt = B.living(run, 3.2, 1.4)
			local from = d.from - V3(0, 2.4, 0)
			FX.run(0.3, 0, function(_, t)
				local k = FX.ss(0, 0.16, t)
				bolt.draw(from:Lerp(ground, FX.ss(0.1, 0.3, t)), from:Lerp(ground + V3(0, 0.3, 0), math.max(k, 0.05)), t, 0)
			end, function() bolt.melt(0.25, function() return from:Lerp(ground, 0.96), ground + V3(0, 0.3, 0) end) end)
			task.delay(0.14, function()
				creep(ground, tilt, 9 * s, 0.5)
				B.land(ground + V3(0, 0.6, 0), { sparks = 6, speed = 18, hops = { { 0.1, 0.06, 2.4 }, { 0.26, 0.05, 1.8 } } })
			end)
			FX.sound(d.from, "boltZap", 1.1, 1.1, 0.362, 0.2, 0.2, nil, 3)
		end
		local leap = hops(host, 3, 3.4 * s, 0.6)
		local stir, over = 0.7, false
		local up = tilt.UpVector
		local run = FX.run(d.time - age + 1, 0, function(_, t)
			if over then return end
			leap(t, function()
				local a = r(0, 6.283)
				local p = V3(math.cos(a), 0, math.sin(a)) * r(0.3, 2.4) * s
				local turn = a + r(1, 5)
				return ground + tilt * p, ground + tilt * (p + V3(math.cos(turn), 0, math.sin(turn)) * r(1.2, 2.4) * s), up
			end, { 0.2, 0.8 }, 1)
			l.Brightness = math.max(0.25, l.Brightness * 0.86)
			if t > stir then
				stir = t + r(0.7, 1.7)
				tuft:Emit(1)
				creep(ground, tilt, 5.5 * s, 0.7)
				l.Brightness = 0.9
			end
		end)
		return { stop = function(e)
			if over then return end
			over = true
			FX.stop(run)
			FX.Tween(buzz, 0.2, { Volume = 0 })
			FX.Tween(l, 0.2, { Brightness = 0 })
			task.delay(0.5, function() host:Destroy() end)
			if not e.hit then return end
			View.boltBurst(d.at, d.radius, rock)
		end }
	end

	---------------------------------------------------------------- THUNDER SKIN: a charge over the whole body; it leaps to whoever comes close
	View.Charge.Lightning_Skin = View.Charge.Lightning_Spark
	local LIMBS = { "Head", "Torso", "Left Arm", "Right Arm", "Left Leg", "Right Leg", "UpperTorso", "LowerTorso", "LeftUpperArm", "RightUpperArm", "LeftHand", "RightHand", "LeftLowerLeg", "RightLowerLeg", "LeftFoot", "RightFoot" }
	local function bodyOf(char)
		local list = {}
		for _, n in LIMBS do
			local p = char:FindFirstChild(n)
			if p and p:IsA("BasePart") then table.insert(list, p) end
		end
		return list
	end
	-- a point just off the skin of one part, and which way is out; on the side that this player sees
	local function onSkin(p)
		local eye = p.CFrame:PointToObjectSpace(workspace.CurrentCamera.CFrame.Position)
		local a, h = math.atan2(eye.Z, eye.X) + r(-1.35, 1.35), p.Size / 2
		local out = p.CFrame:VectorToWorldSpace(V3(math.cos(a), 0, math.sin(a)))
		return p.CFrame * V3(math.cos(a) * (h.X + 0.12), r(-0.9, 0.9) * h.Y, math.sin(a) * (h.Z + 0.12)), out
	end
	-- arcs, flicker and light round a body for as long as draw is called. big: 1 = Thunder Skin itself
	local function coat(char, time, big)
		local parts = bodyOf(char)
		local root = char:FindFirstChild("HumanoidRootPart")
		if not root or #parts == 0 then return nil end
		local host = FX.host(root.CFrame, V3(2.6, 4.6, 1.8), time + 1)
		local rim = Instance.new("Highlight")
		rim.FillColor, rim.OutlineColor, rim.FillTransparency, rim.OutlineTransparency, rim.DepthMode = C(60, 120, 255), C(190, 220, 255), 1, 1, Enum.HighlightDepthMode.Occluded
		if big == 1 then rim.Adornee, rim.Parent = char, host end
		local tuft = B.knots(host, 2.4, 0)
		tuft.LockedToPart, tuft.Shape, tuft.ShapeStyle, tuft.Rotation, tuft.ZOffset = true, BOX, VOLUME, NumberRange.new(-180, 180), 2.2
		tuft.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.15, 0.45), NumberSequenceKeypoint.new(1, 1.15, 0.45) })
		tuft.Enabled = true
		local l = B.light(host, 12, 0)
		l.Color = AIR
		local leap = hops(host, big == 1 and 7 or 4, 3.6, 1.3)
		return {
			host = host, root = root,
			draw = function(t, much)
				host.CFrame = root.CFrame
				tuft.Rate = 26 * big * much
				local beat = 0.75 + 0.5 * math.noise(t * 7, 2)
				l.Brightness = 1.3 * beat * much * big
				rim.FillTransparency, rim.OutlineTransparency = 1 - 0.07 * much * beat, 1 - 0.6 * much * beat
				leap(t, function()
					local p = parts[rng:NextInteger(1, #parts)]
					local at, out = onSkin(p)
					-- along the same limb, or over to another one
					local q = onSkin(rng:NextNumber() < 0.35 and p or parts[rng:NextInteger(1, #parts)])
					return at, q, out
				end, { 0, 0.07 }, much)
			end,
			destroy = function() host:Destroy() end,
		}
	end
	B.coat, B.creep, B.bodyOf, B.onSkin = coat, creep, bodyOf, onSkin -- KuraiClanJutsu 2026-12-25: for InkClans
	View.Set.Lightning_Skin = function(d)
		if not d.char then return end
		local age = d.age or 0
		local left = d.time - age
		local skin = coat(d.char, left + 1, 1)
		if not skin then return end
		local buzz = hum(skin.host, "boltBuzz", 0.5, 0.95)
		if age < 0.5 then
			local at = skin.root.Position
			B.land(at, { star = 7, life = 0.24, sparks = 10, speed = 28, hops = { { 0.1, 0.06, 4.5 }, { 0.22, 0.05, 3.6 } } })
			local _, ground = Kit.flatOn(at)
			creep(ground, CFrame.identity, 8, 0.4)
			FX.flash(at, AIR, 20, 2.6, 0.25)
			FX.shake(at, 0.25, 0.2)
			FX.sound(at, "boltBurst", 0.9, 0.8, 0.13, 0.1, 0.3, nil, 5)
			FX.sound(at, "boltThunder", 1.1, 0.8, 0.574, 0.2, 0.9, nil, 7)
		end
		local ending, clock
		local run = FX.run(left + 1.5, 0, function(_, t)
			clock = t
			if not skin.root.Parent then return end
			local much = FX.ss(0, 0.2, t) * (ending and 1 - FX.ss(ending, ending + 0.45, t) or 1)
			-- it flickers before it goes out
			if not ending and t > left - 1.2 then much *= 0.45 + 0.55 * math.abs(math.sin(t * 9)) end
			skin.draw(t, much)
		end, function() skin.destroy() end)
		return {
			-- somebody came too close: it leaps over
			poke = function(e)
				if not skin.root.Parent or not e.at then return end
				local host = FX.host(CFrame.new(e.at), Vector3.one * 0.2, 1)
				local bolt = B.living(host, 3.6, 1.6)
				local function ends() return skin.root.Position + V3(0, 0.5, 0), e.at end
				FX.run(0.16, 0, function(_, t) local p, q = ends() bolt.draw(p, q, t, 0) end, function() bolt.melt(0.25, ends) end)
				B.land(e.at, { star = 4, life = 0.18, sparks = 9, speed = 30, hops = { { 0.18, 0.06, 3 }, { 0.32, 0.05, 2.2 } } })
				FX.flash(e.at, AIR, 14, 2.2, 0.18)
				FX.shake(e.at, 0.2, 0.18)
				FX.sound(e.at, "boltZap", 1.3, 1.2, 0.362, 0.14, 0.14, nil, 3)
				FX.sound(e.at, "boltThunder", 1, 0.95, 0.574, 0.12, 0.5, nil, 7)
			end,
			stop = function()
				if ending then return end
				ending = clock or 0
				FX.Tween(buzz, 0.4, { Volume = 0 })
				task.delay(0.6, function() FX.stop(run) end)
			end,
		}
	end

	---------------------------------------------------------------- THE COPIES: a body like his own that runs and strikes. o: dress(model, parts), each(t, body), born(body), gone(body), blow(body, at)
	local BLOWS = { "StrongFist1", "StrongFist2", "Heavy2" }
	function View.copy(d, o)
		local char = d.char
		if not char or not char.Parent then return end
		local was = char.Archivable
		char.Archivable = true
		local ok, m = pcall(char.Clone, char)
		char.Archivable = was
		if not ok or not m then return end
		for _, x in m:GetDescendants() do
			if x:IsA("BaseScript") or x:IsA("Sound") or x:IsA("Tool") or x:IsA("BodyMover") or x:IsA("ForceField") or x:IsA("BillboardGui") or x:IsA("ParticleEmitter") or x:IsA("Light") or x:IsA("Highlight") or x:IsA("ProximityPrompt") or x.Name == "Effects" then x:Destroy() end
		end
		local root, man, parts = m:FindFirstChild("HumanoidRootPart"), m:FindFirstChildOfClass("Humanoid"), {}
		if not root or not man then m:Destroy() return end
		for _, x in m:GetDescendants() do
			if x:IsA("BasePart") then
				x.CanCollide, x.CanQuery, x.CanTouch, x.CastShadow, x.Anchored = false, false, false, false, x == root
				if x ~= root and x.Transparency < 1 then table.insert(parts, x) end
			end
		end
		man.DisplayDistanceType, man.HealthDisplayType, man.EvaluateStateMachine = Enum.HumanoidDisplayDistanceType.None, Enum.HumanoidHealthDisplayType.AlwaysOff, false
		m.Name = "KuraiInkCopy"
		local at = CFrame.lookAt(d.at, d.at + d.look)
		m:PivotTo(at)
		m.Parent = FX.Home
		local animator = man:FindFirstChildOfClass("Animator") or Instance.new("Animator", man)
		for _, t in animator:GetPlayingAnimationTracks() do t:Stop(0) end
		local bank, tracks = game:GetService("ReplicatedStorage"):FindFirstChild("DefaultAnims"), {}
		local function track(name)
			if tracks[name] == nil then
				local clip = bank and bank:FindFirstChild(name)
				local fine, t = pcall(function() return clip and animator:LoadAnimation(clip) end)
				tracks[name] = fine and t or false
			end
			return tracks[name]
		end
		local body = { model = m, root = root, parts = parts, place = at, moving = 0 }
		if o.dress then o.dress(m, parts) end
		if o.born then o.born(body) end
		local running = track("Run")
		if running then running.Looped, running.Priority = true, Enum.AnimationPriority.Movement running:Play(0.1) end
		local goal, look, n, over = d.at, d.look, d.k or 1, false
		local run = FX.run(d.time + 1, 0, function(_, t, dt)
			-- it runs on to where the server has it, a little behind, so nothing jumps
			local now = at.Position
			local to = goal - now
			local step = math.min(to.Magnitude, math.max(d.speed * 1.15, to.Magnitude * 9) * dt)
			local pos = to.Magnitude > 0.05 and now + to.Unit * step or now
			body.moving = body.moving + (math.min(step / math.max(dt, 1e-3) / d.speed, 1) - body.moving) * math.min(dt * 10, 1)
			local flat = look * V3(1, 0, 1)
			local face = flat.Magnitude > 0.05 and CFrame.lookAt(pos, pos + flat.Unit) or at.Rotation + pos
			at = CFrame.new(pos) * at.Rotation:Lerp(face.Rotation, math.min(dt * 14, 1))
			root.CFrame, body.place = at, at
			if running then running:AdjustWeight(math.max(body.moving, 0.01), 0.1) running:AdjustSpeed(d.speed / 26) end
			if o.each then o.each(t, body, dt) end
		end, function() m:Destroy() end)
		return {
			poke = function(e)
				goal = e.at
				if e.goal then look = e.goal - e.at end
				if not e.blow then return end
				n += 1
				local t = track(BLOWS[n % #BLOWS + 1])
				if t then t.Priority, t.Looped = Enum.AnimationPriority.Action2, false t:Play(0.06, 1, 1.25) end
				if o.blow then o.blow(body, e.goal) end
			end,
			stop = function()
				if over then return end
				over = true
				if o.gone then o.gone(body) end
				for _, p in parts do FX.Tween(p, 0.16, { Transparency = 1 }) end
				for _, x in m:GetDescendants() do if x:IsA("Decal") then x.Transparency = 1 end end
				task.delay(0.18, function() FX.stop(run) end)
			end,
		}
	end

	---------------------------------------------------------------- THUNDER TWINS: three of himself made of lightning; they leave a streak where they run and burst when they are done
	View.Charge.Lightning_Twins = View.Charge.Lightning_Spark
	View.Set.Lightning_Twins = function(d)
		local skin, streak, tail
		return View.copy(d, {
			-- himself, clothes and all, but pale and see-through, as if lit from inside
			dress = function(m, parts)
				for _, p in parts do p.Transparency = math.max(p.Transparency, 0.3) end
				local lit = Instance.new("Highlight")
				lit.FillColor, lit.FillTransparency, lit.OutlineColor, lit.OutlineTransparency, lit.DepthMode = C(70, 140, 255), 0.5, C(210, 232, 255), 0.05, Enum.HighlightDepthMode.Occluded
				lit.Parent = m
			end,
			born = function(body)
				local at = body.root.Position
				skin = coat(body.model, d.time + 1, 0.9)
				local host = FX.host(CFrame.new(at), Vector3.one * 0.2, d.time + 2)
				streak, tail = B.living(host, 3.4, 0.8), at
				-- it leaps out of him
				local from = d.char:FindFirstChild("HumanoidRootPart")
				if from then
					local birth = B.living(FX.host(CFrame.new(at), Vector3.one * 0.2, 1), 4, 1.4)
					local p = from.Position
					FX.run(0.14, 0, function(_, t) birth.draw(p, at, t, 0) end, function() birth.melt(0.25, function() return p, at end) end)
				end
				B.land(at, { star = 5.5, life = 0.2, sparks = 7, speed = 24, hops = { { 0.12, 0.05, 3 } } })
				FX.sound(at, "boltSnap", 1.6, 1, 0, 0.05, 0.1, nil, 3)
				if d.k == 1 then FX.sound(at, "boltThunder", 1.2, 0.8, 0.574, 0.2, 0.9, nil, 8) end
			end,
			each = function(t, body, dt)
				if skin then skin.draw(t, 1) end
				local at = body.root.Position
				tail = tail:Lerp(at, 1 - math.exp(-dt * 7))
				local back = tail - at
				if back.Magnitude > 9 then tail = at + back.Unit * 9 end
				streak.draw(tail, at, t, back.Magnitude > 1.2 and 0.1 or 1, true)
			end,
			blow = function(body, goal)
				task.delay(0.08, function()
					B.land(goal, { star = 4.5, life = 0.18, sparks = 9, speed = 32, hops = { { 0.16, 0.06, 3 }, { 0.3, 0.05, 2.2 } } })
					FX.flash(goal, AIR, 15, 2.2, 0.18)
					FX.shake(goal, 0.25, 0.18)
					FX.sound(goal, "boltZap", 1.1, 1.25, 0.362, 0.14, 0.12, nil, 3)
					FX.sound(goal, "boltThunder", 1.1, 0.9, 0.574, 0.14, 0.6, nil, 8)
				end)
			end,
			gone = function(body)
				local at = body.root.Position
				streak.draw(at, at + V3(0, 0.1, 0), 0, 1)
				if skin then skin.destroy() skin = nil end
				B.land(at, { star = 7, life = 0.26, sparks = 12, speed = 30, hops = { { 0.1, 0.06, 4 }, { 0.24, 0.05, 3 }, { 0.4, 0.05, 2 } } })
				FX.flash(at, AIR, 16, 2, 0.2)
				FX.sound(at, "boltBurst", 0.7, 0.95, 0.13, 0.1, 0.25, nil, 4)
			end,
		})
	end
end
