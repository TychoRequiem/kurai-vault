-- 4 Smoke Step (D), a counter (owner, 25 December: "make the smoke step a counter instead"). Nothing happens unless you are hit.
-- Press: low stance, pellet at the hip, thin wisps round the feet. Ready after 0.08 s, for 0.40 s. A blow from close by lands in a burst of smoke: no damage, 0.18 s later you step out of a
-- second, smaller puff behind the attacker (or at the side you hold), who stumbles on through the smoke and is stunned for 0.55 s. A thrown thing: you only step 8 studs aside. Nobody hits you: 0.60 s open.
-- Test: test.attack = "punch" | "shoulder" | "stone" | "wait" (sees the fizzle and punishes it); test.at = when the attack starts, seconds after the press; test.go = "behind" | "left" | "right".
-- The old free escape: SmokeStep_escape_2026-12-25.luau.bak
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "smoke_step", TELL = 0, LOCK = 0, READY = .08, WINDOW = .40, RECOVER = .60, GONE = .18, STUN = .55, ASIDE = 8, BACK = 3.4, STUMBLE = 3,
	WIND = .2, ACTIVE = .2, FIST = { ahead = 3, size = 3.25 }, PUNCH = 6, CHECK = 80, STONE = 95 }
local SMOKE = "rbxasset://n2r/pvp/smoke_step/smoke.png"
local COL, DUST, PELLET, STONE = Color3.fromRGB(226, 222, 214), Color3.fromRGB(152, 140, 124), Color3.fromRGB(70, 64, 60), Color3.fromRGB(150, 146, 140)
local PUFFS = 6
-- Studio runs at about 9 pictures a second here, and then a particle only gets half as old on the picture as it should (measured 25 December with a puff of 2 s).
-- So in the test everything that changes over a life is squeezed into its first half, and the sheet skips every second picture. In the game: AGE = 1 and smoke.png.
M.AGE = .5
if M.AGE < 1 then SMOKE = "rbxasset://n2r/pvp/smoke_step/smoke_film.png" end
M.Pictures = { SMOKE }
local function seq(...) local t, e = {}, nil for _, k in { ... } do e = k t[#t + 1] = NumberSequenceKeypoint.new(k[1] * M.AGE, k[2], k[3] or 0) end if M.AGE < 1 then t[#t + 1] = NumberSequenceKeypoint.new(1, e[2], e[3] or 0) end return NumberSequence.new(t) end
local function smoke(H, host, o)
	local e = H.dust(host, { sheet = SMOKE, life = o.life, speed = o.speed, size = { 1, 1 }, color = COL, spread = o.spread or Vector2.zero, drag = o.drag or 5, pull = V3(0, o.rise or 1.2, 0), z = o.z, rate = o.rate })
	local c = o.clear or 0
	e.Size = seq({ 0, o.size * .72, o.size * .08 }, { .12, o.size * .95, o.size * .12 }, { 1, o.size * 1.12, o.size * .12 })
	e.Transparency = seq({ 0, .02 + c }, { .4, .1 + c * .9 }, { .62, .4 + c * .6 }, { .82, .75 + c * .25 }, { 1, 1 })
	e.Rotation, e.RotSpeed, e.FlipbookBlendFrames = NumberRange.new(-45, 45), NumberRange.new(-9, 9), true
	return e
end
local FAR = CF(0, -5000, 0)
function M.start(W)
	local H, f = W.H, { trail = {} }
	W.fx = f
	for _, p in H.C.rig:GetChildren() do if p:IsA("BasePart") and p.Name ~= "HumanoidRootPart" then p.CanQuery = true end end
	if W.test.wall then f.wall = H.wall(W.test.wall) end
	if W.test.block then f.block = H.host(CF(H.O + W.test.block), V3(1, 10, 9)) f.block.CanQuery = true end -- an unseen wall, only to test the free spot
	f.core, f.ring, f.core2, f.ring2, f.feet = H.host(FAR, V3(1, 1.4, 1)), H.host(FAR, V3(2.4, .6, 2.4)), H.host(FAR, V3(.8, 1.4, .8)), H.host(FAR, V3(1.6, .4, 1.6)), H.host(FAR, V3(1.8, .2, 1.8))
	local function round(e) e.Shape, e.ShapeStyle, e.ShapeInOut = Enum.ParticleEmitterShape.Cylinder, Enum.ParticleEmitterShapeStyle.Surface, Enum.ParticleEmitterShapeInOut.Outward return e end
	f.big = smoke(H, f.core, { life = { .62, .8 }, speed = { 1, 2 }, size = 4.9, rise = 2, z = .5 })
	f.out = round(smoke(H, f.ring, { life = { .5, .72 }, speed = { 10, 15 }, size = 2.7, drag = 6 }))
	f.big2 = smoke(H, f.core2, { life = { .36, .46 }, speed = { .5, 1.5 }, size = 2.7, rise = 1.6 })
	f.out2 = round(smoke(H, f.ring2, { life = { .34, .5 }, speed = { 6, 10 }, size = 1.5, drag = 6 }))
	f.wisp = smoke(H, f.feet, { life = { .45, .7 }, speed = { .5, 1.5 }, size = 1.4, rise = 3, clear = .25, rate = 17 })
	f.dust = H.dust(f.feet, { life = { .3, .5 }, speed = { 3, 7 }, size = { 1, 1.6 }, color = DUST, spread = Vector2.new(70, 70) })
	f.way = H.host(CF(H.O), Vector3.one * .2)
	for i = 1, PUFFS do
		local a = Instance.new("Attachment") a.Parent = f.way
		f.trail[i] = { a = a, e = smoke(H, a, { life = { .55, .7 }, speed = { 2, 4 }, size = 2 - .7 * (i / PUFFS), spread = Vector2.new(20, 20), rise = .3 }) }
	end
	local p, mid = H.mesh("skipping_stone", "pebble", M.all.skipping_stone.pebble, Enum.Material.Slate, PELLET)
	p.Size *= .42 f.pellet, f.pelletMid = p, CF(mid * .42)
	if W.test.attack == "stone" then local s, m = H.mesh("skipping_stone", "pebble", M.all.skipping_stone.pebble, Enum.Material.Slate, STONE) s.Size *= 1.2 f.stone, f.stoneMid = s, CF(m * 1.2) end
	W.go, W.start, W.attack = W.test.go or "behind", W.test.at or 0, W.test.attack or "punch"
end

---------------------------------------------------------------- where you come out: the wished spot, or the nearest one with ground, room and no wall in between
local function room(W, at, from)
	local q = RaycastParams.new() q.FilterType, q.FilterDescendantsInstances = Enum.RaycastFilterType.Exclude, { W.H.C.rig, W.H.D.rig }
	if not workspace:Raycast(at + V3(0, 3, 0), V3(0, -7, 0), q) then return false end
	if workspace:Raycast(from + V3(0, 3, 0), at - from, q) then return false end
	local o = OverlapParams.new() o.FilterType, o.FilterDescendantsInstances = Enum.RaycastFilterType.Exclude, { W.H.C.rig, W.H.D.rig }
	return #workspace:GetPartBoundsInBox(CF(at + V3(0, 3, 0)), V3(2.6, 4.6, 2.6), o) == 0
end
local function exit(W, stand, face) -- stand = where the attacker comes to a stop, face = where they look
	local right = face:Cross(Vector3.yAxis)
	-- "left" is the caster's own left, who looks the other way
	local list = W.go == "left" and { right, right - face, -face, face } or W.go == "right" and { -right, -right - face, -face, face } or { -face, -face + right, -face - right, right, -right, face }
	for i, v in list do
		for _, far in { M.BACK, 2.6 } do local at = stand + W.H.unit(v) * far if room(W, at, stand) then return at, i end end
	end
	return stand + face * M.BACK, 0
end
local function way(W, q) local a, b = W.p0:Lerp(W.p1, q), W.p1:Lerp(W.p2, q) return a:Lerp(b, q), W.H.unit(b - a) end
local function vanish(W, t)
	local f = W.fx
	W.gone = t
	f.wisp.Enabled = false
	f.core.CFrame, f.ring.CFrame = CF(W.p0 + V3(0, 2.6, 0)), CF(W.p0 + V3(0, 1.3, 0)) f.big:Emit(2) f.out:Emit(6)
	f.core2.CFrame, f.ring2.CFrame = CF(W.p2 + V3(0, 2.6, 0)), CF(W.p2 + V3(0, 1, 0))
	for i, p in f.trail do local at, on = way(W, (i - .3) / PUFFS) p.a.WorldCFrame = CFrame.lookAt(at + V3(0, .8, 0), at + V3(0, .8, 0) + on) * CFrame.Angles(rad(-90), 0, 0) end
end
local function ready(t) return t >= M.READY and t <= M.READY + M.WINDOW end
local function struck(W, t, name)
	W.struck, W.hit = t, true
	W.fx.wisp.Enabled = false
	W.note(("%s HITS THE CASTER (%s)"):format(name, t < M.READY and "not ready yet" or "in the recovery"))
end
-- a blow from close by reaches the caster; on = how far the attacker stumbles on
local function blow(W, t, name, on)
	local H, c, d = W.H, W.c, W.d
	if W.gone or W.struck then return true end
	if not ready(t) then struck(W, t, name) return true end
	W.countered, d.at, d.state = t, t, "through"
	-- stops in front of a wall or an edge
	local q = RaycastParams.new() q.FilterType, q.FilterDescendantsInstances = Enum.RaycastFilterType.Exclude, { H.C.rig, H.D.rig }
	local w = workspace:Raycast(d.pos + V3(0, 3, 0), d.dir * (on + 1.2), q)
	if w then on = math.max(0, w.Distance - 1.2) end
	while on > .5 and not workspace:Raycast(d.pos + d.dir * on + V3(0, 3, 0), V3(0, -7, 0), q) do on -= .5 end
	d.p0, d.on = d.pos, on
	d.stand = d.pos + d.dir * on
	W.p0 = c.pos
	local at, nth = exit(W, d.stand, d.dir)
	W.p2, W.outDir = at, H.unit(H.flat(d.stand - at))
	-- round the attacker, not through them
	W.p1 = (W.p0 + W.p2) / 2 + d.dir:Cross(Vector3.yAxis) * (W.go == "right" and -4.6 or 4.6)
	vanish(W, t)
	W.note(("%s COUNTERED, comes out %s, %.1f studs from the attacker"):format(name, nth == 1 and W.go or nth == 0 and "nowhere free" or "at the nearest free spot (" .. nth .. ")", (at - d.stand).Magnitude))
	return true
end

---------------------------------------------------------------- the test itself
local function touches(W, at, size)
	local H, c = W.H, W.c
	c.fig.root.CFrame = CFrame.lookAt(c.pos + V3(0, 3, 0), c.pos + V3(0, 3, 0) + c.dir) -- where the caster is at this step, not at the last picture
	local q = OverlapParams.new() q.FilterType, q.FilterDescendantsInstances = Enum.RaycastFilterType.Include, { H.C.rig }
	return #workspace:GetPartBoundsInRadius(at, size, q) > 0
end
local function attack(W, t, dt)
	local H, c, d = W.H, W.c, W.d
	if W.attack == "wait" then -- stands and looks; 0.25 s after the fizzle it punches
		if not W.fizzled or t < W.fizzled + .25 then return end
		W.start, W.attack = t, "punch"
	end
	local a = t - W.start
	if a < 0 then return end
	if not W.began then
		W.began, d.state, d.p0, d.vel = t, "attack", d.pos, Vector3.zero
		d.dir = H.unit(H.flat(c.pos - d.pos))
		d.pose = function() M.dummy(W) end
		W.note(W.attack .. " starts")
	end
	if d.state ~= "attack" then return end
	if W.attack == "punch" then
		d.pos = d.p0 + d.dir * 2 * H.ss(.05, M.WIND, a)
		if a >= M.WIND and a <= M.WIND + M.ACTIVE and not W.done and touches(W, d.pos + V3(0, 3, 0) + d.dir * M.FIST.ahead, M.FIST.size) then W.done = blow(W, t, "punch", M.STUMBLE) end
	elseif W.attack == "shoulder" then
		if a >= M.WIND and a <= M.WIND + .2 and not W.done then
			d.pos += d.dir * M.CHECK * dt
			if touches(W, d.pos + V3(0, 3, 0) + d.dir * 1.2, 1.6) then W.done = blow(W, t, "Shoulder Check", 5.5) end
		end
	elseif a >= M.WIND then
		if not W.stone then W.stone = { from = d.pos + V3(0, 2.6, 0) + d.dir * 1.6, at = t } W.stone.dir = H.unit(c.pos + V3(0, 2.6, 0) - W.stone.from) end
		local s = W.stone
		s.pos = s.from + s.dir * M.STONE * (t - s.at)
		if not s.done and H.flat(s.pos - c.pos).Magnitude < 1.6 then
			s.done = true
			if ready(t) then
				local R = c.dir:Cross(Vector3.yAxis) * (W.go == "left" and -M.ASIDE or M.ASIDE)
				W.aside, W.p0 = t, c.pos
				W.p2 = room(W, c.pos + R, c.pos) and c.pos + R or c.pos - R
				W.p1, W.outDir = c.pos - c.dir * 3, c.dir
				vanish(W, t) W.note("stone AVOIDED, 8 studs aside, thrower not stunned")
			else struck(W, t, "STONE") end
		end
	end
end
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	if t < 0 then W.look = c.dir return attack(W, t, dt) end
	if not W.gone and not W.struck then
		c.vel = Vector3.zero
		if t <= M.READY + M.WINDOW then c.pos -= c.dir * 2.5 * dt end -- may only shuffle
		if not W.fizzled then f.feet.CFrame = CF(c.pos + V3(0, .3, 0)) end
		f.wisp.Enabled = t < M.READY + M.WINDOW - .05
		if t > M.READY + M.WINDOW and not W.fizzled then
			W.fizzled = t W.note(("nobody came: open until %.2f"):format(M.READY + M.WINDOW + M.RECOVER))
			f.dust:Emit(3)
		end
	end
	attack(W, t, dt)
	if d.state == "through" then d.pos = d.p0 + d.dir * d.on * H.out((t - d.at) / .3, 2) end
	if W.countered and t >= W.countered + M.STUN and not W.free and not W.back then W.free = true W.note("attacker free") end
	if not W.gone then return end
	local x = math.clamp((t - W.gone) / M.GONE, 0, 1)
	for i, p in f.trail do if not p.done and x >= (i - .3) / PUFFS then p.done = true p.e:Emit(1) end end
	if x >= .5 and not W.puff then W.puff = true f.big2:Emit(1) f.out2:Emit(3) end
	c.pos = way(W, x)
	if x > .3 then W.look, W.flick = W.outDir, 13 end -- the player throws the view round, as with Thunder Step
	if x >= 1 then
		c.dir, c.pos = W.outDir, W.p2
		if not W.there then W.there = t W.note(("steps out %.2f s after the blow"):format(t - W.gone)) end
		if W.countered then -- the one free punch
			local b = t - W.there - .02
			c.pos = W.p2 + c.dir * 1.1 * H.ss(.04, M.WIND, b)
			if b >= M.WIND and not W.back and (W.touch(CF(c.pos + V3(0, 3, 0) + c.dir * M.FIST.ahead), Vector3.one * M.FIST.size * 1.6)) then
				W.back, d.hit2, d.p2, d.from2, d.state = t, t, d.pos, c.dir, "back"
				W.damage(M.PUNCH)
				W.note(("own punch HITS %.2f s after the blow, %.2f s of stun left"):format(t - W.countered, W.countered + M.STUN - t))
			end
		end
	end
	if W.back then d.pos = d.p2 + d.from2 * 2.2 * H.out((t - W.back) / .2, 2) end
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		-- low, half turned away, pellet at the right hip, left hand forward, open
		stance = k({ free = true, torso = { 24, -34, 0, 0, 0, .2 }, head = { 4, 30 }, rl = { -40, 16, 26 }, ll = { 52, 14, -26 }, ra = { -26, 14 }, la = { 66, 10, 0, 6 } }),
		low = k({ free = true, torso = { 30, -38, 0, 0, 0, .25 }, head = { 8, 33 }, rl = { -46, 18, 28 }, ll = { 60, 15, -28 }, ra = { -34, 16 }, la = { 58, 12, 0, 8 } }),
		-- nothing came: the pellet is dropped, bent forward, off balance
		drop = k({ free = true, torso = { 40, 16, -8 }, head = { 26, 0 }, rl = { 36, 12 }, ll = { -30, 14 }, ra = { 30, 14 }, la = { -26, 44 } }),
		sag = k({ free = true, torso = { 34, 10, -4 }, head = { 14, 0 }, rl = { 32, 12 }, ll = { -26, 14 }, ra = { 16, 20 }, la = { -10, 34 } }),
		ouch = k({ torso = { -24, 16, 0 }, head = { -28, 14 }, rl = { 26, 12 }, ll = { -24, 14 }, ra = { 40, 60 }, la = { 20, 70 } }),
		-- the caster's step out of the smoke and the punch
		out = k({ free = true, torso = { 40, -30, 0 }, head = { 0, 26 }, rl = { -50, 6 }, ll = { 62, 6 }, ra = { -40, 20 }, la = { 60, 10 } }),
		cock = k({ free = true, torso = { 14, -38, 0 }, head = { 4, 30 }, rl = { -30, 8 }, ll = { 38, 8 }, ra = { -46, 22 }, la = { 84, -6 } }),
		punch = k({ free = true, torso = { 26, 42, 0 }, head = { 4, -30 }, rl = { 48, 6 }, ll = { -48, 8 }, ra = { 94, -4 }, la = { -34, 28 } }),
		over = k({ free = true, torso = { 38, 34, 0 }, head = { 28, 10 }, rl = { 54, 8 }, ll = { -44, 8 }, ra = { 62, 6 }, la = { -10, 44 } }),
		lost = k({ free = true, torso = { 30, -14, 6 }, head = { 14, -46 }, rl = { -26, 12 }, ll = { 40, 12 }, ra = { 44, 46 }, la = { 30, 62 } }),
		-- shoulder check of the attacker
		sink = k({ free = true, torso = { 24, 56, -20, 0, 0, .2 }, head = { 8, -40 }, rl = { 62, 6, 34 }, ll = { -54, 6, -50 }, ra = { 52, -34 }, la = { -58, 30 } }),
		drive = k({ free = true, torso = { 26, 62, -44 }, head = { 14, -44 }, rl = { 46, 4, 40 }, ll = { -66, 4, -50 }, ra = { 40, -38 }, la = { -84, 26 } }),
		-- throwing
		windup = k({ free = true, torso = { -6, -44, 0 }, head = { 4, 36 }, rl = { -34, 10 }, ll = { 40, 10 }, ra = { -70, 40 }, la = { 80, 0 } }),
		throw = k({ free = true, torso = { 32, 38, 0 }, head = { 2, -26 }, rl = { 46, 8 }, ll = { -44, 10 }, ra = { 76, -10 }, la = { -30, 30 } }),
		-- hit from behind
		jolt = k({ torso = { -26, 0, 0 }, head = { -32 }, rl = { 22, 10 }, ll = { -30, 12 }, ra = { -24, 58 }, la = { -30, 64 } }),
		reel = k({ torso = { 26, -8, 6 }, head = { 20 }, rl = { 46, 10 }, ll = { -20, 12 }, ra = { 40, 34 }, la = { 26, 44 } }),
	}
	return K
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local t = W.t - W.press
	local idle = H.clip("combatidle", W.t, true)
	if d.hit2 then
		local b = t - d.hit2
		H.pose(d.fig, H.keys({ { 0, k.lost }, { .05, k.jolt, "out" }, { .14, k.jolt }, { .34, k.reel, "io" }, { .6, k.reel }, { .82, idle, "io" } }, b), d.pos, d.dir, 1 - H.ss(.62, .82, b))
		return
	elseif W.countered then
		local b = t - W.countered
		H.pose(d.fig, H.keys({ { 0, W.attack == "shoulder" and k.drive or k.punch }, { .14, k.over, "out" }, { .22, k.over }, { .38, k.lost, "io" }, { M.STUN, k.lost }, { M.STUN + .2, idle, "io" } }, b), d.pos, d.dir, 1 - H.ss(M.STUN, M.STUN + .2, b))
		return
	end
	local a = t - W.start
	d.from = d.from or H.clip(W.test.kind == "rush" and "sprint" or "combatidle", W.t, true)
	local list
	if W.attack == "shoulder" then list = { { 0, d.from }, { .12, k.sink, "out" }, { .18, k.sink }, { .22, k.drive, "out" }, { .6, k.drive }, { .9, idle, "io" } }
	elseif W.attack == "stone" then list = { { 0, d.from }, { .13, k.windup, "out" }, { M.WIND, k.throw, "in" }, { .34, k.throw }, { .6, idle, "io" } }
	else list = { { 0, d.from }, { .09, k.cock, "out" }, { M.WIND, k.punch, "in" }, { .36, k.punch }, { .62, idle, "io" } } end
	local last = list[#list][1]
	H.pose(d.fig, H.keys(list, a), d.pos, d.dir, math.clamp(a / .08, 0, 1) * (1 - H.ss(last - .18, last, a)))
end
function M.draw(W, t)
	local H, c, f, k = W.H, W.c, W.fx, keys(W.H)
	local idle = H.clip("combatidle", W.t, true)
	f.pellet.CFrame = FAR
	if f.stone then f.stone.CFrame = W.stone and t < W.stone.at + .7 and CF(W.stone.pos) * CFrame.Angles(0, t * 34, .3) * f.stoneMid or FAR end
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0) return end
	if W.struck then
		local b = t - W.struck
		H.pose(c.fig, H.keys({ { 0, W.fizzled and k.sag or k.low }, { .05, k.ouch, "out" }, { .22, k.ouch }, { .4, k.sag, "io" }, { .55, k.sag }, { .75, idle, "io" } }, b), c.pos - c.dir * 2.4 * H.out(b / .25, 2), c.dir, 1 - H.ss(.6, .75, b))
		return
	end
	if W.gone then
		if not W.there then H.pose(c.fig, k.low, t - W.gone < .025 and W.p0 or V3(c.pos.X, H.O.Y - 60, c.pos.Z), c.dir, 1) return end
		local b = t - W.there
		if W.aside then H.pose(c.fig, H.keys({ { 0, k.out }, { .12, k.stance, "out" }, { .4, idle, "io" } }, b), c.pos, c.dir, 1 - H.ss(.26, .4, b)) return end
		H.pose(c.fig, H.keys({ { 0, k.out }, { .09, k.cock, "out" }, { .02 + M.WIND, k.punch, "in" }, { .4, k.punch }, { .66, idle, "io" } }, b), c.pos - c.dir * 1.2 * (1 - H.out(b / .1, 2)), c.dir, 1 - H.ss(.5, .66, b))
		return
	end
	local close = M.READY + M.WINDOW
	local open = close + M.RECOVER
	H.pose(c.fig, H.keys({ { 0, W.poseCasterFree(W.press) }, { M.READY, k.stance, "out" }, { .3, k.low, "io" }, { close, k.stance, "io" }, { close + .1, k.drop, "out" }, { close + .24, k.drop }, { close + .4, k.sag, "io" }, { open - .16, k.sag }, { open, idle, "io" } }, t),
		c.pos, c.dir, math.min(1, t / M.READY) * (1 - H.ss(open - .14, open, t)))
	-- the pellet in the hand; when nothing came it falls and hisses out
	local hand = H.hand(c.fig)
	if t < close + .05 then f.pellet.CFrame = CF(hand) * f.pelletMid
	else
		W.fall = W.fall or hand
		local q = t - close - .05
		f.pellet.CFrame = CF(W.fall.X, math.max(H.O.Y + .1, W.fall.Y - 60 * q * q), W.fall.Z) * CFrame.Angles(q * 9, 0, 0) * f.pelletMid
		if q > .16 and not W.hiss then W.hiss = true f.feet.CFrame = CF(W.fall.X, H.O.Y + .2, W.fall.Z) f.wisp:Emit(3) end
	end
end
function M.shake(W, t) return W.back and .2 * math.max(0, 1 - (t - W.back) / .16) ^ 2 or W.countered and .16 * math.max(0, 1 - (t - W.countered) / .15) ^ 2 or 0 end
return M
