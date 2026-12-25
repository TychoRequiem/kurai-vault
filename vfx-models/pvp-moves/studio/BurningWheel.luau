-- 13 Burning Wheel (B). Down into a crouch while the fire gathers round you, at 0.24 s a forward roll as a wheel of fire: 30 studs at 78/s, straight at where the enemy will be.
-- Three hits of 5: the wheel grinds into them and pushes them along, the third throws them up and forward in a burst and the wheel goes on through, under them. They land on their feet in front of you (H.landing).
-- Beaten by going sideways (dash, stop, turn, sidestep before it leaves), or by a block at the third hit: the wheel bounces off and the caster stands open. A block may go up between the hits.
-- Fire: the wheel is drawn with the shader of the game's own Fireball v10, so are the flames that stay on the ground; the burst is its own hit.
-- Test: test.guard = it blocks from the start; test.late = seconds after the first hit it gets its guard up
local V3, CF, rad, TAU = Vector3.new, CFrame.new, math.rad, math.pi * 2
local M = { Name = "burning_wheel", TELL = 0, LOCK = .24, SPEED = 78, REACH = 30, GAP = 3.1, GRIND = 34, HELD = 12, BEAT = .12, DAMAGE = 5, THROUGH = 9, UP = 4, G = 120, OUT = 20, TURNS = 5.2, OPENING = .16, FREE = .34, MISSED = .55, BOUNCE = .36, BOUNCED = .62, BLOCKER = .2 }
local A = "rbxasset://n2r/pvp/burning_wheel/"
local SIDE, BEHIND, FLAME = A .. "side2.png", A .. "behind2.png", A .. "flame2.png"
local FIRE = { "rbxassetid://126167629714075", "rbxassetid://75630079124093", "rbxassetid://104369000034402" }
local DUST, SMOKE, HOT = Color3.fromRGB(152, 140, 124), Color3.fromRGB(74, 68, 66), Color3.fromRGB(255, 190, 92)
local STEP, STEP3, BURNS = .0235, .034, .8
M.Pictures = { SIDE, BEHIND, FLAME, FIRE[1], FIRE[2], FIRE[3] }
M.AGE = .5 -- see SmokeStep: only for filming in the editor
local GONE = CF(0, -5000, 0)
local UNIT = 1.72 -- studs for one unit of the shader: the rim sits at 1.55 units
local HIGH = 3.1

local function board(host, pics, wide)
	local b = Instance.new("BillboardGui")
	b.Size, b.LightInfluence, b.Brightness, b.AlwaysOnTop, b.ClipsDescendants, b.Adornee, b.Parent = UDim2.fromScale(wide, wide), 0, 1.5, false, true, host, host
	local t = { gui = b, host = host, wide = wide, pic = {} }
	for i, id in pics do local m = Instance.new("ImageLabel") m.BackgroundTransparency, m.Size, m.Image, m.ImageTransparency, m.ZIndex, m.Parent = 1, UDim2.fromScale(4, 4), id, .996, i, b t.pic[i] = m end
	return t
end
local function cell(m, n) m.Position = UDim2.fromScale(-(n % 4), -(n // 4)) end
-- the Fireball's own hit: 41 moments over three sheets, a seconds after the start
local LAST = 25 * STEP + 16 * STEP3
-- fire right in front of the player's own eyes thins out, so they keep seeing the enemy
local function close(H, pos) return 1 - H.ss(5, 11.5, (pos - workspace.CurrentCamera.CFrame.Position).Magnitude) end
local function burn(H, b, a, thin)
	if a < 0 or a >= LAST then b.host.CFrame = GONE return end
	local n = a < 25 * STEP and math.floor(a / STEP) or 25 + math.floor((a - 25 * STEP) / STEP3)
	local s = n < 15 and 1 or n < 25 and 2 or 3
	local c = s == 1 and n or s == 2 and n - 14 or n - 25
	for i, m in b.pic do
		m.ImageTransparency = i == s and math.max(thin or 0, s == 3 and H.ss(12, 16, c) or 0) or .996
		if i == s then cell(m, c) end
	end
end

function M.start(W)
	local H, f = W.H, { patch = {} }
	W.fx, W.spots, W.spin = f, {}, 0
	f.wheel = H.host(GONE, Vector3.one * .2)
	f.side, f.behind = board(f.wheel, { SIDE }, 8 * UNIT), board(f.wheel, { BEHIND }, 7.4 * UNIT)
	f.boom = board(H.host(GONE, V3(2, 2, 2)), FIRE, 12)
	for i = 1, 5 do f.patch[i] = board(H.host(GONE, Vector3.one * .2), { FLAME }, 4.3 + (i * 7 % 4) * .4) end
	f.lamp = H.host(GONE, Vector3.one * .2)
	local l = Instance.new("PointLight") l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = Color3.fromRGB(255, 158, 84), 20, 0, false, f.lamp
	f.light = l
	f.feet, f.rim, f.touch = H.host(GONE, V3(1.6, .2, 1.6)), H.host(GONE, V3(1.6, 4.6, 3)), H.host(GONE, V3(1, 2.4, 1))
	local function squeeze(e, a, b) e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(.5 * M.AGE, b), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) }) return e end
	f.dFeet = squeeze(H.dust(f.feet, { life = { .35, .6 }, speed = { 4, 9 }, size = { 1.2, 2 }, color = DUST, spread = Vector2.new(65, 65) }), .15, .45)
	f.dSmoke = squeeze(H.dust(f.boom.host, { life = { .9, 1.4 }, speed = { 3, 7 }, size = { 3.2, 4.4 }, color = SMOKE, spread = Vector2.new(180, 180), drag = 3, pull = V3(0, 4, 0), z = -1 }), .35, .65)
	local function sparks(host, o)
		local e = H.chips(host, { life = o.life, speed = o.speed, size = o.size, color = HOT, spread = Vector2.new(o.wide, o.wide) })
		e.LightInfluence, e.LightEmission, e.Brightness, e.Drag, e.Acceleration, e.Rate = 0, 1, 3, 2, V3(0, -14, 0), o.rate or 0
		return e
	end
	f.sRim = sparks(f.rim, { life = { .3, .6 }, speed = { 5, 13 }, size = .2, wide = 60, rate = 45 })
	f.sHit = sparks(f.touch, { life = { .3, .65 }, speed = { 14, 30 }, size = .28, wide = 80 })
	if W.test.guard then W.d.guard = true end
end

---------------------------------------------------------------- the test itself
local function ends(W, t, why) W.stop, W.why, W.s0 = t, why, W.spin W.s1 = (math.ceil(W.spin / TAU + .2)) * TAU W.e0 = W.c.pos end
local function spot(W, t) -- a flame stays behind on the path, by turns left and right of the middle
	local n = #W.spots + 1
	if n <= 5 then W.spots[n] = { at = t, pos = W.c.pos - W.dir * 1.5 + W.dir:Cross(Vector3.yAxis) * (n % 2 * .9 - .45) } end
end
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	if t < M.LOCK then
		c.pos += c.vel * dt
		if t >= 0 then c.dir = H.turn(c.dir, H.unit(H.flat(H.lead(c.pos, d.pos + H.flat(d.vel) * (M.LOCK - t), H.flat(d.vel), M.SPEED) - c.pos)), 1 - math.exp(-18 * dt)) end
		return
	end
	if not W.dir then
		W.dir = H.unit(H.flat(H.lead(c.pos, d.pos, H.flat(d.vel), M.SPEED) - c.pos))
		c.dir, W.look, W.from = W.dir, W.dir, c.pos
		f.feet.CFrame = CF(c.pos + V3(0, .2, 0)) f.dFeet:Emit(5)
		W.next = 3.5
		W.note(("rolls, dummy %.1f studs away"):format(H.flat(d.pos - c.pos).Magnitude))
	end
	local gone = (c.pos - W.from).Magnitude
	if not W.stop then
		W.spin += M.TURNS * TAU * dt
		f.sRim.Enabled = true
		if gone >= W.next then W.next += 5.5 spot(W, t) end
		if not W.at then
			c.pos += W.dir * M.SPEED * dt
			local mid = c.pos + W.dir * .9 + V3(0, 2.7, 0)
			if (W.touch(CFrame.lookAt(mid, mid + W.dir), V3(4.2, 4.6, 4))) then M.first(W, t)
			elseif gone >= M.REACH then
				local to = H.flat(d.pos - c.pos)
				W.note(("MISS, dummy %.1f studs ahead, %.1f beside"):format(to:Dot(W.dir), (to - W.dir * to:Dot(W.dir)).Magnitude)) ends(W, t, "miss")
			end
		elseif not W.third then
			c.pos += W.dir * (d.guard and M.HELD or M.GRIND) * dt
			if W.test.late and not d.guard and t - W.at >= W.test.late then d.guard = true W.note("the guard goes up") end
			d.p1 = d.p1:Lerp(c.pos + W.dir * M.GAP, 1 - math.exp(-30 * dt)) d.pos = d.p1
			if t - W.at >= M.BEAT * W.count then M.beat(W, t) end
		else
			c.pos += W.dir * M.SPEED * dt
			if (c.pos - W.c3).Magnitude >= M.THROUGH then ends(W, t, "through") W.note(("comes out %.1f studs past the dummy"):format((c.pos - d.pos):Dot(W.dir))) end
		end
	else
		f.sRim.Enabled = false
		local a = t - W.stop
		if W.why == "blocked" then
			local x = math.min(a, M.BOUNCE)
			c.pos = W.e0 - W.dir * (17 * x + (a > M.BOUNCE and .9 * H.out((a - M.BOUNCE) / .2, 2) or 0))
			c.y = math.max(0, 2.6 * 4 * (x / M.BOUNCE) * (1 - x / M.BOUNCE))
			if a >= M.BOUNCE and not W.down then W.down = true f.feet.CFrame = CF(c.pos + V3(0, .2, 0)) f.dFeet:Emit(4) W.note(("the caster is down, %.1f studs away, open for %.2f s, the blocker is free since %.2f s"):format((d.pos - c.pos).Magnitude, M.BOUNCED, a - M.BLOCKER)) end
		else
			c.pos = W.e0 + W.dir * 5 * H.out(a / .3, 2.2)
			if a >= M.OPENING * .8 and not W.down then W.down = true f.feet.CFrame = CF(c.pos + W.dir * .8 + V3(0, .2, 0)) f.dFeet:Emit(5) end
		end
	end
	if W.third and not W.blocked then
		local b = t - W.third
		local x = math.min(b, W.air)
		d.y = math.max(0, W.v0 * x - M.G * x * x / 2)
		d.pos = d.p3 + W.dir * M.OUT * (x / W.air + (b > W.air and .06 * H.out((b - W.air) / .28, 2) or 0))
		if b >= W.air and not W.landed then W.landed = true f.touch.CFrame = CF(d.pos + V3(0, .2, 0)) W.note(("on their feet, %.1f studs from the caster"):format((d.pos - c.pos).Magnitude)) end
	elseif W.blocked then d.pos = d.p3 + W.dir * 1.6 * H.out((t - W.third) / .2, 2) end
end
function M.first(W, t)
	local H, c, d = W.H, W.c, W.d
	W.at, W.count, W.last = t, 0, t
	d.pos = H.flat(d.pos) + V3(0, H.O.Y, 0)
	d.state, d.p1, d.ran, d.face0 = "hit", d.pos, d.vel.Magnitude > 1, d.vel.Magnitude > 1 and d.vel.Unit or d.dir
	W.back = W.dir:Dot(d.face0) > .35
	d.face = W.back and W.dir or -W.dir
	d.pose = function() M.dummy(W) end
	M.beat(W, t)
end
function M.beat(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.count += 1 W.last = t
	f.touch.CFrame = CF(d.pos - W.dir * .8 + V3(0, 3, 0)) f.sHit:Emit(d.guard and 9 or 6)
	if not d.guard then W.hit = true W.damage(M.DAMAGE) end
	W.note(("%s %d"):format(d.guard and "BLOCKED" or "HIT", W.count))
	if W.count < 3 then return end
	W.third, W.c3, d.p3 = t, c.pos, d.pos
	if d.guard then W.blocked = true ends(W, t, "blocked") return end
	W.v0 = math.sqrt(2 * M.G * M.UP) W.air = 2 * W.v0 / M.G
	W.boom = d.pos + V3(0, 3.6, 0)
	f.dSmoke:Emit(3)
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		coil = k({ free = true, torso = { 56, -20, 0, 0, 0, .1 }, head = { 10, 12 }, rl = { 74, 10 }, ll = { -34, 12 }, ra = { -58, 30 }, la = { -44, 34 } }),
		dive = k({ torso = { 40 }, head = { 30 }, rl = { 60, 6 }, ll = { 20, 8 }, ra = { 150, 4 }, la = { 146, 4 } }),
		tuck = k({ torso = { 26 }, head = { 44 }, rl = { 124, 8 }, ll = { 116, 8 }, ra = { 86, -10 }, la = { 82, -10 } }),
		slide = k({ free = true, torso = { 34, 24, 0 }, head = { -4, -18 }, rl = { 66, 12 }, ll = { -46, 14 }, ra = { -36, 60 }, la = { 40, 62 } }),
		rest = k({ free = true, torso = { 28, 18, 0 }, head = { -2, -12 }, rl = { 52, 12 }, ll = { -36, 14 }, ra = { -16, 44 }, la = { 36, 46 } }),
		stun = k({ free = true, torso = { 40, 0, 5 }, head = { 30 }, rl = { 34, 14 }, ll = { -24, 16 }, ra = { 24, 26 }, la = { 18, 30 } }),
		-- the enemy
		a = k({ free = true, torso = { -22, 20, 6 }, head = { -24, 0 }, rl = { 34, 14 }, ll = { -30, 14 }, ra = { 70, 60 }, la = { 40, 74 } }),
		b = k({ free = true, torso = { -14, -22, -6 }, head = { -16, 0 }, rl = { 22, 16 }, ll = { -38, 14 }, ra = { 44, 76 }, la = { 74, 58 } }),
		pa = k({ free = true, torso = { 24, 20, 6 }, head = { -20, 0 }, rl = { 30, 14 }, ll = { -34, 14 }, ra = { -20, 66 }, la = { 30, 74 } }),
		pb = k({ free = true, torso = { 32, -20, -6 }, head = { -26, 0 }, rl = { -20, 14 }, ll = { 36, 14 }, ra = { 34, 74 }, la = { -20, 62 } }),
		up = k({ torso = { -20 }, head = { -24 }, rl = { 30, 24 }, ll = { 6, 28 }, ra = { 60, 100 }, la = { 50, 108 } }),
		fall = k({ torso = { -8 }, head = { -10 }, rl = { 56, 16 }, ll = { 26, 20 }, ra = { 104, 60 }, la = { 90, 70 } }),
	}
	return K
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local t = W.t - W.press
	local a = t - W.at
	local face = H.turn(d.face0, d.face, math.min(1, a / .06))
	local jolt = math.max(0, 1 - (t - W.last) / .07)
	local shiver = V3(math.noise(W.t * 90, 3), 0, math.noise(W.t * 90, 9)) * .35 * jolt
	if d.guard then
		local x = W.third and t - W.third or 0
		H.pose(d.fig, x > M.BLOCKER and H.mix(H.guard, H.clip("combatidle", W.t, true), H.ss(M.BLOCKER + .3, M.BLOCKER + .5, x)) or H.guard, d.pos + shiver, face, 1 - H.ss(.5, .7, x)) return
	end
	local p, q = W.back and k.pa or k.a, W.back and k.pb or k.b
	local first = H.clip(d.ran and "sprint" or "combatidle", W.press + W.at, true)
	local T = H.keys({ { 0, first }, { .05, p, "out" }, { M.BEAT, p }, { M.BEAT + .05, q, "out" }, { M.BEAT * 2, q } }, a)
	if not W.third then H.pose(d.fig, T, d.pos + shiver, face, math.min(1, a / .05)) return end
	local b = t - W.third
	local s = W.back and -1 or 1
	if H.landing(W, b - W.air, { air = k.fall, tip = 36 * s, y = d.y, face = d.face }) then return end
	T = H.mix(H.mix(T, k.up, H.out(b / .06, 2)), k.fall, H.ss(.06, W.air - H.LAND.TURN, b))
	H.pose(d.fig, T, V3(d.pos.X, H.O.Y + d.y, d.pos.Z), d.face, 0, CFrame.Angles(rad(36 * s * H.out(b / (W.air - H.LAND.TURN), 2)), 0, 0))
end
local function caster(W, t)
	local H, c, k = W.H, W.c, keys(W.H)
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0) return end
	if t < M.LOCK then
		local T = H.keys({ { 0, W.poseCasterFree(math.min(W.t, W.press + .05)) }, { .13, k.coil, "out" }, { M.LOCK, k.coil } }, t)
		H.pose(c.fig, T, c.pos, c.dir, math.min(1, t / .1)) return
	end
	local x = t - M.LOCK
	if not W.stop then
		local T = H.keys({ { 0, k.coil }, { .05, k.dive, "out" }, { .12, k.tuck, "io" } }, x)
		H.pose(c.fig, T, c.pos + V3(0, (HIGH - 3 + .1) * math.min(1, x / .06), 0), c.dir, 1 - math.min(1, x / .05), CFrame.Angles(-W.spin, 0, 0)) return
	end
	local a = t - W.stop
	local long = W.why == "blocked" and M.BOUNCE or M.OPENING
	local open = W.why == "blocked" and M.BOUNCE + M.BOUNCED or M.OPENING + (W.why == "miss" and M.MISSED or M.FREE)
	local spin = W.why == "blocked" and W.s0 - (W.s0 % TAU + TAU) * math.min(1, a / long) or W.s0 + (W.s1 - W.s0) * H.out(a / long, 1.6)
	local low = W.why == "blocked" and k.stun or k.slide
	local T = H.keys({ { 0, k.tuck }, { long * .6, k.tuck }, { long + .02, low, "io" }, { long + .14, W.why == "blocked" and k.stun or k.rest, "io" }, { open - .2, W.why == "blocked" and k.stun or k.rest }, { open, idle, "io" } }, a)
	H.pose(c.fig, T, c.pos + V3(0, c.y or 0, 0), c.dir, H.ss(long * .75, long, a) * (1 - H.ss(open - .14, open, a)), CFrame.Angles(-spin, 0, 0))
end
function M.draw(W, t)
	local H, c, f = W.H, W.c, W.fx
	caster(W, t)
	-- the wheel: gathers in the crouch, burns while it rolls, tears open when it stops
	local grow, clear = 0, 1
	if t > .03 and t < M.LOCK then local x = H.ss(.03, M.LOCK, t) grow, clear = .34 + .40 * x, 1 - .95 * H.ss(.03, .13, t)
	elseif W.dir and not W.stop then grow, clear = .74 + .26 * H.out((t - M.LOCK) / .07, 2), 0
	elseif W.stop then local a = (t - W.stop) / (W.blocked and .16 or .26) grow, clear = 1 + .16 * H.out(a, 2), H.ss(.1, 1, a) end
	local on = clear < .995
	local at = c.pos + V3(0, (t < M.LOCK and 1.6 + .9 * H.ss(.03, M.LOCK, t) or HIGH) + (c.y or 0), 0)
	if on then
		local dir = W.dir or c.dir
		local cam = workspace.CurrentCamera.CFrame
		local see = H.unit(at - cam.Position)
		local along = math.abs(dir:Dot(H.unit(H.flat(see)))) -- 1 = right from behind or in front, 0 = from the side
		local s = 1 - H.ss(.62, .84, along)
		local n = math.floor((t + 1) / .019) % 16
		local right = dir:Dot(cam.RightVector) >= 0
		for b, q in { [f.side] = s, [f.behind] = 1 - s } do
			local m = b.pic[1]
			m.ImageTransparency = math.max(1 - (1 - clear) * q, q < .02 and .996 or 0)
			cell(m, n)
			local w = b.wide * grow
			b.gui.Size = UDim2.fromScale(b == f.side and w * math.max(.45, math.sqrt(1 - along * along)) or w, w)
		end
		-- the picture from the side looks to the right; its middle lies 0.55 behind the hub
		if not right then f.side.pic[1].Position = UDim2.fromScale(-(n % 4), -(n // 4)) end
		f.side.gui.StudsOffsetWorldSpace = -dir * .55 * UNIT * grow
		f.behind.gui.StudsOffset = V3(0, 0, .5)
		f.wheel.CFrame = CF(at)
	else f.wheel.CFrame = GONE end
	f.rim.CFrame = W.dir and not W.stop and CFrame.lookAt(at, at - W.dir) * CFrame.Angles(rad(-40), 0, 0) or GONE
	-- the burst of the third hit and the flames that stay on the path
	local a = W.boom and t - W.third or -1
	burn(H, f.boom, a, W.boom and close(H, W.boom))
	if a >= 0 and a < LAST then f.boom.host.CFrame = CF(W.boom + V3(0, 1 * H.out(a / .14, 2), 0)) end
	for i, b in f.patch do
		local q = W.spots[i]
		local age = q and t - q.at or -1
		if age >= 0 and age < BURNS then
			local n = math.floor(age / BURNS * 16)
			cell(b.pic[1], n) b.pic[1].ImageTransparency = close(H, q.pos + V3(0, 2, 0))
			b.host.CFrame = CF(q.pos + V3(0, b.wide * 1.75 / 4.8, 0))
		else b.host.CFrame = GONE end
	end
	-- one lamp: in the wheel, then in the burst
	if a >= 0 then f.light.Brightness, f.light.Range = 2 * (1 - H.ss(.05, .8, a)), 24 f.lamp.CFrame = CF(W.boom + V3(0, 1, 0))
	else f.light.Brightness = 1.7 * (1 - clear) f.lamp.CFrame = on and CF(at + V3(0, .6, 0)) or GONE end
end
function M.shake(W, t)
	if W.third then return (W.blocked and .3 or .5) * math.max(0, 1 - (t - W.third) / .3) ^ 2 end
	if W.at then return .2 * math.max(0, 1 - (t - W.last) / .1) end
	return W.dir and not W.stop and .05 or 0
end
return M