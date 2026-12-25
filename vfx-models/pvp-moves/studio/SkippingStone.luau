-- 1 Skipping Stone (E). A flat stone from low beside the hip, 0.20 s; it skims over the ground at 95 studs/s, touching it every 9 studs, up to 60 studs. Hits the shins: the enemy goes down for half a second.
-- You keep running while you throw. Aim = where a good player points: ahead of a runner (H.lead).
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "skipping_stone", TELL = 0, LOCK = .20, SPEED = 95, REACH = 60, WIDE = 1.5, DAMAGE = 4, STUN = .5 }
local ROCK, DUST = Color3.fromRGB(178, 172, 162), Color3.fromRGB(152, 140, 124)
local HOP = 9
function M.start(W)
	local H, f = W.H, {}
	W.fx = f
	local p, mid = H.mesh("skipping_stone", "pebble", M.about.pebble, Enum.Material.Slate, ROCK)
	p.Size *= 1.3 f.stone, f.mid = p, CF(mid * 1.3) -- easier to see at 95 studs/s
	f.touch, f.fall = H.host(CF(0, -5000, 0), V3(.4, .2, .4)), H.host(CF(0, -5000, 0), V3(1.6, .2, 1.6))
	f.puff = H.dust(f.touch, { life = { .22, .4 }, speed = { 2, 5 }, size = { .9, 1.5 }, color = DUST, spread = Vector2.new(50, 50) })
	f.chips = H.chips(f.touch, { life = { .2, .35 }, speed = { 6, 13 }, size = .2, color = Color3.fromRGB(196, 184, 164), spread = Vector2.new(50, 50) })
	f.dust = H.dust(f.fall, { life = { .35, .6 }, speed = { 3, 6 }, size = { 1.1, 1.8 }, color = DUST, spread = Vector2.new(70, 70) })
	-- a thin pale line in the air behind it
	local t, a, b = Instance.new("Trail"), Instance.new("Attachment"), Instance.new("Attachment")
	a.Position, b.Position = V3(0, .24, 0), V3(0, -.24, 0)
	a.Parent, b.Parent = p, p
	t.Attachment0, t.Attachment1, t.FaceCamera, t.Lifetime, t.Enabled = a, b, true, .16 * H.slow, false
	t.Color, t.LightInfluence, t.Transparency, t.WidthScale, t.Parent = ColorSequence.new(Color3.fromRGB(232, 224, 208)), 1, NumberSequence.new(.55, 1), NumberSequence.new(1, .2), p
	f.trail = t
end
local function high(s) return .28 + .75 * math.abs(math.sin(math.pi * s / HOP)) end
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	c.pos += c.vel * math.max(0, t < .3 and 1 or 1 - (t - .3) / .2) * dt -- keeps running, slows down after the throw
	if t >= M.LOCK and not W.dir then
		local to = H.lead(c.pos, d.pos, d.vel, M.SPEED)
		W.dir = H.unit(H.flat(to - c.pos)) c.dir = W.dir
		W.from, W.s = c.pos + W.dir * 1.6 + W.dir:Cross(Vector3.yAxis) * .9, 0
		W.dir = H.unit(H.flat(to - W.from))
		f.trail.Enabled = true
		W.note(("throw: dummy %.1f studs away"):format((d.pos - c.pos).Magnitude))
	end
	if W.dir and not W.hit and not W.gone then
		local s0 = W.s
		W.s += M.SPEED * dt
		W.at = W.from + W.dir * W.s + V3(0, high(W.s), 0)
		if s0 // HOP ~= W.s // HOP then f.touch.CFrame = CF(W.from + W.dir * W.s + V3(0, .15, 0)) f.puff:Emit(2) f.chips:Emit(3) end
		local box = CFrame.lookAt(W.at, W.at + W.dir)
		if (W.touch(box, V3(M.WIDE, .9, M.SPEED * dt + .7))) then
			W.hit, W.t0 = true, t
			d.state, d.p0, d.run = "trip", d.pos, d.vel
			d.face = d.vel.Magnitude > 1 and d.vel.Unit or -W.dir -- a runner falls the way they ran, one who stands falls towards the thrower
			d.pose = function() M.dummy(W) end
			f.touch.CFrame = CF(W.at) f.puff:Emit(3) f.chips:Emit(5)
			W.damage(M.DAMAGE)
			W.note(("HIT after %.0f studs of flight"):format(W.s))
		elseif W.s > M.REACH then W.gone = true W.note(("MISS, closest %.1f studs"):format(W.near or 99)) end
		W.near = math.min(W.near or 99, H.flat(d.pos - W.at).Magnitude)
	end
	if W.hit then
		local a = math.max(0, t - W.t0 - .04) -- 0.04 s hit stop
		local slide = d.run.Magnitude > 1 and d.run * .22 or d.face * 1.4
		d.pos = d.p0 + slide * H.out(a / .42, 2.2)
		if a > .2 and not W.down then W.down = true f.fall.CFrame = CF(d.pos + d.face * 1.2 + V3(0, .2, 0)) f.dust:Emit(5) end
	end
end
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		wind = k({ torso = { 24, -52, 6 }, head = { -14, 40 }, rl = { -8, 16 }, ll = { 62, 10 }, ra = { -44, 52 }, la = { 58, 34 } }),
		throw = k({ torso = { 34, 26, -4 }, head = { -26, -20 }, rl = { 2, 14 }, ll = { 74, 10 }, ra = { 48, 38 }, la = { -30, 36 } }),
		follow = k({ torso = { 30, 58, -6 }, head = { -20, -48 }, rl = { -14, 12 }, ll = { 66, 8 }, ra = { 74, -34, -20 }, la = { -46, 30 } }),
		-- the dummy: feet taken away, catches itself on its hands, one foot under it, up again. Never flat on the ground (owner, 25 December)
		swept = k({ torso = { 38 }, head = { -10 }, rl = { -34, 8 }, ll = { -58, 10 }, ra = { 96, 40 }, la = { 74, 50 } }),
		hands = k({ torso = { 64 }, head = { -34 }, rl = { -2, 10 }, ll = { -8, 14 }, ra = { 70, 14 }, la = { 62, 20 } }),
		swing = k({ torso = { 66 }, head = { -34 }, rl = { 62, 66 }, ll = { -6, 14 }, ra = { 68, 8 }, la = { 40, 34 } }), -- the leg comes round the side, so the body stays low
	}
	return K
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local a = math.max(0, W.t - W.press - W.t0 - .04)
	local s, crouch = M.STUN, H.crouch()
	local start = d.run.Magnitude > 1 and H.clip("sprint", W.press + W.t0, true) or H.clip("combatidle", W.t, true)
	local T = H.keys({ { 0, start }, { .07, k.swept, "out" }, { .2, k.hands, "in" }, { s - .22, k.hands }, { s - .13, k.swing, "in" }, { s - .04, crouch, "io" }, { s, crouch }, { s + .2, H.clip("combatidle", W.t, true), "io" } }, a)
	local hop = .7 * math.sin(math.clamp(a / .16, 0, 1) * math.pi)
	H.pose(d.fig, T, d.pos + V3(0, hop, 0), d.face, H.ss(.06, .2, a) * (1 - H.ss(s + .1, s + .2, a)))
end
function M.draw(W, t)
	local H, c, f, k = W.H, W.c, W.fx, keys(W.H)
	local free = W.poseCasterFree(W.t)
	if t > .3 then free = H.mix(free, H.clip("combatidle", W.t, true), H.ss(.32, .5, t)) end -- it has stopped running
	if t <= 0 then H.pose(c.fig, free, c.pos, c.dir, 0)
	else
		local T = H.keys({ { 0, free }, { .12, k.wind, "out" }, { M.LOCK, k.throw, "in" }, { .28, k.follow, "out" }, { .38, k.follow }, { .56, free, "io" } }, t)
		if c.vel.Magnitude > 1 then local w = H.mix(free, T, .25) T["Right Leg"], T["Left Leg"] = w["Right Leg"], w["Left Leg"] end -- the legs go on running
		H.pose(c.fig, T, c.pos, c.dir, math.clamp(math.min(t / .08, (.56 - t) / .15), 0, 1))
	end
	if t < M.LOCK then f.stone.CFrame = t > .03 and CF(H.hand(c.fig)) * f.mid or CF(0, -5000, 0)
	elseif W.hit then -- it jumps up and rolls out
		local a = t - W.t0
		f.trail.Enabled = false
		f.stone.CFrame = H.thrown(W.at, W.dir * 12 + V3(0, 15, 0), V3(.6, .7, .2).Unit, 16, a, H.O.Y, .1) * f.mid
	elseif W.at then f.stone.CFrame = CFrame.lookAt(W.at, W.at + W.dir) * CFrame.Angles(rad(8), -t * 40, 0) * f.mid end
end
function M.shake() return 0 end
return M
