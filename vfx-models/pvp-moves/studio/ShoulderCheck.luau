-- 2 Shoulder Check (E). Sink into the back leg 0.20 s, then a burst of up to 16 studs at 80/s, right shoulder first, straight at where the enemy will be.
-- Hit: they are pushed 10 studs, skid on their feet with one hand down. A wall in the way: back flat against it and a much longer stun. A block: both stagger, the blocker is free first.
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "shoulder_check", TELL = 0, LOCK = .20, REACH = 16, SPEED = 80, PUSH = 10, DAMAGE = 6, STOP = .06, DOWN = .22, SLIDE = .44,
	WALL = 1.15, BLOCKER = .38, BOUNCED = .72, MISSED = .46 }
local DUST, CLOTH, WOOD = Color3.fromRGB(152, 140, 124), Color3.fromRGB(170, 157, 138), Color3.fromRGB(128, 92, 58)
M.Pictures = {}

function M.start(W)
	local H, f = W.H, {}
	W.fx = f
	if W.test.wall then f.wall = H.wall(W.test.wall) f.wallAt = f.wall:GetPivot() end
	f.push, f.run, f.body, f.skid = H.host(CF(0, -5000, 0), V3(1.6, .3, 1.6)), H.host(CF(0, -5000, 0), V3(1, .3, 1)), H.host(CF(0, -5000, 0), V3(.8, .8, .8)), H.host(CF(0, -5000, 0), V3(1.4, .3, 1))
	f.dPush = H.dust(f.push, { life = { .4, .7 }, speed = { 6, 12 }, size = { 1.5, 2.4 }, color = DUST, spread = Vector2.new(24, 50), drag = 5 })
	f.dRun = H.dust(f.run, { life = { .3, .5 }, speed = { 2, 4 }, size = { 1, 1.6 }, color = DUST, spread = Vector2.new(40, 40), rate = 28 })
	f.dBody = H.dust(f.body, { life = { .16, .3 }, speed = { 10, 17 }, size = { .7, 1.1 }, color = CLOTH, spread = Vector2.new(12, 180), drag = 9, a = .3 })
	f.dWall = H.dust(f.body, { life = { .35, .65 }, speed = { 8, 15 }, size = { 1.4, 2.3 }, color = CLOTH, spread = Vector2.new(78, 78), drag = 6 })
	f.dSkid = H.dust(f.skid, { life = { .35, .6 }, speed = { 2, 5 }, size = { 1.1, 1.8 }, color = DUST, spread = Vector2.new(45, 45), rate = 24 })
	f.chips = H.chips(f.body, { life = { .35, .6 }, speed = { 12, 22 }, size = .55, color = WOOD, spread = Vector2.new(50, 50) })
end

---------------------------------------------------------------- the test itself
local function hitstop(a) return math.max(0, a - M.STOP) end -- time after the hit without the short stop
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	if t < M.LOCK then
		c.pos += c.vel * dt
		if t >= 0 then c.dir = H.turn(c.dir, H.unit(H.flat(H.lead(c.pos, d.pos, d.vel, M.SPEED) - c.pos)), 1 - math.exp(-14 * dt)) end
		return
	end
	if not W.dir then
		W.dir = H.unit(H.flat(H.lead(c.pos, d.pos, d.vel, M.SPEED) - c.pos))
		W.from, c.dir, W.look = c.pos, W.dir, W.dir
		f.push.CFrame = CFrame.lookAt(c.pos - W.dir * .8 + V3(0, .2, 0), c.pos - W.dir * 3 + V3(0, 1.6, 0)) * CFrame.Angles(rad(-90), 0, 0) f.dPush:Emit(6)
		f.dRun.Enabled = true
		W.note(("goes, dummy %.1f studs away"):format((d.pos - c.pos).Magnitude))
	end
	if not W.at and not W.over then
		c.pos += W.dir * M.SPEED * dt
		f.run.CFrame = CF(c.pos + V3(0, .2, 0))
		local mid = c.pos + W.dir * 1 + V3(0, 3, 0)
		if (W.touch(CFrame.lookAt(mid, mid + W.dir), V3(4, 5, 2.8))) then M.hit(W, t)
		elseif (c.pos - W.from).Magnitude >= M.REACH then
			W.over, W.end0 = t, c.pos
			local to = d.pos - c.pos
			W.note(("MISS, dummy %.1f studs ahead, %.1f beside"):format(to:Dot(W.dir), (to - W.dir * to:Dot(W.dir)).Magnitude))
		end
		if W.at or W.over then f.dRun.Enabled = false end
	end
	if W.over then -- nobody there: two more studs on the heels
		c.pos = W.end0 + W.dir * 3 * H.out((t - W.over) / .22, 2)
		if not W.skidded then W.skidded = true f.push.CFrame = CF(c.pos + W.dir * 1.5 + V3(0, .2, 0)) f.dPush:Emit(4) end
	elseif W.at then
		local a = hitstop(t - W.at)
		if W.blocked then
			c.pos = W.c0 - W.dir * 3.2 * H.out(a / .3, 2)
			d.pos = d.p0 + W.dir * 3.2 * H.out(a / .26, 2)
		else
			c.pos = W.c0 + W.dir * ((W.long < 3 and .2 or 1.4) * H.out(a / .14, 2))
			if W.tw then
				d.pos = d.p0 + W.dir * W.long * math.min(1, a / W.tw)
				if a >= W.tw and not W.struck then
					W.struck = t
					f.body.CFrame = CFrame.lookAt(d.pos + W.dir * .6 + V3(0, 3, 0), d.pos - W.dir * 9 + V3(0, 3, 0)) * CFrame.Angles(rad(-90), 0, 0)
					f.dWall:Emit(7) f.chips:Emit(8)
					W.note("into the wall")
				end
			else
				d.pos = d.p0 + W.dir * M.PUSH * H.out(a / M.SLIDE, 1.8)
				if a >= M.DOWN and not W.landed then W.landed = true f.dSkid:Emit(3) f.dSkid.Enabled = true W.note(("on their feet again, %.1f studs from the caster"):format((d.pos - c.pos).Magnitude)) end
				if a >= M.SLIDE and f.dSkid.Enabled then f.dSkid.Enabled = false end
			end
			f.skid.CFrame = CF(d.pos + V3(0, .2, 0))
		end
	end
	if f.wall then
		local b = W.struck and t - W.struck or -1
		local sway = b > 0 and b < .5 and 2.4 * math.exp(-b * 9) * math.cos(b * 48) or 0
		local foot = CF(f.wallAt.X, W.O.Y, f.wallAt.Z)
		f.wall:PivotTo(foot * CFrame.Angles(rad(-sway), 0, 0) * foot:Inverse() * f.wallAt)
	end
end
function M.hit(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.at, W.hit = t, not d.guard
	d.state, d.p0 = "hit", d.pos
	W.c0 = d.pos - W.dir * 2.1
	W.cIn = c.pos
	f.body.CFrame = CFrame.lookAt(d.pos - W.dir * .7 + V3(0, 3.2, 0), d.pos - W.dir * .7 + V3(0, 3.2, 0) + W.dir) -- out to the sides and up, not over the caster
	d.behind = W.dir:Dot(d.dir) > .35 -- hit in the back
	d.face0 = d.vel.Magnitude > 1 and d.vel.Unit or d.dir
	d.face = d.behind and W.dir or -W.dir
	d.pose = function() M.dummy(W) end
	if d.guard then
		W.blocked = true f.dBody:Emit(3)
		f.push.CFrame = CF(d.pos + V3(0, .2, 0)) f.dPush:Emit(4)
		W.note(("BLOCKED: blocker free %.2f s after it, caster %.2f s after it"):format(M.STOP + M.BLOCKER, M.STOP + M.BOUNCED))
		return
	end
	f.dBody:Emit(3)
	W.damage(M.DAMAGE)
	W.long = M.PUSH
	if f.wall then
		local q = RaycastParams.new() q.FilterType, q.FilterDescendantsInstances = Enum.RaycastFilterType.Include, { f.wall }
		local r = workspace:Raycast(d.pos + V3(0, 3, 0), W.dir * (M.PUSH + 1), q)
		if r then W.long = math.max(0, r.Distance - .62) W.tw = W.long / 52 d.behind, d.face = false, -W.dir end
	end
	W.note(("HIT after %.1f studs, push %.1f"):format((c.pos - W.from).Magnitude, W.long))
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	-- turned to the left so the right shoulder leads; free = limbs set against the ground
	K = {
		sink = k({ free = true, torso = { 16, 46, -8, 0, 0, .35 }, head = { 4, 4 }, rl = { 40, 6, 30 }, ll = { -34, 6, -44 }, ra = { 46, -26 }, la = { -34, 34 } }),
		coil = k({ free = true, torso = { 26, 58, -22, 0, 0, .2 }, head = { 8, 6 }, rl = { 66, 6, 34 }, ll = { -58, 6, -50 }, ra = { 52, -34 }, la = { -58, 30 } }),
		drive = k({ free = true, torso = { 26, 62, -44 }, head = { 14, 10 }, rl = { 46, 4, 40 }, ll = { -66, 4, -50 }, ra = { 40, -38 }, la = { -84, 26 } }),
		pass = k({ free = true, torso = { 26, 62, -46 }, head = { 14, 10 }, rl = { -34, 4, 40 }, ll = { 34, 4, -50 }, ra = { 40, -38 }, la = { -70, 26 } }),
		smash = k({ free = true, torso = { 14, 78, -34, 0, 0, -.35 }, head = { 16, 26 }, rl = { 50, 6, 46 }, ll = { -58, 6, -60 }, ra = { 30, -30 }, la = { -76, 40 } }),
		through = k({ free = true, torso = { 8, 66, -12, 0, 0, -.25 }, head = { 4, 6 }, rl = { 38, 8, 40 }, ll = { -44, 8, -54 }, ra = { 26, 6 }, la = { -40, 48 } }),
		-- nobody there: stamps the front foot, arms out for balance
		brake = k({ free = true, torso = { 6, 34, 10 }, head = { 12, 0 }, rl = { 52, 10, 20 }, ll = { -30, 12, -30 }, ra = { 40, 62 }, la = { -20, 78 } }),
		-- bounced off a block: thrown open, then bent over the sore shoulder
		thrown = k({ free = true, torso = { -20, -20, 10 }, head = { -14, -10 }, rl = { 30, 14, 0 }, ll = { -36, 12, 0 }, ra = { 30, 86 }, la = { 58, 70 } }),
		sore = k({ free = true, torso = { 30, 16, 10 }, head = { 30, 0 }, rl = { 30, 10, 0 }, ll = { -26, 10, 0 }, ra = { 14, 10 }, la = { 48, -34 } }),
		-- the enemy: folded round the shoulder; hit in the back; flat against the wall; hanging off it
		fold = k({ torso = { 46 }, head = { 36 }, rl = { 78, 10 }, ll = { 60, 12 }, ra = { 96, 26 }, la = { 84, 34 } }),
		drift = k({ torso = { 22 }, head = { 10 }, rl = { 52, 10 }, ll = { 26, 14 }, ra = { 60, 54 }, la = { 44, 62 } }),
		arch = k({ torso = { -30 }, head = { -34 }, rl = { -24, 10 }, ll = { -40, 12 }, ra = { -40, 54 }, la = { -30, 62 } }),
		trip = k({ torso = { 30 }, head = { -10 }, rl = { 50, 8 }, ll = { -20, 10 }, ra = { 80, 30 }, la = { 70, 36 } }),
		splat = k({ torso = { -10 }, head = { -26 }, rl = { 8, 22 }, ll = { -4, 26 }, ra = { -6, 84 }, la = { 4, 74 } }),
		hang = k({ free = true, torso = { 24, 0, 6, 0, 0, .1 }, head = { 48 }, rl = { 34, 12 }, ll = { 16, 14 }, ra = { 10, 10 }, la = { 14, 12 } }),
		jar = k({ torso = { -8, 8 }, head = { -14 }, rl = { 34, 10 }, ll = { -30, 12 }, ra = { 128, -14, 34 }, la = { 122, -14, 30 } }),
	}
	return K
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local a = W.t - W.press - W.at
	local b = hitstop(a)
	local idle = H.clip("combatidle", W.t, true)
	if W.blocked then
		H.pose(d.fig, H.keys({ { 0, H.guard }, { .05, k.jar, "out" }, { .2, k.jar }, { M.BLOCKER, H.guard, "io" } }, b), d.pos, d.dir, 1)
		return
	end
	local face = H.turn(d.face0, d.face, math.min(1, a / .05))
	local first = d.behind and k.arch or k.fold
	if W.tw then
		local s = b - W.tw
		local shiver = a < M.STOP and V3(math.noise(W.t * 120, 3), 0, math.noise(W.t * 120, 9)) * .3 or Vector3.zero
		if s < 0 then H.pose(d.fig, first, d.pos + shiver + V3(0, .9 * math.sin(math.clamp(b / W.tw, 0, 1) * math.pi / 2), 0), face, 0) return end
		local T = H.keys({ { 0, first }, { .04, k.splat, "out" }, { .22, k.splat }, { .46, k.hang, "in" }, { M.WALL, k.hang }, { M.WALL + .24, idle, "io" } }, s)
		H.pose(d.fig, T, d.pos + V3(0, .9 * (1 - H.ss(.2, .42, s)), 0), face, H.ss(.2, .42, s) * (1 - H.ss(M.WALL + .05, M.WALL + .24, s)))
		return
	end
	local crouch, rest = H.crouch()
	local L = H.LAND
	local e = M.DOWN + L.LAG
	local T = H.keys({ { 0, first }, { .05, first }, { M.DOWN - .02, d.behind and k.trip or k.drift, "io" }, { M.DOWN + .07, crouch, "out" }, { e, rest, "io" }, { e + L.UP, idle, "io" } }, b)
	local shiver = a < M.STOP and V3(math.noise(W.t * 120, 3), 0, math.noise(W.t * 120, 9)) * .3 or Vector3.zero
	local y = b < M.DOWN and 1.3 * math.sin(b / M.DOWN * math.pi) or 0
	H.pose(d.fig, T, d.pos + shiver + V3(0, y, 0), face, math.clamp((b - M.DOWN) / .04, 0, 1) * (1 - H.ss(e + L.UP * .5, e + L.UP, b)))
end
function M.draw(W, t)
	local H, c, k = W.H, W.c, keys(W.H)
	local free = W.poseCasterFree(math.min(W.t, W.press + .04))
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0) return end
	if t < M.LOCK or not (W.at or W.over) then
		H.pose(c.fig, H.keys({ { 0, free }, { .09, k.sink, "out" }, { .17, k.coil, "io" }, { .23, k.drive, "out" }, { .32, k.pass, "io" }, { .42, k.drive, "io" } }, t), c.pos, c.dir, math.min(1, t / .08) * (1 - .25 * H.ss(M.LOCK, M.LOCK + .05, t)))
		return
	end
	if W.over then
		local a = t - W.over
		H.pose(c.fig, H.keys({ { 0, k.drive }, { .1, k.brake, "out" }, { .3, k.brake }, { M.MISSED, idle, "io" } }, a), c.pos, c.dir, 1 - H.ss(M.MISSED - .14, M.MISSED, a))
		return
	end
	local a, b = t - W.at, hitstop(t - W.at)
	local pos = W.cIn:Lerp(c.pos, H.out(a / .04, 2)) -- the last bit to the body
	if W.blocked then
		H.pose(c.fig, H.keys({ { 0, k.smash }, { .09, k.thrown, "out" }, { .24, k.thrown }, { .44, k.sore, "io" }, { .56, k.sore }, { M.BOUNCED, idle, "io" } }, b), pos, c.dir, 1 - H.ss(M.BOUNCED - .15, M.BOUNCED, b))
		return
	end
	local T = b <= 0 and H.mix(k.drive, k.smash, H.out(a / .035, 2)) or H.keys({ { 0, k.smash }, { .12, k.through, "out" }, { .3, k.through }, { .5, idle, "io" } }, b)
	H.pose(c.fig, T, pos, c.dir, 1 - H.ss(.36, .5, b))
end
function M.shake(W, t)
	if W.struck then return .4 * math.max(0, 1 - (t - W.struck) / .24) ^ 2 end
	if W.at then return .3 * math.max(0, 1 - (t - W.at) / .2) ^ 2 end
	return W.dir and .07 or 0
end
return M
