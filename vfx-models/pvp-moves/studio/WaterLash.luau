-- 5 Water Lash (D). Water winds round the right arm 0.28 s, then a whip of water sweeps through the half circle in front in 0.22 s. Reach 16 studs, nothing within 5.
-- It starts on the side you hold (test.go = "left"; without: right), so it cuts off who runs or dashes that way. Who goes the other way gets out.
-- Who is hit loses their feet, is swept along to the left and lands on them. Beaten by staying close, by jumping, or by being out of reach.
-- The whip = six bodies of water shown one after the other while they turn round the caster; one painted picture, grey with cover, the part's colour is the water.
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "water_lash", TELL = 0, LOCK = .28, SWEEP = .22, FROM = 104, TO = -92, NEAR = 5, REACH = 16, DAMAGE = 9, FREE = .84, STOP = .05, UP = 3, G = 120 }
local PIC, DROP, MIST = "rbxasset://n2r/pvp/water_lash/water.png", "rbxasset://n2r/pvp/water_lash/drop.png", "rbxasset://n2r/pvp/smoke_step/smoke_film.png"
local WATER, SPRAY, DUST = Color3.fromRGB(30, 118, 176), Color3.fromRGB(206, 232, 244), Color3.fromRGB(152, 140, 124)
M.Pictures = { PIC, DROP, MIST }
M.AGE = .5 -- see SmokeStep: only for filming in the editor
-- the same as STAGE in src/water_lash.py: reach of the tip and how far the tip hangs back, per body
local STAGE = { { 8.5, 78 }, { 13.5, 62 }, { 16.3, 46 }, { 16.6, 38 }, { 16.6, 44 }, { 16.2, 56 } }
local WHEN = { 0, .045, .09, .14, .19, .245, 9 } -- after the lock
local FALL = .46 -- the last body lets go, falls and is gone

function M.start(W)
	local H, f = W.H, { lash = {} }
	W.fx = f
	local function piece(n) local p, mid = H.mesh("water_lash", n, M.about[n], Enum.Material.SmoothPlastic, WATER) p.TextureID, p.Reflectance, p.CastShadow = PIC, .04, true return { p = p, mid = CF(mid), size = p.Size } end
	W.side = W.test.go == "left" and -1 or 1
	for i = 0, 5 do f.lash[i + 1] = piece((W.side < 0 and "lashL" or "lash") .. i) end
	f.coil, f.s0, f.s1 = piece("coil"), piece("splash0"), piece("splash1")
	local far = CF(0, -5000, 0)
	f.along, f.body, f.feet = H.host(far, V3(1, .8, 8)), H.host(far, V3(1.4, 2.4, 1.4)), H.host(far, V3(1.6, .2, 1.6))
	local function drops(host, o)
		local e = H.chips(host, { life = o.life, speed = o.speed, size = 1, color = SPRAY, spread = o.spread })
		e.Texture, e.Size, e.Squash = DROP, NumberSequence.new(o.size, o.size * .35), NumberSequence.new(0)
		e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(.8 * M.AGE, .1), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) })
		e.Drag, e.Acceleration, e.Rate = .5, V3(0, -80, 0), o.rate or 0
		return e
	end
	f.dAlong = drops(f.along, { life = { .4, .7 }, speed = { 8, 18 }, size = .32, spread = Vector2.new(28, 28), rate = 75 })
	f.dHit = drops(f.body, { life = { .45, .8 }, speed = { 14, 28 }, size = .36, spread = Vector2.new(70, 70) })
	f.mist = H.dust(f.body, { sheet = MIST, life = { .35, .5 }, speed = { 3, 7 }, size = { 1, 1 }, color = SPRAY, spread = Vector2.new(180, 180), drag = 5, pull = V3(0, -6, 0) })
	f.mist.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.2), NumberSequenceKeypoint.new(M.AGE, 2.6), NumberSequenceKeypoint.new(1, 2.6) })
	f.mist.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, .25), NumberSequenceKeypoint.new(.5 * M.AGE, .6), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) })
	f.dust = H.dust(f.feet, { life = { .3, .55 }, speed = { 4, 8 }, size = { 1, 1.7 }, color = DUST, spread = Vector2.new(70, 70) })
end
---------------------------------------------------------------- the sweep: degrees to the right of where the caster looks
local function angle(t) local x = math.clamp((t - M.LOCK) / M.SWEEP, 0, 1) return M.FROM + (M.TO - M.FROM) * (x * .72 + x * x * (3 - 2 * x) * .28) end
local function stage(t) for i = 6, 1, -1 do if t - M.LOCK >= WHEN[i] then return i end end return 1 end
local function lag(t, r) -- how far the water at r studs hangs behind the hand; between two bodies it goes over smoothly
	local i = stage(t) local a, b = STAGE[i], STAGE[math.min(6, i + 1)]
	local k = math.clamp((t - M.LOCK - WHEN[i]) / (math.min(WHEN[i + 1], 1) - WHEN[i]), 0, 1)
	local R, L = a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k
	return r <= R + .3 and L * math.clamp((r - 1.2) / (R - 1.2), 0, 1) ^ 1.7 or nil
end
local function to(dir, deg) local a = rad(deg) local r = dir:Cross(Vector3.yAxis) return dir * math.cos(a) + r * math.sin(a) end

function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	-- keeps running until the sweep, then slides out over the front foot
	c.pos += c.vel * (t < M.LOCK and 1 or math.max(0, 1 - (t - M.LOCK) / .2)) * dt
	if t >= 0 and t < M.LOCK then c.dir = H.turn(c.dir, H.unit(H.flat(d.pos - c.pos)), 1 - math.exp(-16 * dt)) end
	if t < M.LOCK then return end
	if not W.dir then
		W.dir = c.dir W.look = c.dir
		f.feet.CFrame = CF(c.pos + V3(0, .2, 0)) f.dust:Emit(4)
		W.note(("sweeps, dummy %.1f studs away, %.0f degrees to the right"):format((d.pos - c.pos).Magnitude, math.deg(math.atan2((d.pos - c.pos):Dot(W.dir:Cross(Vector3.yAxis)), (d.pos - c.pos):Dot(W.dir)))))
	end
	local x = t - M.LOCK
	f.dAlong.Enabled = x > .03 and x < .26
	local phi = angle(t)
	if x <= M.SWEEP + .05 and not W.hit then
		for r = M.NEAR + .9, M.REACH, 1.45 do
			local back = lag(t, r)
			if back and phi + back <= 90 then
				local out = to(W.dir, W.side * (phi + back))
				local at = c.pos + out * r + V3(0, 2.3, 0)
				if (W.touch(CFrame.lookAt(at, at + out), V3(2.4, 3.2, 1.8))) then M.hit(W, t, r, W.side * (phi + back)) break end
			end
		end
	elseif not W.hit and not W.missed then W.missed = true W.note(("MISS, dummy %.1f studs away, %.1f high"):format(H.flat(d.pos - c.pos).Magnitude, d.pos.Y - H.O.Y)) end
	if W.hit then
		local a = math.max(0, t - W.at - M.STOP)
		local b = math.min(a, W.air)
		d.y = math.max(0, W.v0 * b - M.G * b * b / 2)
		d.pos = d.p0 + d.kick * (b + (a > W.air and .08 * H.out((a - W.air) / .28, 2) or 0))
		if a >= W.air and not W.landed and not W.blocked then W.landed = true f.feet.CFrame = CF(d.pos + V3(0, .2, 0)) f.dust:Emit(4) W.note(("on their feet, %.1f studs from where they were"):format((d.pos - d.p0).Magnitude)) end
	end
end
function M.hit(W, t, r, deg)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.hit, W.at = true, t
	d.pos = H.flat(d.pos) + V3(0, H.O.Y, 0)
	d.state, d.p0, d.y = "hit", d.pos, 0
	local out = H.unit(H.flat(d.pos - c.pos))
	local left = -out:Cross(Vector3.yAxis) * W.side -- the way the whip goes
	d.left, d.kick = left, left * 15 + out * 5 + d.vel * .1
	d.face0, d.face = d.vel.Magnitude > 1 and d.vel.Unit or d.dir, H.unit(-out - left * .4)
	W.v0 = math.sqrt(2 * M.G * M.UP) W.air = 2 * W.v0 / M.G
	d.pose = function() M.dummy(W) end
	if d.guard then -- stays up, is pushed along a little, no damage
		W.blocked = true
		W.wet = CFrame.lookAt(d.pos + V3(0, 2.6, 0) - out, d.pos + V3(0, 2.6, 0) - out + left) d.kick = left * 5 W.air = .3 W.v0 = 0
		f.body.CFrame = W.wet * CFrame.Angles(rad(-65), 0, 0) f.dHit:Emit(8) f.mist:Emit(3)
		W.note("BLOCKED") return
	end
	W.damage(M.DAMAGE)
	W.wet = CFrame.lookAt(d.pos + V3(0, 2.4, 0), d.pos + V3(0, 2.4, 0) + left)
	f.body.CFrame = W.wet * CFrame.Angles(rad(-65), 0, 0) f.dHit:Emit(12) f.mist:Emit(4)
	W.note(("HIT at %.1f studs, %.0f degrees to the right"):format(r, deg))
end

---------------------------------------------------------------- poses
local function mirror(p) -- the same pose with left and right changed round
	local function limb(a) return a and { a[1], a[2], a[3], -(a[4] or 0) } end
	local function body(a) return a and { a[1], -(a[2] or 0), -(a[3] or 0), a[4], a[5], a[6] } end
	return { free = p.free, torso = body(p.torso), head = body(p.head), ra = limb(p.la), la = limb(p.ra), rl = limb(p.ll), ll = limb(p.rl) }
end
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		-- the enemy: legs swept to the left from under them, body tips over to the right
		swept = { torso = { 8, 0, 30 }, head = { -10, 0, 16 }, rl = { 20, 34 }, ll = { 14, 46 }, ra = { 40, 96 }, la = { 30, 100 } },
		spill = { torso = { -14, 0, 24 }, head = { -20 }, rl = { 48, 18 }, ll = { 24, 34 }, ra = { 80, 70 }, la = { 60, 88 } },
	}
	K = { [1] = { swept = k(K.swept), spill = k(K.spill) }, [-1] = { swept = k(mirror(K.swept)), spill = k(mirror(K.spill)) } }
	return K
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)[W.side]
	local a = W.t - W.press - W.at
	local b = math.max(0, a - M.STOP)
	local face = H.turn(d.face0, d.face, H.ss(0, .16, a))
	local from = H.clip(d.vel.Magnitude > 1 and "sprint" or "combatidle", W.press + W.at, true)
	if W.blocked then H.pose(d.fig, H.guard, d.pos + (a < .15 and V3(math.noise(W.t * 120, 3), 0, 0) * .25 or Vector3.zero), d.dir, 1) return end
	if H.landing(W, b - W.air, { air = k.spill, tip = 26, y = d.y, face = face }) then return end
	H.pose(d.fig, H.keys({ { 0, from }, { .05, k.swept, "out" }, { M.STOP + W.air - H.LAND.TURN, k.spill, "io" } }, a), V3(d.pos.X, H.O.Y + d.y, d.pos.Z), face, 0, CFrame.Angles(rad(26 * H.ss(0, .1, a)), 0, 0))
end
-- the caster's pose follows the whip: the arm points where the water leaves the hand
local function casterPose(H, t, side)
	local function k(p) return H.key(side < 0 and mirror(p) or p) end
	local w = H.ss(0, .2, t) -- winding up
	local phi = t < M.LOCK and M.FROM * w + 14 * H.ss(.18, .27, t) - 14 * H.ss(.27, M.LOCK, t) or angle(t)
	local s = math.clamp((M.FROM - phi) / (M.FROM - M.TO), 0, 1) * (t < M.LOCK and 0 or 1)
	local over = t > M.LOCK + M.SWEEP and H.out((t - M.LOCK - M.SWEEP) / .12, 2) or 0
	local turn = -.56 * phi + 10 * over
	local lift = 62 + 30 * H.ss(0, .35, s) - 26 * over -- the arm: from low behind, level through the middle, down at the end
	return k({ free = true, torso = { 12 + 12 * w + 10 * math.sin(s * math.pi), turn, 0, 0, 0, .25 * w * (1 - s) - .3 * s }, head = { 4, -.12 * phi },
		rl = { -34 + 74 * s, 10, .3 * turn }, ll = { 44 - 82 * s, 10, -.3 * turn },
		ra = { lift, 0, 0, -phi - 12 * over }, la = { 52 - 88 * s, 34 + 14 * s, 0, turn * .5 } })
end
local GONE = CF(0, -5000, 0)
function M.draw(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	local free = W.poseCasterFree(math.min(W.t, W.press + .05))
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0) return end
	local idle = H.clip("combatidle", W.t, true)
	local T = casterPose(H, t, W.side)
	if t < .1 then T = H.mix(free, T, H.out(t / .1, 2)) elseif t > M.FREE - .24 then T = H.mix(T, idle, H.ss(M.FREE - .24, M.FREE, t)) end
	H.pose(c.fig, T, c.pos, c.dir, math.min(1, t / .1) * (1 - H.ss(M.FREE - .16, M.FREE, t)))
	-- the coil: grows round the arm from the hand up, turns faster and faster, is gone when the whip leaves
	local arm = c.fig.rig[W.side < 0 and "Left Arm" or "Right Arm"].CFrame
	local g = H.out((t - .03) / .22, 2)
	local x = t - M.LOCK
	if t > .03 and x < .05 then
		local q = (.35 + .75 * g) * (1 - .7 * H.ss(0, .05, x))
		f.coil.p.Size = V3(f.coil.size.X * q, f.coil.size.Y * (.3 + .7 * g), f.coil.size.Z * q)
		f.coil.p.CFrame = arm * CF(0, -.35 - .35 * (1 - g), 0) * CFrame.Angles(0, -(t * 11 + t * t * 60) * W.side, 0) * CF(f.coil.mid.Position * V3(q, .3 + .7 * g, q))
	else f.coil.p.CFrame = GONE end
	-- the whip
	local now = W.dir and x < FALL and stage(t) or 0
	for i, p in f.lash do
		if i ~= now then p.p.CFrame = GONE
		else
			local phi = W.side * (angle(t) - 26 * H.out((x - M.SWEEP) / .2, 2) * (x > M.SWEEP and 1 or 0)) -- runs on a little after the arm stops
			local drop = math.max(0, x - WHEN[6]) -- the last body has let go of the hand
			local hand = H.flat(H.hand(c.fig, W.side < 0) - c.pos)
			local root = c.pos + hand - to(W.dir, phi) * math.min(1.3, hand.Magnitude)
			-- a body lives only 0.05 s; it grows a little in that time, so the change to the next one does not jump
			local a, b = STAGE[i], STAGE[math.min(6, i + 1)]
			local k = math.clamp((x - WHEN[i]) / (math.min(WHEN[i + 1], 1) - WHEN[i]), 0, 1)
			local grow = 1 + (b[1] / a[1] - 1) * k * .85
			local flat = 1 - .55 * H.ss(0, .2, drop)
			p.p.Size = V3(p.size.X * grow, p.size.Y * flat, p.size.Z * grow)
			p.p.CFrame = CF(root - V3(0, 45 * drop * drop, 0)) * CFrame.lookAt(Vector3.zero, W.dir) * CFrame.Angles(0, -rad(phi), 0) * CF(p.mid.Position * V3(grow, flat, grow))
			p.p.Transparency = H.ss(.1, FALL - WHEN[6], drop)
			local back = lag(t, 11) or 30
			local on = to(W.dir, phi + W.side * back)
			local at = c.pos + on * 11 + V3(0, 2.4, 0)
			f.along.CFrame = CFrame.lookAt(at, at + on) * CFrame.Angles(0, 0, rad(62) * W.side) -- drops leave with the motion, to the left and up
		end
	end
	-- the splash on the enemy, two shapes
	local y = W.hit and t - W.at or -1
	local at = W.wet and W.wet + d.kick * math.max(0, y - M.STOP) * .5 or GONE
	for i, p in { f.s0, f.s1 } do
		local a = i == 1 and y / .07 or (y - .07) / .16
		if y < 0 or a < 0 or a > 1 then p.p.CFrame = GONE
		else
			local q = i == 1 and .55 + .5 * H.out(a, 2) or .82 + .3 * H.out(a, 2)
			p.p.Size = p.size * q
			p.p.CFrame = at * CF(p.mid.Position * q) - V3(0, i == 2 and 1.6 * a * a or 0, 0)
			p.p.Transparency = i == 2 and H.ss(.45, 1, a) or 0
		end
	end
end
function M.shake(W, t)
	if W.hit then return .24 * math.max(0, 1 - (t - W.at) / .2) ^ 2 end
	return W.dir and .08 * math.max(0, 1 - (t - M.LOCK) / .22) or 0
end
return M
