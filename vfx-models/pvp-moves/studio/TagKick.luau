-- 10 Tag Kick (C). A paper tag from the hand onto the sole, 0.12 s later a stamping kick with a lunge: 7 studs, 6 damage. The tag stays on the body; its ink lights up faster and faster and after 1.5 s it goes off: 12 damage within 6 studs, for everybody, the caster too.
-- A dash of 8 studs tears it loose: it flutters to the ground there and goes off there. Sprinting does not. A block that is already up keeps the tag off: it drops as a dud.
-- Test: test.after = "stand" | "run" | "dash" | "hug" (what the dummy does once it is free again), test.late = start that so many seconds later; test.guard = it blocks from the start
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "tag_kick", TELL = 0, GO = .12, LOCK = .20, OPEN = .06, LUNGE = 4.2, NEAR = 3.3, KICK = 6, STOP = .06, PUSH = 5, STUN = .50, FREE = .30, MISSED = .42, BLOCKED = .46,
	FUSE = 1.5, SHAKE = 8, DASHLONG = 28, RADIUS = 6, BLAST = 12, UP = 4.5, OUT = 9, G = 120, STEP = .0235, STEP3 = .034 }
local A = "rbxasset://n2r/pvp/tag_kick/"
local PAPER, INK = A .. "paper2.png", A .. "ink2.png"
-- the burst of the game's own Fireball, 30 moments and a burn-out over three sheets of 4 x 4
local FIRE = { "rbxassetid://126167629714075", "rbxassetid://75630079124093", "rbxassetid://104369000034402" }
local DUST, CLOTH, SMOKE, SCRAP = Color3.fromRGB(152, 140, 124), Color3.fromRGB(170, 157, 138), Color3.fromRGB(74, 68, 66), Color3.fromRGB(236, 222, 186)
M.Pictures = { PAPER, INK, FIRE[1], FIRE[2], FIRE[3] }
M.AGE = .5 -- see SmokeStep: only for filming in the editor
local FAR = CF(0, -5000, 0)
local function H_out(x) x = 1 - math.clamp(x, 0, 1) return 1 - x * x end

function M.start(W)
	local H, f = W.H, {}
	W.fx = f
	local function piece(n, pic) local p, mid = H.mesh("tag_kick", n, M.about[n], Enum.Material.SmoothPlastic, Color3.new(1, 1, 1)) p.TextureID, p.CastShadow = pic, false return { p = p, mid = CF(mid) } end
	f.tag, f.glow, f.loose, f.hot = piece("tag", PAPER), piece("glow", INK), piece("loose", PAPER), piece("looseglow", INK)
	f.lamp = H.host(FAR, Vector3.one * .2)
	local l = Instance.new("PointLight") l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = Color3.fromRGB(255, 158, 84), 7, 0, false, f.lamp
	f.light = l
	f.body, f.feet, f.boom = H.host(FAR, V3(1, 1, 1)), H.host(FAR, V3(1.4, .2, 1.4)), H.host(FAR, V3(2, 2, 2))
	local function squeeze(e, a, b, k)
		e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(.5 * M.AGE, b), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) })
		return e
	end
	f.dKick = squeeze(H.dust(f.body, { life = { .2, .34 }, speed = { 9, 16 }, size = { .8, 1.3 }, color = CLOTH, spread = Vector2.new(20, 180), drag = 8 }), .2, .5)
	f.dFeet = squeeze(H.dust(f.feet, { life = { .3, .55 }, speed = { 3, 7 }, size = { 1.1, 1.8 }, color = DUST, spread = Vector2.new(60, 60) }), .15, .45)
	f.dSmoke = squeeze(H.dust(f.boom, { life = { .9, 1.4 }, speed = { 3, 7 }, size = { 3.4, 4.6 }, color = SMOKE, spread = Vector2.new(180, 180), drag = 3, pull = V3(0, 4, 0), z = -1 }), .35, .65)
	f.scraps = H.chips(f.boom, { life = { .5, .9 }, speed = { 14, 30 }, size = .3, color = SCRAP, spread = Vector2.new(70, 70) })
	f.scraps.Acceleration, f.scraps.Drag = V3(0, -30, 0), 2.5
	local function sparks(host, o)
		local e = H.chips(host, { life = o.life, speed = o.speed, size = o.size, color = Color3.fromRGB(255, 190, 92), spread = Vector2.new(180, 180) })
		e.LightInfluence, e.LightEmission, e.Brightness, e.Drag, e.Acceleration, e.Rate = 0, 1, 3, 2, V3(0, -12, 0), o.rate or 0
		return e
	end
	f.fizz = sparks(f.lamp, { life = { .2, .4 }, speed = { 3, 7 }, size = .15, rate = 14 })
	f.sparks = sparks(f.boom, { life = { .35, .8 }, speed = { 14, 30 }, size = .3 })
	-- the burst hangs in the test on the test clock, one picture at a time; in the game it is View.burst with its emitters
	local b = Instance.new("BillboardGui")
	b.Size, b.LightInfluence, b.Brightness, b.AlwaysOnTop, b.ClipsDescendants, b.Adornee, b.Parent = UDim2.fromScale(14, 14), 0, 1.5, false, true, f.boom, f.boom
	f.pic = {}
	for i, id in FIRE do local m = Instance.new("ImageLabel") m.BackgroundTransparency, m.Size, m.Image, m.ImageTransparency, m.ZIndex, m.Parent = 1, UDim2.fromScale(4, 4), id, .996, i, b f.pic[i] = m end
	f.fire = b
	if W.test.guard then W.d.guard = true end
	W.plan = W.test.after or "stand"
end

---------------------------------------------------------------- where the tag is
local function onBody(W) -- lies on the torso, on the side that was kicked
	local t = W.d.fig.rig.Torso.CFrame
	return t * CFrame.Angles(0, W.back and math.pi or 0, 0) * CF(.06, -.05, -.53) * CFrame.Angles(0, 0, rad(-9))
end
local function fallen(W, t) -- let go: flutters down, swinging, and lies there
	local a, y0 = t - W.loose, W.from.Y - W.O.Y
	local way = W.drift
	local side = way:Cross(Vector3.yAxis)
	local down = math.min(y0 - .12, 7.5 * a + 1.2 * math.sin(a * 9) * .3)
	local k = math.clamp(1 - (down / (y0 - .12)) ^ 6, 0, 1)
	local at = W.from + way * 2.6 * H_out(a / .5) + side * .9 * math.sin(a * 8) * k * math.min(1, a / .1) - V3(0, math.max(0, down), 0)
	return CF(at) * CFrame.lookAt(Vector3.zero, W.look0) * CFrame.Angles(rad(90) * (1 - k) + rad(50 * math.sin(a * 8 + 1)) * k * math.min(1, a / .12), a * 3 * 1, 0), k < .02
end
local function near(W, at) -- is a real part of the dummy inside the blast?
	W.poseDummy()
	local q = OverlapParams.new()
	q.FilterType, q.FilterDescendantsInstances = Enum.RaycastFilterType.Include, { W.d.fig.rig }
	return #workspace:GetPartBoundsInRadius(at, M.RADIUS, q) > 0
end

---------------------------------------------------------------- the test itself
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	if t < M.GO then
		c.pos += c.vel * dt
		if t >= 0 then c.dir = H.turn(c.dir, H.unit(H.flat(d.pos + H.flat(d.vel) * (M.LOCK - t) - c.pos)), 1 - math.exp(-22 * dt)) end
	elseif not W.go then
		local T = M.LOCK - M.GO
		local to = H.flat(d.pos + H.flat(d.vel) * T - c.pos)
		c.dir = H.unit(to) W.look = c.dir
		W.go = c.dir * math.clamp(to.Magnitude - M.NEAR, 0, M.LUNGE + c.vel.Magnitude * T) / T
		f.feet.CFrame = CF(c.pos + V3(0, .2, 0)) f.dFeet:Emit(3)
		W.note(("kicks, dummy %.1f studs away, lunge %.1f"):format(to.Magnitude, W.go.Magnitude * T))
	end
	if W.go and t < M.LOCK then c.pos += W.go * dt end
	if t >= M.LOCK - .02 and t <= M.LOCK + M.OPEN and not W.at then
		local mid = c.pos + c.dir * 2.3 + V3(0, 2.8, 0)
		if (W.touch(CFrame.lookAt(mid, mid + c.dir), V3(3, 3.4, 4.2))) then M.strike(W, t) end
	elseif t > M.LOCK + M.OPEN and not W.at and not W.missed then
		W.missed = true W.note(("MISS, dummy %.1f studs away; the tag stays on the sole and is lost"):format(H.flat(d.pos - c.pos).Magnitude))
	end
	if not W.at then return end
	local a = math.max(0, t - W.at - M.STOP)
	if W.blocked then d.pos = d.p0 + c.dir * 1.8 * H.out(a / .25, 2) return end
	if not W.blew then
		if a < M.STUN then d.pos = d.p0 + d.push * H.out(a / .32, 2)
		else M.live(W, t, a - M.STUN, dt) end
	else M.fly(W, t) end
	if not W.blew and t - W.at >= M.FUSE then M.blast(W, t) end
end
-- free again with the tag on: the dummy's own plan
function M.live(W, t, a, dt)
	local H, c, d = W.H, W.c, W.d
	if not W.free then W.free = t W.gone = 0 if W.plan == "run" or W.plan == "dash" then W.look = nil end end -- the player looks after them
	a -= W.test.late or 0
	local v = Vector3.zero
	if a >= 0 then
		if W.plan == "run" then v = c.dir:Cross(Vector3.yAxis) * H.RUN
		elseif W.plan == "dash" and W.gone < M.DASHLONG then
			v = H.unit(c.dir + c.dir:Cross(Vector3.yAxis) * .7) * H.DASH
			if W.gone == 0 then W.note(("the dummy dashes, %.2f s before the blast"):format(W.at + M.FUSE - t)) end
			W.gone += H.DASH * dt
			if W.gone >= M.SHAKE and not W.loose then
				W.loose, W.from, W.drift, W.look0 = t, onBody(W).Position, v.Unit, -c.dir
				W.note(("the tag comes loose, %.2f s before the blast"):format(W.at + M.FUSE - t))
			end
		elseif W.plan == "hug" then
			local to = H.flat(c.pos - d.pos)
			if to.Magnitude > 2.6 then v = to.Unit * H.RUN end
		end
	end
	d.vel = v
	if v.Magnitude > 1 then d.dir = v.Unit else d.dir = H.turn(d.dir, H.unit(H.flat(c.pos - d.pos)), 1 - math.exp(-14 * dt)) end
	d.pos += v * dt
end
function M.strike(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.at = t
	d.pos = H.flat(d.pos) + V3(0, H.O.Y, 0)
	d.state, d.p0, d.ran = "hit", d.pos, d.vel.Magnitude > 1
	d.face0 = d.ran and d.vel.Unit or d.dir
	f.body.CFrame = CFrame.lookAt(d.pos - c.dir * .6 + V3(0, 3, 0), d.pos + V3(0, 3, 0) + c.dir) * CFrame.Angles(rad(-90), 0, 0)
	d.pose = function() M.dummy(W) end
	if d.guard then
		W.blocked = true
		W.loose, W.from, W.drift, W.look0 = t, d.pos - c.dir * 1.2 + V3(0, 3, 0), -c.dir, -c.dir
		f.dKick:Emit(3) W.note("BLOCKED, the tag drops as a dud") return
	end
	W.back = c.dir:Dot(d.face0) > .35
	d.face = W.back and c.dir or -c.dir
	d.push = c.dir * M.PUSH + H.flat(d.vel) * .05
	W.hit = true
	W.damage(M.KICK)
	f.dKick:Emit(5)
	W.note(("HIT, the tag is on the %s; it goes off at %.2f"):format(W.back and "back" or "chest", t + M.FUSE))
end
function M.blast(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.blew = t
	local at = W.loose and fallen(W, t).Position or onBody(W).Position
	W.boom = V3(at.X, math.max(at.Y, H.O.Y + 1.2), at.Z)
	f.boom.CFrame = CF(W.boom)
	f.sparks:Emit(9) f.scraps:Emit(6) f.dSmoke:Emit(4)
	local function thrown(x, pos, face)
		local away = H.unit(H.flat(pos - W.boom))
		if not W.loose and x == d then away = H.unit(H.flat(d.pos - c.pos)) end -- who carries it always flies away from the caster, so you know where they come down
		return { from = H.flat(pos) + V3(0, H.O.Y, 0), away = away, face = face:Dot(away) > .2 and away or -away, was = face }
	end
	if near(W, W.boom) then
		W.dBlown = thrown(d, d.pos, d.vel.Magnitude > 1 and d.vel.Unit or d.dir)
		d.vel = Vector3.zero
		W.damage(M.BLAST)
		W.note(("BLAST hits the dummy, %.1f studs from it"):format((d.pos + V3(0, 3, 0) - W.boom).Magnitude))
	else W.note(("BLAST misses, dummy %.1f studs away"):format((d.pos + V3(0, 3, 0) - W.boom).Magnitude)) end
	local far = (c.pos + V3(0, 3, 0) - W.boom).Magnitude
	if far <= M.RADIUS then W.cBlown = thrown(c, c.pos, c.dir) W.note(("BLAST hits the caster too, %.1f studs"):format(far)) else W.note(("caster safe, %.1f studs away"):format(far)) end
end
local V0 = math.sqrt(2 * M.G * M.UP)
local AIRTIME = 2 * V0 / M.G
local function arc(b, a) -- place and height a seconds after the blast
	return b.from + b.away * M.OUT * (math.min(a, AIRTIME) / AIRTIME + (a > AIRTIME and .08 * H_out((a - AIRTIME) / .28) or 0)), math.max(0, V0 * a - M.G * a * a / 2)
end
function M.fly(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	local a = math.max(0, t - W.blew - M.STOP)
	if W.dBlown then d.pos, d.y = arc(W.dBlown, a) end
	if W.cBlown then W.c1, W.cy = arc(W.cBlown, a) c.pos = W.c1 end
	if a >= AIRTIME and not W.landed and (W.dBlown or W.cBlown) then W.landed = true f.feet.CFrame = CF((W.dBlown and d.pos or c.pos) + V3(0, .2, 0)) f.dFeet:Emit(4) end
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		slap = k({ free = true, torso = { 16, -14, 0, 0, 0, .25 }, head = { 10, 6 }, rl = { 96, 8 }, ll = { -8, 6 }, ra = { 60, -34 }, la = { 20, 46 } }),
		chamber = k({ free = true, torso = { -8, -20, 0, 0, 0, .2 }, head = { 10, 8 }, rl = { 104, 4 }, ll = { -14, 6 }, ra = { 78, -40 }, la = { 44, 40 } }),
		kick = k({ free = true, torso = { -34, -26, 0, 0, 0, -.2 }, head = { 28, 10 }, rl = { 97, 0 }, ll = { -26, 4 }, ra = { 84, -46 }, la = { 30, 74 } }),
		press = k({ free = true, torso = { -28, -24, 0, 0, 0, -.35 }, head = { 24, 10 }, rl = { 90, 0 }, ll = { -34, 4 }, ra = { 78, -44 }, la = { 24, 76 } }),
		setdown = k({ free = true, torso = { 14, 6, 0 }, head = { 0 }, rl = { 40, 8 }, ll = { -30, 8 }, ra = { 20, 30 }, la = { 30, 34 } }),
		-- the enemy
		fold = k({ torso = { 50 }, head = { 30 }, rl = { 66, 10 }, ll = { 40, 12 }, ra = { 92, 30 }, la = { 84, 36 } }),
		arch = k({ torso = { -30 }, head = { -30 }, rl = { -20, 10 }, ll = { -40, 12 }, ra = { -40, 56 }, la = { -30, 64 } }),
		skid = k({ free = true, torso = { 34, 0, 0 }, head = { 14 }, rl = { 36, 10 }, ll = { -26, 12 }, ra = { 40, 34 }, la = { 24, 40 } }),
		see = k({ free = true, torso = { 10, 0, 0 }, head = { 50 }, rl = { 22, 10 }, ll = { -20, 12 }, ra = { 62, -18 }, la = { 50, -14 } }), -- looks down at the tag, hands to it
		blown = k({ torso = { -26 }, head = { -20 }, rl = { 40, 26 }, ll = { 14, 30 }, ra = { 70, 96 }, la = { 60, 104 } }),
		spread = k({ torso = { -14 }, head = { -24 }, rl = { 58, 16 }, ll = { 26, 22 }, ra = { 120, 50 }, la = { 104, 62 } }),
	}
	return K
end
local function blownPose(W, x, fig, pos, y, first)
	local H, k = W.H, keys(W.H)
	local raw = W.t - W.press - W.blew
	local a = math.max(0, raw - M.STOP)
	local b = a - AIRTIME
	local front = x.face:Dot(x.away) < 0
	local lean = front and 1 or -1
	local TURN = H.LAND.TURN
	local face = H.turn(x.was, x.face, math.min(1, raw / .06))
	if H.landing({ d = { fig = fig, pos = pos }, t = W.t }, b, { air = k.spread, tip = 34 * lean, y = y, face = face }) then return end
	local T = H.mix(first, k.blown, H.out(raw / .05, 2))
	if a > .06 then T = H.mix(T, k.spread, H.ss(.06, AIRTIME - TURN, a)) end
	H.pose(fig, T, V3(pos.X, H.O.Y + y, pos.Z), face, 0, CFrame.Angles(rad(34 * lean * H.ss(0, AIRTIME - TURN, a)), 0, 0))
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local t = W.t - W.press
	local raw = t - W.at
	local a = math.max(0, raw - M.STOP)
	local shiver = raw < M.STOP and V3(math.noise(W.t * 120, 3), 0, math.noise(W.t * 120, 9)) * .3 or Vector3.zero
	if W.blocked then H.pose(d.fig, H.guard, d.pos + shiver, d.dir, 1) return end
	local idle = H.clip("combatidle", W.t, true)
	if W.blew and W.dBlown then blownPose(W, W.dBlown, d.fig, d.pos, d.y or 0, k.see) return end
	if a < M.STUN then
		local first = H.clip(d.ran and "sprint" or "combatidle", W.press + W.at, true)
		local hit = W.back and k.arch or k.fold
		local T = raw < M.STOP and H.mix(first, hit, H.out(raw / .04, 2)) or H.keys({ { 0, hit }, { .06, hit }, { .24, k.skid, "io" }, { M.STUN, k.see, "io" } }, a)
		d.dir = d.face
		H.pose(d.fig, T, d.pos + shiver, H.turn(d.face0, d.face, math.min(1, raw / .06)), math.min(1, raw / .05))
		return
	end
	local b = a - M.STUN
	if d.vel.Magnitude > 1 then H.pose(d.fig, H.mix(k.see, H.clip("sprint", W.t, true), H.ss(0, .1, b - (W.test.late or 0))), d.pos, d.dir, 0)
	elseif W.plan == "dash" and W.loose or W.blew then H.pose(d.fig, idle, d.pos, d.dir, 0)
	else H.pose(d.fig, k.see, d.pos, d.dir, 1) end
end
function M.draw(W, t)
	local H, c, d, f, k = W.H, W.c, W.d, W.fx, keys(W.H)
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0)
	elseif W.cBlown then blownPose(W, W.cBlown, c.fig, c.pos, W.cy or 0, idle)
	else
		local free = W.poseCasterFree(math.min(W.t, W.press + .05))
		local stop = W.at and math.clamp(t - W.at, 0, M.STOP) or 0
		local x = t - stop
		local out = M.LOCK + (W.blocked and M.BLOCKED or W.at and M.FREE or M.MISSED)
		local T = H.keys({ { 0, free }, { .07, k.slap, "out" }, { .13, k.chamber, "io" }, { M.LOCK, k.kick, "in" }, { .25, k.press, "out" }, { .32, k.press }, { .42, k.setdown, "io" }, { out, idle, "io" } }, x)
		H.pose(c.fig, T, c.pos, c.dir, math.min(1, t / .07) * (1 - H.ss(out - .12, out, x)))
	end
	-- the tag: hand, sole, body, loose
	local cf, flat, onSole
	if t > .02 and not W.blew then
		local rig = c.fig.rig
		local sole = rig["Right Leg"].CFrame * CF(0, -1.06, -.1) * CFrame.Angles(rad(-90), 0, 0) * CFrame.Angles(0, 0, 0)
		if W.loose then cf, flat = fallen(W, t)
		elseif W.at then cf = onBody(W)
		else cf = sole onSole = true end
	end
	local on = cf ~= nil
	local ink = 1
	if W.at and not W.blocked and not W.blew then
		-- pulses: from two to nine a second, never quite dark at the end
		local q = math.clamp((t - W.at) / M.FUSE, 0, 1)
		local beat = 2 * q + 3.4 * q * q
		local p = .5 + .5 * math.cos((beat * 1.6) * math.pi * 2)
		ink = 1 - math.clamp(p * (.7 + .3 * q) + .55 * H.ss(.6, 1, q), 0, 1)
	end
	local loose = W.loose ~= nil
	for n, p in { tag = f.tag, glow = f.glow, loose = f.loose, hot = f.hot } do
		local mine = on and ((n == "tag" or n == "glow") ~= loose) and (n == "tag" or n == "loose" or ink < .97)
		p.p.CFrame = mine and cf * (onSole and CFrame.Angles(0, 0, 0) or CFrame.identity) * p.mid or FAR
		if n == "glow" or n == "hot" then p.p.Transparency = math.clamp(ink, .02, 1) end
	end
	local lit = on and W.at and not W.blocked
	f.lamp.CFrame = lit and cf * CF(0, 0, -.3) or FAR
	f.light.Brightness = lit and 1.6 * (1 - ink) or 0
	f.fizz.Enabled = lit and (t - W.at) > M.FUSE * .35 or false
	-- the burst
	local a = W.blew and t - W.blew or -1
	local n = -1
	local last = 25 * M.STEP + 16 * M.STEP3
	if a >= 0 and a < last then n = a < 25 * M.STEP and math.floor(a / M.STEP) or 25 + math.floor((a - 25 * M.STEP) / M.STEP3) end
	if a > last then f.fire.Enabled = false end
	if n >= 0 then
		local sheet = n < 15 and 1 or n < 25 and 2 or 3
		local cell = sheet == 1 and n or sheet == 2 and n - 14 or n - 25
		for i, m in f.pic do
			m.ImageTransparency = i == sheet and (sheet == 3 and H.ss(12, 16, cell) or 0) or .996 -- never quite gone, or the next sheet is only fetched when it is needed
			if i == sheet then m.Position = UDim2.fromScale(-(cell % 4), -(cell // 4)) end
		end
		f.boom.CFrame = CF(W.boom + V3(0, math.max(1.1, H.O.Y + 4.3 - W.boom.Y) * H.out(a / .12, 2), 0)) -- the fire rises, or the ground would cut it off flat
		f.light.Range, f.light.Brightness = 20, 1.7 * (1 - H.ss(.05, .7, a))
		f.lamp.CFrame = CF(W.boom + V3(0, 1, 0))
	end
end
function M.shake(W, t)
	if W.blew then return .5 * math.max(0, 1 - (t - W.blew) / .3) ^ 2 end
	return W.at and .26 * math.max(0, 1 - (t - W.at) / .18) ^ 2 or 0
end
return M
