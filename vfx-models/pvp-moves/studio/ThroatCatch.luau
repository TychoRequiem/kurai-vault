-- 12 Throat Catch (B). A plain combat grab: the open right hand goes back for all to see, at 0.36 s a lunge of at most 4.5 studs, at 0.50 s the hand closes on the collar (on the back of the collar of who runs away). Ignores a block. One swing and they fly 16 studs, to where the player looks by then.
-- No choking: from catch to throw 0.36 s. They land on their feet (H.landing).
-- Beaten by a punch as soon as the hand goes back (the game's own M1: 0.20 s, lands 0.45 s), a dash, a jump, a sidestep. A miss leaves the caster open 0.7 s.
-- Test: test.throw = degrees to the left the player turns the view after the catch; test.run = the caster comes running; test.punch = the dummy punches 0.25 s after the hand goes back; test.guard = it blocks from the start
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "throat_catch", TELL = 0, LOCK = .34, GO = .36, HIT = .50, OPEN = .05, LUNGE = 4.5, NEAR = 2.5, CATCH = 4, THROW = 10, STOP = .05, HOLD = .36, FAR = 16, UP = 3, G = 120, FREE = .30, MISSED = .70,
	WIND = .2, STAGGER = .5 }
local AIR = "rbxasset://n2r/pvp/heel_drop/air.png"
local DUST, STRAW = Color3.fromRGB(152, 140, 124), Color3.fromRGB(206, 172, 112)
M.Pictures = { AIR }
M.AGE = .5 -- see SmokeStep: only for filming in the editor
local GONE = CF(0, -5000, 0)
local UP = Vector3.yAxis

function M.start(W)
	local H, f = W.H, { arc = {} }
	W.fx = f
	for i = 0, 2 do
		local p, mid = H.mesh("heel_drop", "arc" .. i, M.all.heel_drop["arc" .. i], Enum.Material.SmoothPlastic, Color3.new(1, 1, 1))
		p.TextureID, p.CastShadow = AIR, false
		f.arc[i + 1] = { p = p, mid = mid, size = p.Size }
	end
	f.feet, f.hand = H.host(GONE, V3(1.5, .2, 1.5)), H.host(GONE, V3(.6, .6, .6))
	local function squeeze(e, a, b) e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(.5 * M.AGE, b), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) }) return e end
	f.dFeet = squeeze(H.dust(f.feet, { life = { .35, .6 }, speed = { 4, 8 }, size = { 1.1, 1.9 }, color = DUST, spread = Vector2.new(65, 65) }), .15, .45)
	f.straw = H.chips(f.hand, { life = { .35, .6 }, speed = { 7, 15 }, size = .32, color = STRAW, spread = Vector2.new(80, 80) }) -- on a player: nothing, or threads in the colour of the clothes
	if W.test.guard then W.d.guard = true end
	if W.test.run and W.kind ~= "away" then W.c.pos += V3(0, 0, H.RUN * W.press) W.c.vel = V3(0, 0, -H.RUN) end
end
local function turned(dir, deg) return CFrame.Angles(0, rad(deg), 0) * dir end

---------------------------------------------------------------- the test itself
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	-- the dummy's punch
	if W.test.punch and not W.jab and d.state == "free" and t >= .25 then W.jab, d.state, d.vel = t, "jab", Vector3.zero d.pose = function() M.puncher(W) end W.note("the dummy punches") end
	if W.jab and not W.at and not W.broken and t - W.jab >= M.WIND and t - W.jab < M.WIND + .2 and H.flat(c.pos - d.pos).Magnitude < 5.2 then
		W.broken, W.c0 = t, c.pos f.feet.CFrame = CF(c.pos + V3(0, .2, 0)) f.dFeet:Emit(3) W.note(("the punch lands first, %.2f s before the hand would close"):format(M.HIT - t)) return
	end
	if W.broken then c.pos = W.c0 - c.dir * 4 * H.out((t - W.broken) / .3, 2) return end
	if t < M.GO then
		if t < 0 or c.vel.Magnitude < 1 then c.pos += c.vel * dt if t >= 0 then c.dir = H.turn(c.dir, H.unit(H.flat(d.pos + H.flat(d.vel) * math.max(0, M.HIT - t) * .6 - c.pos)), 1 - math.exp(-14 * dt)) end
		else -- who is running runs on, towards where they will be, and does not run past them
			local to = H.flat(d.pos + H.flat(d.vel) * (M.HIT - t) - c.pos)
			local v = math.min(H.RUN, math.max(0, to.Magnitude - M.NEAR - M.LUNGE * .5) / (M.HIT - t))
			c.dir = H.turn(c.dir, H.unit(to), 1 - math.exp(-16 * dt))
			c.pos += c.dir * v * dt W.speed = v
		end
		return
	end
	if not W.go then
		local T = M.HIT - M.GO
		local to = H.flat(d.pos + H.flat(d.vel) * T - c.pos)
		c.dir = H.unit(to) W.look = c.dir
		W.go = c.dir * math.clamp(to.Magnitude - M.NEAR, 0, M.LUNGE + (W.speed or 0) * T) / T
		f.feet.CFrame = CF(c.pos + V3(0, .2, 0)) f.dFeet:Emit(4)
		W.note(("lunges %.1f studs, dummy %.1f away"):format(W.go.Magnitude * T, H.flat(d.pos - c.pos).Magnitude))
	end
	if t < M.HIT then c.pos += W.go * dt end
	if t >= M.HIT - .005 and t <= M.HIT + M.OPEN and not W.at then
		local mid = c.pos + c.dir * 1.9 + V3(0, 3.5, 0)
		if (W.touch(CFrame.lookAt(mid, mid + c.dir), V3(2.4, 1.5, 3))) then M.catch(W, t) end
	elseif t > M.HIT + M.OPEN and not W.at and not W.missed then
		W.missed = t W.note(("MISS, dummy %.1f studs away, %.1f high; open for %.2f s"):format(H.flat(d.pos - c.pos).Magnitude, d.pos.Y - H.O.Y, M.MISSED))
	end
	if W.missed then c.pos += c.dir * 9 * math.max(0, 1 - (t - W.missed) / .2) * dt end
	if not W.at then return end
	local a = t - W.at
	if a < M.HOLD then
		if W.test.throw and a > .06 and not W.flick then W.flick = 11 W.look = turned(c.dir, W.test.throw) end
		c.dir = H.turn(c.dir, W.look, 1 - math.exp(-13 * dt))
	elseif not W.off then
		W.off = t
		c.dir = W.look
		local cf = M.held(W, t)
		W.p0, W.U0 = cf.Position, cf.UpVector
		W.y0 = cf.Position.Y - 3 - H.O.Y
		W.v0 = math.sqrt(2 * M.G * M.UP)
		W.air = (W.v0 + math.sqrt(W.v0 ^ 2 + 2 * M.G * W.y0)) / M.G
		local to = H.flat(c.pos) + c.dir * M.FAR + V3(0, H.O.Y, 0)
		W.v = (H.flat(to) - H.flat(W.p0)) / W.air
		W.damage(M.THROW)
		f.feet.CFrame = CF(c.pos + c.dir * 1.2 + V3(0, .2, 0)) f.dFeet:Emit(4)
		f.hand.CFrame = CF(H.hand(c.fig)) f.straw:Emit(4)
		W.note(("throws, %.2f s after the catch"):format(a))
	end
	if W.off then
		local b = t - W.off
		d.y = math.max(0, W.y0 + W.v0 * b - M.G * b * b / 2)
		local p = H.flat(W.p0) + W.v * (math.min(b, W.air) + (b > W.air and .05 * H.out((b - W.air) / .28, 2) or 0))
		d.pos = V3(p.X, H.O.Y, p.Z)
		if b >= W.air and not W.landed then W.landed = true f.feet.CFrame = CF(d.pos + V3(0, .2, 0)) f.dFeet:Emit(5) W.note(("on their feet, %.1f studs from the caster"):format(H.flat(d.pos - c.pos).Magnitude)) end
	end
end
function M.catch(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.at, W.hit = t, true
	d.pos = H.flat(d.pos) + V3(0, H.O.Y, 0)
	d.state, d.p0, d.ran = "hit", d.pos, d.vel.Magnitude > 1
	d.face0 = d.ran and d.vel.Unit or d.dir
	W.back = c.dir:Dot(d.face0) > .35
	d.pose = function() M.dummy(W) end
	W.damage(M.CATCH)
	f.hand.CFrame = CF(c.pos + c.dir * 2.2 + V3(0, 3.8, 0)) f.straw:Emit(5)
	W.note(("CAUGHT by the %s%s"):format(W.back and "back of the collar" or "collar", d.guard and ", through the block" or ""))
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		cock = k({ free = true, torso = { 8, -44, 0, 0, 0, .25 }, head = { 6, 34 }, ra = { -52, 42 }, la = { 82, 4 }, rl = { -30, 10 }, ll = { 34, 8 } }),
		low = k({ free = true, torso = { 20, -50, 0, 0, 0, .3 }, head = { 4, 38 }, ra = { -62, 46 }, la = { 86, 2 }, rl = { -40, 12 }, ll = { 46, 8 } }),
		reach = k({ free = true, torso = { 24, 34, 0, 0, 0, -.35 }, head = { 4, -22 }, ra = { 96, -6 }, la = { -46, 26 }, rl = { 52, 6 }, ll = { -46, 8 } }),
		fall = k({ free = true, torso = { 46, 30, 0, 0, 0, -.4 }, head = { -8, -14 }, ra = { 62, 6 }, la = { -30, 50 }, rl = { 64, 8 }, ll = { -40, 10 } }),
		catchself = k({ free = true, torso = { 34, 8, 0 }, head = { -6 }, ra = { 30, 30 }, la = { 26, 38 }, rl = { 40, 10 }, ll = { -30, 12 } }),
		hurt = k({ free = true, torso = { -34, 34, 12, 0, 0, .3 }, head = { -40, 34 }, ra = { 76, 70 }, la = { -20, 74 }, rl = { 34, 12 }, ll = { -44, 14 } }),
		-- the enemy
		front = k({ torso = { 0 }, head = { -16 }, ra = { 104, -26 }, la = { 100, -26 }, rl = { 26, 8 }, ll = { -12, 10 } }),
		back = k({ torso = { 0 }, head = { 24 }, ra = { 58, 66 }, la = { 48, 74 }, rl = { 40, 12 }, ll = { -22, 14 } }),
		fly = k({ torso = { 10 }, head = { 6 }, ra = { 84, 66 }, la = { 70, 78 }, rl = { 40, 16 }, ll = { 12, 20 } }),
		pcock = k({ free = true, torso = { 6, -36, 0 }, head = { 4, 28 }, ra = { -30, 40 }, la = { 70, 10 }, rl = { -20, 8 }, ll = { 28, 8 } }),
		punch = k({ free = true, torso = { 26, 42, 0 }, head = { 4, -30 }, rl = { 48, 6 }, ll = { -48, 8 }, ra = { 94, -4 }, la = { -34, 28 } }),
	}
	return K
end
-- the swing: how far the arm is turned to the left (minus = right) and how high it points
local function swing(H, a)
	local yaw = -78 * H.ss(.07, .20, a) + 92 * math.clamp((a - .22) / (M.HOLD - .22), 0, 1) ^ 1.7 + 52 * H.out((a - M.HOLD) / .16, 2) * (a > M.HOLD and 1 or 0)
	local high = 92 + 24 * H.ss(.02, .12, a) - 6 * H.ss(.24, M.HOLD, a) - 44 * H.ss(M.HOLD, M.HOLD + .16, a)
	return yaw, high
end
local function caster(W, t)
	local H, c, k = W.H, W.c, keys(W.H)
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0) return end
	local free = W.poseCasterFree(math.min(W.t, W.press + .05))
	local begin = { { 0, free }, { .14, k.cock, "out" }, { M.GO, k.low, "io" }, { M.HIT - .02, k.reach, "in" } }
	if W.broken then
		local a = t - W.broken
		H.pose(c.fig, H.keys({ { 0, H.keys(begin, W.broken) }, { .06, k.hurt, "out" }, { .22, k.hurt }, { M.STAGGER, idle, "io" } }, a), c.pos, c.dir, 1 - H.ss(M.STAGGER - .14, M.STAGGER, a))
	elseif W.at and t >= W.at then
		local a = t - W.at
		local yaw, high = swing(H, a)
		local w = H.ss(.2, M.HOLD, a)
		local T = H.key({ free = true, torso = { 14 - 10 * H.ss(.05, .2, a) + 22 * w, .62 * yaw + 10, 0, 0, 0, .1 - .3 * w }, head = { 2, -.3 * yaw }, ra = { high, 0, 0, yaw }, la = { -20 + 60 * (1 - w), 40 + 16 * w, 0, .5 * yaw },
			rl = { 44 - 70 * H.ss(.06, .2, a) + 74 * w, 9, 0, .25 * yaw }, ll = { -42 + 74 * H.ss(.06, .2, a) - 72 * w, 9, 0, .25 * yaw } })
		if a < .05 then T = H.mix(k.reach, T, a / .05) end
		local out = M.HOLD + M.FREE
		if a > out - .2 then T = H.mix(T, idle, H.ss(out - .2, out, a)) end
		H.pose(c.fig, T, c.pos, c.dir, 1 - H.ss(out - .12, out, a))
	else
		local out = M.HIT + M.MISSED
		table.insert(begin, { M.HIT + .05, k.reach })
		table.insert(begin, { M.HIT + .22, k.fall, "out" }) table.insert(begin, { M.HIT + .42, k.catchself, "io" }) table.insert(begin, { out, idle, "io" })
		H.pose(c.fig, H.keys(begin, t), c.pos, c.dir, math.min(1, t / .1) * (1 - H.ss(out - .16, out, t)))
	end
end
-- where the enemy hangs: the collar in the hand, the feet swing out and trail behind. Returns the place of the root
function M.held(W, t)
	local H, c = W.H, W.c
	caster(W, t)
	local a = t - W.at
	local yaw = swing(H, a)
	local out = turned(c.dir, yaw)
	local left = turned(out, 90)
	local load, whip = H.ss(.06, .14, a) * (1 - H.ss(.17, .24, a)), H.ss(.23, .31, a)
	local U = (UP - out * (.10 + .30 * H.ss(.05, .2, a) + .42 * whip) + left * (-.22 * load + .42 * whip)).Unit -- the feet are opposite to this
	local face = W.back and out or -out
	local look = (face - U * face:Dot(U)).Unit
	local R = CFrame.fromMatrix(Vector3.zero, look:Cross(U), U, -look)
	return R + (H.hand(c.fig) - R * V3(0, .8, W.back and .62 or -.62))
end
local function put(H, fig, T, cf) -- H.pose wants the ground under the root, a direction and a tilt
	local dir = H.unit(H.flat(cf.LookVector))
	H.pose(fig, T, cf.Position - V3(0, 3, 0), dir, 0, CFrame.lookAt(Vector3.zero, dir):Inverse() * cf.Rotation)
end
function M.puncher(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local b = W.t - W.press - W.jab
	d.dir = H.unit(H.flat(W.c.pos - d.pos))
	H.pose(d.fig, H.keys({ { 0, H.clip("combatidle", W.press + W.jab, true) }, { .09, k.pcock, "out" }, { M.WIND, k.punch, "in" }, { .36, k.punch }, { .62, H.clip("combatidle", W.t, true), "io" } }, b), d.pos, d.dir, math.min(1, b / .08) * (1 - H.ss(.5, .62, b)))
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local t = W.t - W.press
	local a = t - W.at
	local hang = W.back and k.back or k.front
	local first = d.guard and H.guard or H.clip(d.ran and "sprint" or "combatidle", W.press + W.at, true)
	if not W.off then
		local cf = M.held(W, t)
		local x = H.out(a / .09, 2)
		local T = H.mix(first, hang, x)
		if x < 1 then cf = (CFrame.lookAt(Vector3.zero, d.face0) + d.p0 + V3(0, 3, 0)):Lerp(cf, x) end
		if a < M.STOP then cf += V3(math.noise(W.t * 120, 3), 0, math.noise(W.t * 120, 9)) * .2 end
		d.pos = V3(cf.Position.X, H.O.Y, cf.Position.Z)
		put(H, d.fig, T, cf)
		return
	end
	local b = t - W.off
	local face = W.back and W.look or -W.look
	local tip = math.deg(math.asin(math.clamp(-W.U0:Dot(W.look), -1, 1))) -- how far the feet are ahead
	local s = W.back and 1 or -1
	if H.landing(W, b - W.air, { air = k.fly, tip = tip * s, y = d.y, face = face }) then return end
	local x = H.ss(0, W.air - H.LAND.TURN, b)
	local U = W.U0:Lerp((UP * math.cos(rad(tip)) - W.look * math.sin(rad(tip))), x).Unit
	local look = (face - U * face:Dot(U)).Unit
	put(H, d.fig, H.mix(hang, k.fly, x), CFrame.fromMatrix(d.pos + V3(0, 3 + d.y, 0), look:Cross(U), U, -look))
end
function M.draw(W, t)
	local H, c, f = W.H, W.c, W.fx
	caster(W, t)
	-- the air along the swing: three lengths, lying flat round the caster, the head at the hand
	local a = W.at and t - W.at or -1
	local n = a > .25 and a < .52 and (a < .29 and 1 or a < .33 and 2 or 3) or 0
	for i, p in f.arc do
		if i ~= n then p.p.CFrame = GONE
		else
			local yaw = swing(H, math.min(a, M.HOLD + .06))
			local q = 1.12
			p.p.Size = p.size * V3(.8, q, q)
			p.p.CFrame = CF(c.pos + V3(0, 3.5, 0)) * CFrame.lookAt(Vector3.zero, c.dir) * CFrame.Angles(0, rad(yaw), 0) * CFrame.Angles(0, 0, rad(-90 + 8)) * CF(p.mid * V3(.8, q, q))
			p.p.Transparency = .1 + .9 * H.ss(M.HOLD, .52, a)
		end
	end
end
function M.shake(W, t)
	if W.broken then return .3 * math.max(0, 1 - (t - W.broken) / .2) ^ 2 end
	if W.off then return .22 * math.max(0, 1 - (t - W.off) / .2) ^ 2 end
	return W.at and .16 * math.max(0, 1 - (t - W.at) / .14) ^ 2 or 0
end
return M