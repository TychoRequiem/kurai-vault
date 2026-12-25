-- 8 Stone Kick-up. Press 0; the foot comes down at 0.18 s and picks the spot where the enemy will be at 0.58 s if nothing changes; cracks light up there; at 0.58 s a block of ground shoots up, leaning towards you.
-- Who stands on it goes 12 studs up (the height of the game's own launcher) and falls towards the caster.
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { LOCK = .18, HIT = .58, REACH = 32, WIDE = 5.4, UP = 12, DAMAGE = 8, LEAN = 24 }
local ROCK, DUST, CHIP = Color3.fromRGB(204, 182, 154), Color3.fromRGB(152, 140, 124), Color3.fromRGB(132, 118, 100)
local CARRY = 5.6 -- it rides up on the block this far before it is thrown
local STOP0, STOP = .055, .05 -- hit stop: this long after the hit, for this long
M.about = nil -- filled by the caller: about.json of the meshes
local rng = Random.new(8)
local function u(t) -- the clock of stone and dummy: stands still during the hit stop
	local a = M.HIT + STOP0
	return t < a and t or t < a + STOP and a or t - STOP
end

function M.start(W)
	local H, f = W.H, {}
	W.fx = f
	local function piece(n, col) local p, mid = H.mesh("stone_kickup", n, M.about[n], Enum.Material.Slate, col or ROCK) return { p = p, mid = CF(mid) } end
	f.ram, f.side = piece("ram"), piece("side", ROCK:Lerp(Color3.new(), .08))
	f.ridge, f.fly = {}, {}
	for i = 1, 5 do f.ridge[i] = piece("plate" .. i % 3, ROCK:Lerp(Color3.new(1, 1, 1), .06 * (i % 2))) end
	for i, p in f.ridge do local k = 1.35 + .12 * i p.p.Size *= k p.mid = CF(p.mid.Position * k) end -- the ridge grows towards the enemy
	for i = 1, 4 do f.fly[i] = piece("plate" .. (i - 1) % 3, ROCK:Lerp(Color3.new(1, 1, 1), .1)) end
	local function crack() local k = game.ReplicatedStorage.Kurai.InkParts.Cracks:Clone() k.CFrame, k.Parent = CF(0, -5000, 0), H.fx local d = k.Cold d.Color3, d.Transparency = Color3.fromRGB(44, 36, 32), 1 local h = d:Clone() h.UVOffset, h.Color3, h.ZIndex, h.Parent = Vector2.new(0, .5), Color3.fromRGB(255, 230, 184), d.ZIndex + 1, k return { k = k, cold = d, hot = h } end
	f.crack, f.foot = crack(), crack()
	f.hostFoot, f.hostRun, f.hostUp = H.host(CF(0, -5000, 0), V3(1.4, .3, 1.4)), H.host(CF(0, -5000, 0), V3(.8, .3, .8)), H.host(CF(0, -5000, 0), V3(3.2, .4, 3.2))
	f.dFoot = H.dust(f.hostFoot, { life = { .35, .6 }, speed = { 4, 8 }, size = { 1.3, 2.1 }, color = DUST, spread = Vector2.new(65, 65), drag = 5 })
	f.dRun = H.dust(f.hostRun, { life = { .3, .5 }, speed = { 2, 4 }, size = { .9, 1.5 }, color = DUST, spread = Vector2.new(40, 40), rate = 26 })
	f.dUp = H.dust(f.hostUp, { life = { .55, 1 }, speed = { 7, 15 }, size = { 2.2, 3.8 }, color = DUST, spread = Vector2.new(62, 62), drag = 5, a = .08 })
	f.chips = H.chips(f.hostUp, { life = { .4, .7 }, speed = { 14, 30 }, size = .42, color = CHIP })
end

---------------------------------------------------------------- the test itself: every 1/120 s
function M.step(W, t, dt)
	local H, c, d = W.H, W.c, W.d
	-- the caster keeps running until the stomp, then slides out
	local v = t < M.LOCK and 1 or math.max(0, 1 - (t - M.LOCK) / .12)
	c.pos += c.vel * v * dt
	if t >= M.LOCK and not W.spot then
		local to = d.pos + d.vel * (M.HIT - M.LOCK) - c.pos
		local far = math.min(to.Magnitude, M.REACH)
		W.from, W.spot = c.pos, c.pos + H.unit(to) * far
		W.back = -H.unit(to) -- towards the caster
		c.dir = H.unit(to)
		W.fx.dir = c.dir
		W.note(("lock: spot %.1f studs from the caster, dummy %.1f away from it"):format(far, (W.spot - d.pos).Magnitude))
		W.fx.hostFoot.CFrame = CF(c.pos + c.dir * 1.2 + V3(0, .2, 0)) W.fx.dFoot:Emit(5)
		W.fx.dRun.Enabled = true
	end
	if not W.spot then return end
	local run = math.clamp((t - M.LOCK) / .24, 0, 1)
	W.fx.hostRun.CFrame = CF(W.from:Lerp(W.spot, .1 + .8 * run) + V3(0, .2, 0))
	if run >= 1 and W.fx.dRun.Enabled then W.fx.dRun.Enabled = false end
	if t >= M.HIT and not W.up then
		W.up = true
		W.fx.hostUp.CFrame = CF(W.spot + V3(0, .3, 0)) W.fx.dUp:Emit(8) W.fx.chips:Emit(9)
	end
	-- the hit area grows with the block: 5.4 x 5.4 studs, up to 7 high, for 0.08 s
	if t >= M.HIT and t <= M.HIT + .08 and not W.hit then
		local tall = 7 * math.clamp((t - M.HIT) / .06, .15, 1)
		local cf = CFrame.lookAt(W.spot, W.spot + W.back) * CF(0, tall / 2, 0)
		if (W.touch(cf, V3(M.WIDE, tall, M.WIDE))) then
			W.hit, W.at = true, t
			d.state, d.p0, d.kick = "up", d.pos, W.back * 9 + d.vel * .15
			d.face = W.back:Dot(d.dir) >= -.2 and W.back or -W.back
			d.pose = function() M.dummy(W) end
			W.damage(M.DAMAGE)
			W.note(("HIT, %.1f studs from the middle of the spot"):format((d.pos - W.spot).Magnitude))
		end
	elseif t > M.HIT + .08 and not W.hit and not W.missed then
		W.missed = true W.note(("MISS by %.1f studs"):format((d.pos - W.spot).Magnitude))
	end
	if W.hit then
		local a = u(t) - W.at
		if a < STOP0 then d.y = CARRY * H.out(a / STOP0, 2) d.pos = d.p0 + W.back * 1.1 * H.out(a / STOP0, 2)
		else
			local b, g = a - STOP0, 120
			local v0 = math.sqrt(2 * g * (M.UP - CARRY))
			d.y = math.max(0, CARRY + v0 * b - g * b * b / 2)
			local land = (v0 + math.sqrt(v0 * v0 + 2 * CARRY * g)) / g
			W.land = W.at + STOP0 + land
			d.pos = d.p0 + W.back * 1.1 + d.kick * (math.min(b, land) + H.out((b - land) / .3, 2) * .1 * (b > land and 1 or 0))
			if b > land and not W.landed then W.landed = true W.fx.hostFoot.CFrame = CF(d.pos + V3(0, .2, 0)) W.fx.dFoot:Emit(5) W.note(("down again, %.1f studs from the caster"):format((d.pos - c.pos).Magnitude)) end
		end
	end
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		lift = k({ torso = { -16, 14, 8 }, head = { 14, -10 }, rl = { 96, 26, 14 }, ll = { -20, 4 }, ra = { -34, 58 }, la = { 70, 44 } }),
		stomp = k({ torso = { 26, 8, 0 }, head = { -12 }, rl = { 62, 8 }, ll = { -14, 8 }, ra = { -48, 24 }, la = { -30, 30 } }),
		sink = k({ torso = { 36, 14, 0 }, head = { -22 }, rl = { 76, 10 }, ll = { -8, 10 }, ra = { 6, 14 }, la = { 20, 22 } }),
		deep = k({ torso = { 44, 24, -4 }, head = { -30 }, rl = { 86, 12 }, ll = { -6, 12 }, ra = { -26, 18 }, la = { 34, 18 } }),
		heave = k({ torso = { -16, -10, 0 }, head = { -4 }, rl = { 22, 8 }, ll = { -30, 8 }, ra = { 168, 10 }, la = { 128, 24 } }),
		hold = k({ torso = { -10, -8, 0 }, head = { -8 }, rl = { 20, 8 }, ll = { -24, 8 }, ra = { 176, 14 }, la = { 112, 30 } }),
		-- the dummy: knees shoved up, then thrown over backwards (landing: H.landing)
		crush = k({ torso = { 24 }, head = { 24 }, rl = { 78, 12 }, ll = { 58, 14 }, ra = { -20, 50 }, la = { -34, 44 } }),
		flung = k({ torso = { -18 }, head = { -26 }, rl = { 46, 14 }, ll = { 20, 10 }, ra = { 150, 34 }, la = { 128, 46 } }),
	}
	return K
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local a = u(W.t - W.press) - W.at
	local fall = (W.land or 9) - W.at
	if a < STOP0 then
		H.pose(d.fig, H.mix(k.crush, k.crush, 0), d.pos + V3(0, d.y, 0), d.face, 0, CFrame.Angles(rad(10), 0, 0))
		return
	end
	local b = a - STOP0
	-- over backwards in the air; on the way down the shared landing takes over: upright, on the feet
	local x = a - fall
	local top = fall - STOP0 - H.LAND.TURN
	local function tip(q) return 10 + 62 * H.out(q / top, 1.6) end
	if H.landing(W, x, { air = k.flung, tip = tip(top), y = d.y, face = d.face }) then return end
	H.pose(d.fig, H.keys({ { 0, k.crush }, { .12, k.flung, "out" } }, b), V3(d.pos.X, H.O.Y + d.y, d.pos.Z), d.face, 0, CFrame.Angles(rad(tip(b)), 0, 0))
end
function M.draw(W, t)
	local H, c, f, k = W.H, W.c, W.fx, keys(W.H)
	local free = W.poseCasterFree(math.min(W.t, W.press + M.LOCK))
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, free, c.pos, c.dir, 0)
	else
		local T = H.keys({ { 0, free }, { .1, k.lift, "out" }, { M.LOCK, k.stomp, "in" }, { .27, k.sink, "out" }, { .5, k.deep, "io" }, { M.HIT + .01, k.heave, "in" }, { .86, k.hold, "out" }, { 1.08, idle, "io" } }, t)
		local hop = t < M.LOCK and 1.5 * H.out(t / .1, 2) * (1 - H.ss(.11, M.LOCK, t)) or 0 -- up on the toes, then the whole weight comes down
		H.pose(c.fig, T, c.pos + V3(0, hop, 0), c.dir, math.clamp(math.min(t / .1, (1.08 - t) / .2), 0, 1))
	end
	if not W.spot then return end
	local s = u(t)
	-- cracks: at the foot and, brighter and brighter, at the spot
	local function crack(q, at, size, grow, glow, gone)
		q.k.Size, q.k.CFrame = V3(size, .05, size), CF(at + V3(0, .06, 0)) * CFrame.Angles(0, 1.1, 0)
		q.cold.Transparency = math.max(1 - grow, gone)
		q.hot.Transparency = math.max(1 - glow, gone)
		q.hot.EmissiveStrength = 1.1 * glow
	end
	local run = math.clamp((t - M.LOCK) / .24, 0, 1)
	crack(f.foot, W.from + c.dir * 1.2, 3.6, H.ss(0, .15, t - M.LOCK), 0, H.ss(.9, 1.4, t))
	crack(f.crack, W.spot, 4.4 + 3.4 * H.out((t - M.LOCK) / .3, 2), H.ss(0, .08, t - M.LOCK), .35 * H.ss(0, .06, t - M.LOCK) + .65 * H.ss(.15, .38, t - M.LOCK) - H.ss(0, .25, t - M.HIT), H.ss(1.5, 1.95, t))
	-- the ground breaks open towards the spot
	local face = CFrame.lookAt(Vector3.zero, W.back)
	local long = (W.spot - W.from).Magnitude
	for i, p in f.ridge do
		local at = M.LOCK + .24 * (i / 5.4)
		local e = H.out((t - at) / .07, 2) - 1.4 * H.ss(1.05 + i * .03, 1.45 + i * .03, t)
		local side = (i % 2 * 2 - 1) * .55
		local foot = W.from:Lerp(W.spot, (2.8 + (long - 6.6) * (i - 1) / 4) / long) + face.RightVector * side
		p.p.CFrame = t < at and CF(0, -5000, 0) or CF(foot + V3(0, -1.3 + 1.6 * e, 0)) * face * CFrame.Angles(rad(38 + 7 * i % 3), rad(25 * side), rad(-26 * side)) * p.mid
	end
	-- the block: out of the ground in 0.06 s, a little too far, stands, sinks
	local x = s - M.HIT
	local function rise(q, wait, tall) return -tall * (1 - H.out((q - wait) / .06, 2)) + .5 * math.sin(math.clamp((q - wait - .03) / .13, 0, 1) * math.pi) - (tall + 1) * H.ss(.85, 1.25, q) end
	local away = -W.back
	local lean = CFrame.Angles(rad(-M.LEAN), 0, 0)
	local shake = (x > 0 and x < .1) and V3(math.noise(t * 90, 2) * .12, 0, math.noise(t * 90, 5) * .12) or Vector3.zero
	f.ram.p.CFrame = x < 0 and CF(0, -5000, 0) or CF(W.spot + away * 1.7 + shake) * face * lean * CF(0, rise(x, 0, 8.6), 0) * f.ram.mid
	f.side.p.CFrame = x < 0 and CF(0, -5000, 0) or CF(W.spot + away * .4 + face.RightVector * 2.3) * face * CFrame.Angles(rad(-34), rad(20), rad(-14)) * CF(0, rise(x, .03, 4.2), 0) * f.side.mid
	-- broken paving that lay on it
	for i, p in f.fly do
		local a = (i - .5) / 4 * math.pi * 2
		local v = face * V3(math.cos(a) * (6 + i), 17 + 4 * (i % 3), -7 + math.sin(a) * 6)
		local p0 = W.spot + face * V3(math.cos(a) * 1.5, .4, math.sin(a) * 1.3)
		if x < 0 then
			local swell = H.ss(.2, .4, t - M.LOCK) * .28 -- the paving lifts a little before it breaks
			p.p.CFrame = swell > 0 and CF(p0 - V3(0, .62 - swell, 0)) * CFrame.Angles(rad(12 * math.sin(a)), a, rad(12 * math.cos(a))) * p.mid or CF(0, -5000, 0)
		else
			local cf = H.thrown(p0, v, V3(math.sin(a), .3, math.cos(a)).Unit, 9 + i, x, H.O.Y, .2)
			p.p.CFrame = cf * CFrame.Angles(0, a, 0) - V3(0, 1.2 * H.ss(1.1, 1.4, x), 0)
		end
	end
end
function M.shake(W, t)
	if not W.up then return t > M.LOCK and t < M.LOCK + .12 and .1 or 0 end
	return .32 * math.max(0, 1 - (t - M.HIT) / .28) ^ 2
end
return M
