-- 9 Hook Wind (C). Air winds round the arm 0.22 s, then a hooked throw: a sickle of wind flies out to the side you hold (test.go = "left"; without: right), bends round and comes in from the side.
-- 105 studs/s, 56 studs of curve (about 36 studs away), no homing: the whole curve is fixed when it leaves the hand. A block only covers 60 degrees to either side of where you look (the game's guard cone), so it goes round a block at the caster.
-- Test: test.watch = the dummy blocks and turns towards the wind; test.charge = the dummy dashes at the caster, inside the curve
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "hook_wind", TELL = 0, LOCK = .22, SPEED = 105, PATH = 56, OUT = .62, DAMAGE = 11, STOP = .05, PUSH = 7, SLIDE = .34, FREE = .66, CONE = 60, OVER = 9 }
local PIC = "rbxasset://n2r/pvp/hook_wind/wind2.png"
local AIR, DUST = ColorSequence.new(Color3.fromRGB(250, 255, 253), Color3.fromRGB(150, 226, 204)), Color3.fromRGB(176, 164, 146)
local WAKE = "rbxasset://n2r/pvp/hook_wind/wake2.png"
M.Pictures = { PIC, WAKE }
M.LONG = 17 -- studs of wake
M.AGE = .5 -- see SmokeStep: only for filming in the editor
local FAR = CF(0, -5000, 0)

function M.start(W)
	local H, f = W.H, {}
	W.fx, W.side = f, W.test.go == "left" and -1 or 1
	local function piece(n) local p, mid = H.mesh("hook_wind", n, M.about[n], Enum.Material.SmoothPlastic, Color3.new(1, 1, 1)) p.TextureID, p.CastShadow, p.Transparency = PIC, false, .02 return { p = p, mid = mid, size = p.Size } end
	f.s = { piece("bow0"), piece("bow1") }
	f.cut = { piece("slash"), piece("slash") }
	f.coil = piece("wound")
	-- the wake: a strip of torn air on the last studs of the curve. A beam is a cubic curve, just like the way the sickle flies
	local host = H.host(CF(H.O), Vector3.one * .2)
	local a, b, x = Instance.new("Attachment"), Instance.new("Attachment"), Instance.new("Beam")
	a.Parent, b.Parent = host, host
	x.Attachment0, x.Attachment1, x.FaceCamera, x.Segments, x.Width0, x.Width1 = a, b, true, 24, 1.2, 5
	x.Texture, x.TextureMode, x.TextureLength, x.TextureSpeed = WAKE, Enum.TextureMode.Stretch, 1, 0
	x.Color, x.LightInfluence, x.LightEmission, x.Brightness, x.Enabled, x.Parent = ColorSequence.new(Color3.new(1, 1, 1)), .6, 0, 1.1, false, host
	f.wake = { a = a, b = b, beam = x }
	f.low, f.body, f.feet = H.host(FAR, V3(2, .2, 1)), H.host(FAR, V3(1, 2, 1)), H.host(FAR, V3(1.4, .2, 1.4))
	local function squeeze(e, a, b)
		e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(.5 * M.AGE, b), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) })
		return e
	end
	f.dLow = squeeze(H.dust(f.low, { life = { .35, .55 }, speed = { 3, 7 }, size = { 1.1, 1.8 }, color = DUST, spread = Vector2.new(50, 50), rate = 30 }), .25, .55)
	f.dHit = squeeze(H.dust(f.body, { life = { .25, .42 }, speed = { 8, 16 }, size = { .8, 1.4 }, color = Color3.fromRGB(226, 244, 236), spread = Vector2.new(34, 34), drag = 7 }), .25, .55)
	f.dFeet = squeeze(H.dust(f.feet, { life = { .3, .55 }, speed = { 2, 5 }, size = { 1.1, 1.8 }, color = DUST, spread = Vector2.new(50, 50), rate = 26 }), .2, .5)
	f.chips = H.chips(f.body, { life = { .25, .45 }, speed = { 16, 30 }, size = .3, color = Color3.fromRGB(236, 255, 248), spread = Vector2.new(30, 30) })
end

---------------------------------------------------------------- the curve: out to the side, round, and in from just behind the line across
local function curve(H, a, q, side) -- a = where it leaves the hand, q = where it is to hit
	local to = H.flat(q - a)
	local D, fw = to.Magnitude, H.unit(to)
	local r = fw:Cross(Vector3.yAxis) * side
	local b, c = a + fw * D * .40 + r * D * M.OUT, a + fw * D * 1.08 + r * D * M.OUT
	local P, L = { a }, { 0 }
	for i = 1, 48 do
		local x = i / 48 local y = 1 - x
		P[i + 1] = a * y ^ 3 + b * 3 * y * y * x + c * 3 * y * x * x + q * x ^ 3
		L[i + 1] = L[i] + (P[i + 1] - P[i]).Magnitude
	end
	return P, L, L[49], { a, b, c, q }
end
local function on(W, s) -- point and direction s studs along the curve
	local P, L = W.P, W.L
	if s >= W.long then -- past the enemy it goes on, still turning, and dies out
		local e, x = W.tan, s - W.long
		local dir = W.H.turn(e, W.H.unit(-W.fw), math.clamp(x / 14, 0, 1))
		return P[49] + (e + dir).Unit * x, dir
	end
	for i = 2, 49 do
		if L[i] >= s then
			local k = (s - L[i - 1]) / (L[i] - L[i - 1])
			local a = (P[i] - P[i - 1]).Unit
			local b = P[i + 1] and (P[i + 1] - P[i]).Unit or a
			return P[i - 1]:Lerp(P[i], k), a:Lerp(b, k).Unit
		end
	end
end
local function throw(W, t)
	local H, c, d = W.H, W.c, W.d
	local from = H.flat(c.pos) + V3(0, H.O.Y + 2.9, 0)
	local T, q = .2, nil
	for _ = 1, 30 do
		q = H.flat(d.pos + d.vel * T) + V3(0, H.O.Y + 2.9, 0)
		local _, _, l = curve(H, from, q, W.side)
		T = l / M.SPEED
	end
	W.P, W.L, W.long, W.B = curve(H, from, q, W.side)
	if W.long > M.PATH then q = from + (q - from) * M.PATH / W.long W.P, W.L, W.long, W.B = curve(H, from, q, W.side) end
	W.last = math.min(W.long + M.OVER, M.PATH + 4)
	W.fw, W.tan = H.unit(H.flat(q - from)), (W.P[49] - W.P[48]).Unit
	c.dir, W.look = W.fw, W.fw
	W.gone = t
	W.note(("leaves the hand, dummy %.1f studs away, curve %.1f studs, there in %.2f s"):format(H.flat(d.pos - c.pos).Magnitude, W.long, W.long / M.SPEED))
end
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	c.pos += c.vel * (t < M.LOCK and 1 or math.max(0, 1 - (t - M.LOCK) / .16)) * dt
	if t < M.LOCK then
		if t >= 0 then c.dir = H.turn(c.dir, H.unit(H.flat(d.pos + d.vel * .25 - c.pos)), 1 - math.exp(-16 * dt)) end
	elseif not W.gone then throw(W, t) end
	if d.state == "free" and t >= .25 then
		if W.test.watch then
			if not d.guard then d.guard, d.vel = true, Vector3.zero W.note("the dummy blocks and turns to the wind") end
			local see = W.at3 or c.pos
			d.dir = H.turn(d.dir, H.unit(H.flat(see - d.pos)), 1 - math.exp(-22 * dt))
		elseif W.test.charge then
			local to = H.flat(c.pos - d.pos)
			if not W.charged and to.Magnitude > 4 then d.vel = to.Unit * H.DASH d.dir = to.Unit
			elseif not W.charged then W.charged = true d.vel = Vector3.zero W.note(("the dummy stands in front of the caster, who is free %.2f s later"):format(M.FREE - t)) end
		end
	end
	if not W.gone then return end
	local s = (t - W.gone) * M.SPEED
	if not W.at and not W.over then
		local p, dir = on(W, s)
		W.at3, W.dir3 = p, dir
		f.low.CFrame = CF(p.X, H.O.Y + .2, p.Z)
		f.dLow.Enabled = s > 3
		if s > 2.5 and (W.touch(CFrame.lookAt(p, p + dir), V3(4, 4.6, 3))) then M.strike(W, t, dir)
		elseif s >= W.last then W.over = t W.note(("MISS, dummy %.1f studs from the end of the curve"):format(H.flat(d.pos - W.P[49]).Magnitude)) end
		if W.at or W.over then f.dLow.Enabled = false end
	end
	if W.at then
		local a = math.max(0, t - W.at - M.STOP)
		d.pos = d.p0 + d.push * H.out(a / M.SLIDE, 1.9)
		f.feet.CFrame = CF(d.pos + V3(0, .2, 0))
		f.dFeet.Enabled = a > .06 and a < M.SLIDE - .06
	end
end
function M.strike(W, t, dir)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.at = t
	local way = H.unit(H.flat(dir))
	d.pos = H.flat(d.pos) + V3(0, H.O.Y, 0)
	d.state, d.p0, d.ran = "hit", d.pos, d.vel.Magnitude > 1
	d.face0 = d.ran and d.vel.Unit or d.dir
	local angle = math.deg(math.acos(math.clamp(d.face0:Dot(-way), -1, 1)))
	f.body.CFrame = CFrame.lookAt(d.pos + V3(0, 3, 0), d.pos + V3(0, 3.6, 0) + way) * CFrame.Angles(rad(-90), 0, 0)
	W.hitAt = CFrame.lookAt(d.pos + V3(0, 3.1, 0) - way * .4, d.pos + V3(0, 3.1, 0) + way)
	d.pose = function() M.dummy(W) end
	if d.guard and angle <= M.CONE then
		W.blocked, d.push = true, way * 2
		f.dHit:Emit(4)
		W.note(("BLOCKED, wind came %.0f degrees from where the dummy looks"):format(angle))
		return
	end
	W.hit = true
	W.damage(M.DAMAGE)
	d.push = way * M.PUSH + d.vel * .06
	d.to = d.face0:Cross(Vector3.yAxis):Dot(way) >= 0 and 1 or -1 -- pushed to its own right (1) or left (-1)
	d.face = H.turn(d.face0, way, .35)
	f.dHit:Emit(6) f.chips:Emit(6)
	W.note(("HIT, %.0f degrees from where the dummy looks%s"):format(angle, d.guard and ", past its block" or ""))
end

---------------------------------------------------------------- poses
local function mirror(p)
	local function limb(a) return a and { a[1], a[2], a[3], -(a[4] or 0) } end
	local function body(a) return a and { a[1], -(a[2] or 0), -(a[3] or 0), a[4] and -a[4], a[5], a[6] } end
	return { free = p.free, torso = body(p.torso), head = body(p.head), ra = limb(p.la), la = limb(p.ra), rl = limb(p.ll), ll = limb(p.rl) }
end
local K
local function keys(H)
	if K then return K end
	local r = { -- pushed to its own right: the chest goes, head and arms stay behind
		bent = { free = true, torso = { -4, -16, -34 }, head = { 4, 0, 30 }, rl = { -10, 30 }, ll = { 16, 2 }, ra = { 26, 30 }, la = { 40, 104 } },
		skid = { free = true, torso = { 18, -10, -14 }, head = { 14, 0, 6 }, rl = { 14, 40 }, ll = { -10, -14 }, ra = { 20, 74 }, la = { 34, 60 } },
	}
	K = { [1] = {}, [-1] = {} }
	for n, p in r do K[1][n], K[-1][n] = H.key(p), H.key(mirror(p)) end
	return K
end
function M.dummy(W)
	local H, d = W.H, W.d
	local raw = W.t - W.press - W.at
	local a = math.max(0, raw - M.STOP)
	local shiver = raw < M.STOP and V3(math.noise(W.t * 120, 3), 0, math.noise(W.t * 120, 9)) * .3 or Vector3.zero
	if W.blocked then H.pose(d.fig, H.guard, d.pos + shiver, d.dir, 1) return end
	local k, L = keys(H)[d.to], H.LAND
	local crouch, rest = H.crouch()
	local idle = H.clip("combatidle", W.t, true)
	local first = d.guard and H.guard or H.clip(d.ran and "sprint" or "combatidle", W.press + W.at, true)
	local e = M.SLIDE * .55 + L.LAG
	local T = raw < M.STOP and H.mix(first, k.bent, H.out(raw / M.STOP, 2) * .85) or H.keys({ { 0, k.bent }, { .05, k.bent }, { .16, k.skid, "io" }, { .28, crouch, "io" }, { e, rest, "io" }, { e + L.UP, idle, "io" } }, a)
	H.pose(d.fig, T, d.pos + shiver, H.turn(d.face0, d.face, H.ss(0, .2, a)), math.min(1, raw / .04) * (1 - H.ss(e + L.UP * .5, e + L.UP, a)))
end
local function casterPose(H, t, side)
	-- the arm: far back on the outside, then a flat hook through to the other side
	local w = H.ss(0, .13, t)
	local phi = t < .15 and 118 * w or t < .32 and 118 - 200 * H.ss(.15, .32, t) or -82 - 6 * H.out((t - .32) / .15, 2)
	local s = math.clamp((118 - phi) / 200, 0, 1) * (t < .15 and 0 or 1)
	local turn = -.5 * phi
	local p = { free = true, torso = { 10 + 10 * w + 8 * s, turn, -8 * w + 14 * s, 0, 0, .3 * w * (1 - s) - .3 * s }, head = { 2, -.35 * turn },
		rl = { -36 * w + 80 * s, 10, .3 * turn }, ll = { 42 * w - 82 * s, 10, -.3 * turn }, ra = { 58 + 34 * math.sin(s * math.pi) - 6 * s, 0, 0, -phi }, la = { 60 * w - 96 * s, 30, 0, turn * .5 } }
	return H.key(side < 0 and mirror(p) or p)
end
-- the piece of the curve between two of its points is again such a curve
function M.wake(W, t)
	local w = W.fx.wake
	if not W.gone then return end
	local stop = W.at or W.over
	local s = ((stop and math.min(t, stop) or t) - W.gone) * M.SPEED
	local back = stop and t - stop or 0
	local function at(q) -- share of the curve at q studs
		q = math.clamp(q, 0, W.long)
		for i = 2, 49 do if W.L[i] >= q then return (i - 2 + (q - W.L[i - 1]) / (W.L[i] - W.L[i - 1])) / 48 end end
		return 1
	end
	local u1, u0 = at(s - .8), at(s - M.LONG * (1 - .75 * W.H.out(back / .22, 2)))
	w.beam.Enabled = u1 - u0 > .02 and back < .22
	if not w.beam.Enabled then return end
	local b = W.B
	local function p(x) local y = 1 - x return b[1] * y ^ 3 + b[2] * 3 * y * y * x + b[3] * 3 * y * x * x + b[4] * x ^ 3 end
	local function v(x) local y = 1 - x return ((b[2] - b[1]) * y * y + (b[3] - b[2]) * 2 * y * x + (b[4] - b[3]) * x * x) * 3 end
	local k = (u1 - u0) / 3
	local v0, v1 = v(u0) * k, v(u1) * k
	w.a.WorldCFrame = CFrame.lookAt(p(u0), p(u0) + v0) * CFrame.Angles(0, rad(90), 0) -- the beam leaves along the right hand of its end
	w.b.WorldCFrame = CFrame.lookAt(p(u1), p(u1) + v1) * CFrame.Angles(0, rad(90), 0)
	w.beam.CurveSize0, w.beam.CurveSize1 = v0.Magnitude, v1.Magnitude
	w.beam.Transparency = NumberSequence.new(math.clamp(back / .22, 0, 1))
end
function M.draw(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	local free = W.poseCasterFree(math.min(W.t, W.press + .05))
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0) return end
	local idle = H.clip("combatidle", W.t, true)
	local T = casterPose(H, t, W.side)
	if t < .08 then T = H.mix(free, T, H.out(t / .08, 2)) elseif t > M.FREE - .24 then T = H.mix(T, idle, H.ss(M.FREE - .24, M.FREE, t)) end
	H.pose(c.fig, T, c.pos, c.dir, math.min(1, t / .08) * (1 - H.ss(M.FREE - .16, M.FREE, t)))
	-- air winds itself round the arm, faster and closer
	local arm = c.fig.rig[W.side < 0 and "Left Arm" or "Right Arm"].CFrame
	local x = t - M.LOCK
	if t > .02 and x < .04 then
		local g = H.out((t - .02) / .16, 2)
		local q = (1.5 - .55 * g) * (1 - .6 * H.ss(-.02, .04, x))
		f.coil.p.Size = V3(f.coil.size.X * q, f.coil.size.Y * (.5 + .5 * g), f.coil.size.Z * q)
		f.coil.p.CFrame = arm * CF(0, -.5, 0) * CFrame.Angles(0, -(t * 14 + t * t * 80) * W.side, 0) * CF(f.coil.mid * V3(q, .5 + .5 * g, q))
		f.coil.p.Transparency = .02 + .98 * math.max(1 - H.ss(.02, .1, t), H.ss(0, .04, x))
	else f.coil.p.CFrame = FAR end
	-- the sickle
	local gone = W.at and t - W.at or W.over and t - W.over or 0
	local fly = W.gone and gone < (W.at and .06 or .14)
	for i, p in f.s do
		if not fly or math.floor((t - W.gone) / .045) % 2 ~= i - 1 then p.p.CFrame = FAR
		else
			local s = (t - W.gone) * M.SPEED
			local g = .55 + .65 * H.out((t - W.gone) / .1, 2)
			local at, dir = W.at3, W.dir3
			if W.over then at += dir * M.SPEED * .5 * gone end
			local roll = 74 - 34 * math.clamp(s / W.long, 0, 1) -- lies nearly flat, stands up as it comes in
			W.lay = CFrame.lookAt(at, at + dir) * CFrame.Angles(0, 0, rad(roll) * W.side)
			local long = g * (1 + .25 * H.ss(.05, .2, t - W.gone))
			p.p.Size = p.size * V3(g, g, long)
			p.p.CFrame = W.lay * CF(p.mid * V3(g, g, long))
			p.p.Transparency = .02 + .98 * H.ss(0, W.at and .06 or .14, gone)
		end
	end
	M.wake(W, t)
	-- the cut: two bows cross on the enemy, open and are gone
	for i, p in f.cut do
		local a = W.at and (t - W.at - (i - 1) * .025) / .2 or -1
		if a < 0 or a > 1 then p.p.CFrame = FAR
		else
			local g = (W.blocked and .5 or .85) * (.45 + .75 * H.out(a / .6, 2))
			p.p.Size = p.size * g
			p.p.CFrame = W.hitAt * CF(0, 0, -1.1 * H.out(a, 2)) * CFrame.Angles(0, 0, rad(i == 1 and 58 or -38) * W.side) * CF(p.mid * g)
			p.p.Transparency = .02 + .98 * H.ss(.35, 1, a)
		end
	end
end
function M.shake(W, t)
	if W.at then return (W.hit and .26 or .12) * math.max(0, 1 - (t - W.at) / .2) ^ 2 end
	return W.gone and .06 * math.max(0, 1 - (t - W.gone) / .15) or 0
end
return M
