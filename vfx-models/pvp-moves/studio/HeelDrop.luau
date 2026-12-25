-- 6 Heel Drop (C). Only out of a jump. Press: a forward flip that lifts you to 9 studs (or just over who hangs in the air), at 0.20 s the spot is fixed: where the enemy will be, 52 studs/s at most.
-- The leg stands straight up until 0.38 s, then heel and body come down in 0.08 s. In the air: straight down into the ground, on the feet. Standing: driven into the knees. Block: guard broken. Miss: the heel sticks in the paving.
-- Test: test.run = the caster comes running (away: always); test.air = the dummy was launched this long before the press (the game's launcher, 12 studs up)
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "heel_drop", TELL = 0, LOCK = .20, DROP = .38, FROM = .40, TOP = 9, OVER = 2.6, FAST = 52, SHORT = 3, DAMAGE = 13, STOP = .05, HOLD = .62, BREAK = 1.2, FREE = .34, STUCK = .56 }
local AIR = "rbxasset://n2r/pvp/heel_drop/air.png"
local ROCK, DUST, CHIP, CLOTH = Color3.fromRGB(204, 182, 154), Color3.fromRGB(152, 140, 124), Color3.fromRGB(132, 118, 100), Color3.fromRGB(214, 206, 192)
M.Pictures = { AIR }
M.AGE = .5 -- see SmokeStep: only for filming in the editor
local FAR = CF(0, -5000, 0)
local UP0, G = math.sqrt(2 * 120 * 12), 120 -- the game's launcher

function M.start(W)
	local H, c, d, f = W.H, W.c, W.d, {}
	W.fx = f
	f.arc = {}
	for i = 0, 2 do
		local p, mid = H.mesh("heel_drop", "arc" .. i, M.about["arc" .. i], Enum.Material.SmoothPlastic, Color3.new(1, 1, 1))
		p.TextureID, p.CastShadow = AIR, false
		f.arc[i + 1] = { p = p, mid = mid, size = p.Size }
	end
	f.plate = {}
	for i = 1, 6 do
		local n = "plate" .. i % 3
		local p, mid = H.mesh("stone_kickup", n, M.all.stone_kickup[n], Enum.Material.Slate, ROCK:Lerp(Color3.new(1, 1, 1), .07 * (i % 2)))
		local k = 1.35 + .14 * (i * 5 % 4) p.Size *= k
		f.plate[i] = { p = p, mid = CF(mid * k) }
	end
	f.crack = game.ReplicatedStorage.Kurai.InkParts.Cracks:Clone() f.crack.CFrame, f.crack.Parent = FAR, H.fx
	f.crack.Cold.Color3, f.crack.Cold.Transparency = Color3.fromRGB(44, 36, 32), 1
	f.feet, f.body = H.host(FAR, V3(3.4, .3, 3.4)), H.host(FAR, V3(1, 1, 1))
	local function squeeze(e, a, b) -- the whole life in its first half while filming
		e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(.5 * M.AGE, b), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) })
		return e
	end
	f.ring = squeeze(H.dust(f.feet, { life = { .45, .75 }, speed = { 15, 25 }, size = { 2.2, 3.4 }, color = DUST:Lerp(Color3.new(1, 1, 1), .25), spread = Vector2.new(14, 14), drag = 6, pull = V3(0, 3, 0) }), .12, .4)
	f.ring.Shape, f.ring.ShapeStyle, f.ring.ShapeInOut = Enum.ParticleEmitterShape.Cylinder, Enum.ParticleEmitterShapeStyle.Surface, Enum.ParticleEmitterShapeInOut.Outward
	f.chips = H.chips(f.feet, { life = { .35, .6 }, speed = { 14, 30 }, size = .4, color = CHIP })
	f.puff = squeeze(H.dust(f.body, { life = { .22, .4 }, speed = { 8, 15 }, size = { .7, 1.2 }, color = CLOTH, spread = Vector2.new(180, 180), drag = 8 }), .2, .5)
	-- the jump before the press
	W.jump = W.test.air and .1 or .2
	W.runs = W.test.run or c.vel.Magnitude > 1
	if W.test.run then c.vel = c.dir * H.RUN c.pos -= c.vel * W.press end
	if W.test.air then d.pose = function() M.flung(W, W.t - W.press + W.test.air) end end
end
local function launched(b) return b <= 0 and 0 or math.max(0, UP0 * b - G * b * b / 2) end

---------------------------------------------------------------- the test itself
local function clock(W, t) -- caster's clock: stands still during the hit stop
	if not W.hit and not W.broke or t < W.at then return t end
	return t < W.at + M.STOP and W.at or t - M.STOP
end
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	local floor = H.O.Y
	if W.test.air and d.state == "free" then d.pos = V3(d.pos.X, floor + launched(t + W.test.air), d.pos.Z) end
	local flat = H.flat(c.pos)
	local y
	W.low = .62 -- the player looks down a little: the view follows only part of the jump
	if t < 0 then
		local j = t + W.jump
		y = j > 0 and 50 * j - 98.1 * j * j or 0
		flat += H.flat(c.vel) * dt
		W.y0 = 50 * W.jump - 98.1 * W.jump ^ 2
	elseif not W.down then
		local s = clock(W, t)
		if not W.top then
			-- who hangs in the air is caught there: just over where they will be when the heel comes down
			local h = W.test.air and launched(M.FROM + W.test.air) or 0
			W.top = math.max(M.TOP, h + M.OVER)
		end
		y = W.y0 + (W.top - W.y0) * H.out(t / .32, 2.2)
		if t < M.LOCK then
			-- steering in the air: your own speed at most, less if that would carry you over them
			local T = M.DROP + .07 - t
			local to = H.flat(d.pos + H.flat(d.vel) * T - c.pos)
			flat += H.unit(to) * math.min(H.flat(c.vel).Magnitude, math.max(0, to.Magnitude - M.SHORT) / T) * dt
			c.dir = H.turn(c.dir, H.unit(H.flat(d.pos - c.pos)), 1 - math.exp(-16 * dt))
		else
			if not W.go then
				local T = M.DROP + .07 - M.LOCK
				local to = H.flat(d.pos + H.flat(d.vel) * T - c.pos)
				c.dir = H.unit(to)
				local go = to - c.dir * M.SHORT
				if to.Magnitude < M.SHORT then go = V3() end
				W.go = go.Magnitude / T > M.FAST and go.Unit * M.FAST or go / T
				W.look = c.dir
				W.note(("spot fixed: dummy %.1f studs away, leaps %.1f"):format(H.flat(d.pos - c.pos).Magnitude, W.go.Magnitude * T))
			end
			if s == t or t > W.at + M.STOP then flat += W.go * dt end
		end
		if s >= M.DROP then local x = s - M.DROP y = W.top - 30 * x - 1000 * x * x end
		if y <= 0 then
			y = 0 W.down = t
			W.spot = flat + V3(0, floor, 0) + c.dir * 2.9
			f.feet.CFrame = CF(W.spot + V3(0, .25, 0))
			f.ring:Emit(11) f.chips:Emit(7)
			W.note(("heel down, %.1f studs from the dummy"):format(H.flat(d.pos - W.spot).Magnitude))
		end
	else y = 0 end
	c.pos = V3(flat.X, floor + y, flat.Z)
	-- the hit area under the heel, from the moment the leg comes over until it is down
	if t >= M.FROM and not W.at and (not W.down or t <= W.down + .02) then
		local mid = c.pos + c.dir * 2.3 + V3(0, 2.2, 0)
		if (W.touch(CFrame.lookAt(mid, mid + c.dir), V3(4.6, 5, 5))) then M.strike(W, t) end
	elseif W.down and not W.at and not W.missed then W.missed = true W.note(("MISS, free again %.2f s after it"):format(M.STUCK)) end
	if W.at then
		local a = math.max(0, t - W.at - M.STOP)
		if W.broke then d.pos = d.p0 + c.dir * 3.4 * H.out(a / .3, 2)
		else
			d.y = math.max(0, d.y0 - 30 * a - 900 * a * a)
			if d.y <= 0 and not W.floor then W.floor = t d.down = a if d.y0 > 1 then W.note(("driven into the ground from %.1f studs up"):format(d.y0)) end end
			d.pos = d.p0 + c.dir * (d.y0 > 1 and 3 or 3.8) * H.out(a / .22, 2)
		end
	end
end
function M.strike(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.at = t
	d.state, d.y0, d.p0 = "hit", d.pos.Y - H.O.Y, H.flat(d.pos) + V3(0, H.O.Y, 0)
	d.y = d.y0
	d.face0 = d.vel.Magnitude > 1 and d.vel.Unit or d.dir
	d.face = c.dir:Dot(d.face0) > .35 and c.dir or -c.dir
	d.ran = d.vel.Magnitude > 1
	d.pose = function() M.dummy(W) end
	f.body.CFrame = CF(d.pos + V3(0, 4.2, 0)) f.puff:Emit(5)
	if d.guard then W.broke = true W.note(("GUARD BROKEN, open for %.2f s, caster free %.2f s after it"):format(M.BREAK, M.FREE)) W.hit = false return end
	W.hit = true
	W.damage(M.DAMAGE)
	W.note(("HIT %.1f studs up, %.1f studs in front"):format(d.y0, H.flat(d.pos - c.pos).Magnitude))
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		jump = k({ free = true, torso = { 6 }, head = { 6 }, rl = { 52, 6 }, ll = { -18, 8 }, ra = { 30, 52 }, la = { -20, 56 } }),
		tuck = k({ torso = { 38 }, head = { 30 }, rl = { 128, 8 }, ll = { 112, 10 }, ra = { 84, 6 }, la = { 80, 6 } }),
		up = k({ free = true, torso = { -10, -8, 24 }, head = { 34, 0, 8 }, rl = { 172, 44 }, ll = { -10, -6 }, ra = { 58, 4 }, la = { 38, 84 } }),
		over = k({ free = true, torso = { -14, -10, 30 }, head = { 40, 0, 10 }, rl = { 180, 40 }, ll = { -16, -8 }, ra = { 66, 2 }, la = { 44, 88 } }),
		chop = k({ free = true, torso = { 40, 16, 0 }, head = { 8 }, rl = { 66, 2 }, ll = { -58, 8 }, ra = { -72, 34 }, la = { 28, 66 } }),
		land = k({ free = true, torso = { 46, 14, 0 }, head = { -14 }, rl = { 62, 4 }, ll = { -48, 10 }, ra = { -58, 40 }, la = { 40, 52 } }),
		stuck = k({ free = true, torso = { 62, 8, 6 }, head = { 14 }, rl = { 66, 4 }, ll = { -46, 12 }, ra = { 26, 30 }, la = { 34, 20 } }),
		tug = k({ free = true, torso = { 26, -10, -6 }, head = { 34 }, rl = { 58, 4 }, ll = { -42, 12 }, ra = { -10, 48 }, la = { 14, 54 } }),
		-- the enemy
		flung = k({ torso = { -18 }, head = { -26 }, rl = { 46, 14 }, ll = { 20, 10 }, ra = { 150, 34 }, la = { 128, 46 } }),
		spiked = k({ torso = { 30 }, head = { 40 }, rl = { 96, 14 }, ll = { 78, 16 }, ra = { 150, 40 }, la = { 140, 50 } }),
		crush = k({ torso = { 48 }, head = { 52 }, rl = { 96, 16 }, ll = { -12, 16 }, ra = { 20, 40 }, la = { 8, 46 } }),
		open = k({ free = true, torso = { -22, -8, 6 }, head = { -26 }, rl = { 40, 10 }, ll = { -36, 12 }, ra = { 40, 96 }, la = { 66, 104 } }),
		reel = k({ free = true, torso = { 10, 12, -10 }, head = { 30, 0, 12 }, rl = { 26, 12 }, ll = { -26, 14 }, ra = { 8, 28 }, la = { 16, 34 } }),
		reel2 = k({ free = true, torso = { 20, -10, 9 }, head = { 38, 0, -10 }, rl = { 28, 12 }, ll = { -24, 14 }, ra = { 14, 20 }, la = { 8, 26 } }),
	}
	return K
end
function M.flung(W, b)
	local H, d = W.H, W.d
	local k = keys(H)
	if b <= 0 then H.pose(d.fig, H.clip("combatidle", W.t, true), H.flat(d.pos) + V3(0, H.O.Y, 0), d.dir, 0) return end
	H.pose(d.fig, H.mix(k.crush, k.flung, H.out(b / .14, 2)), d.pos, d.dir, 0, CFrame.Angles(rad(10 + 50 * H.out(b / .5, 1.6)), 0, 0))
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local raw = W.t - W.press - W.at
	local a = math.max(0, raw - M.STOP)
	local shiver = raw < M.STOP and V3(math.noise(W.t * 120, 3), 0, math.noise(W.t * 120, 9)) * .3 or Vector3.zero
	local idle = H.clip("combatidle", W.t, true)
	local at = V3(d.pos.X, H.O.Y + d.y, d.pos.Z) + shiver
	if W.broke then
		local T = H.keys({ { 0, H.guard }, { .06, k.open, "out" }, { .24, k.open }, { .5, k.reel, "io" }, { .82, k.reel2, "io" }, { M.BREAK, k.reel, "io" }, { M.BREAK + .2, idle, "io" } }, a)
		H.pose(d.fig, T, at, d.dir, 1 - H.ss(M.BREAK + .05, M.BREAK + .2, a))
		return
	end
	local face = H.turn(d.face0, d.face, math.min(1, raw / .06))
	local crouch, rest = H.crouch()
	if d.y0 > 1 then -- out of the air: folded round the heel, down, on the feet
		if not d.down then H.pose(d.fig, H.mix(k.flung, k.spiked, H.out(raw / .04, 2)), at, face, 0, CFrame.Angles(rad(W.test.air and 45 * (1 - H.ss(0, .09, raw)) or 0), 0, 0)) return end
		local b = a - d.down
		local L = H.LAND
		H.pose(d.fig, H.keys({ { 0, k.spiked }, { .05, crouch, "out" }, { M.HOLD, rest, "io" }, { M.HOLD + L.UP, idle, "io" } }, b), at, face, math.min(1, b / .04) * (1 - H.ss(M.HOLD + L.UP * .5, M.HOLD + L.UP, b)))
		return
	end
	local L = H.LAND
	local first = H.clip(d.ran and "sprint" or "combatidle", W.press + W.at, true)
	local T = raw < M.STOP and H.mix(first, k.crush, H.out(raw / M.STOP, 2) * .8) or H.keys({ { 0, k.crush }, { .07, crouch, "out" }, { M.HOLD, rest, "io" }, { M.HOLD + L.UP, idle, "io" } }, a)
	H.pose(d.fig, T, at, face, math.min(1, raw / .04) * (1 - H.ss(M.HOLD + L.UP * .5, M.HOLD + L.UP, a)))
end
function M.draw(W, t)
	local H, c, f, k = W.H, W.c, W.fx, keys(W.H)
	local idle = H.clip("combatidle", W.t, true)
	local ground = W.runs and H.clip("sprint", W.t, true) or idle
	local s = clock(W, t)
	if t < 0 then
		H.pose(c.fig, H.mix(ground, k.jump, H.ss(-W.jump, -W.jump + .1, t)), c.pos, c.dir, 0)
	elseif not W.down then
		local T = H.keys({ { 0, k.jump }, { .08, k.tuck, "out" }, { .19, k.tuck }, { .28, k.up, "out" }, { M.DROP, k.over, "io" }, { M.DROP + .055, k.chop, "in" } }, s)
		H.pose(c.fig, T, c.pos, c.dir, 0, CFrame.Angles(-2 * math.pi * H.ss(.01, .25, t), 0, 0))
	else
		local a = t - W.down
		local free = W.at and M.FREE or M.STUCK
		local T = W.at and H.keys({ { 0, k.chop }, { .06, k.land, "out" }, { .16, k.land }, { free, idle, "io" } }, a)
			or H.keys({ { 0, k.chop }, { .06, k.stuck, "out" }, { .22, k.stuck }, { .34, k.tug, "io" }, { free, idle, "io" } }, a)
		H.pose(c.fig, T, c.pos, c.dir, math.min(1, a / .04) * (1 - H.ss(free - .12, free, a)))
	end
	-- the air behind the heel: grows while the leg comes over, stays a moment where it was
	local x = s - M.DROP
	local gone = W.down and t - W.down or 0
	local now = x > .008 and gone < .16 and (x < .03 and 1 or x < .052 and 2 or 3) or 0
	if now > 0 and gone < .03 then
		local leg = c.fig.rig["Right Leg"].CFrame
		local heel = leg * V3(0, -1.1, .3)
		local L = H.unit(heel - leg * V3(0, 1, 0))
		local right = c.dir:Cross(Vector3.yAxis)
		right = H.unit(right - L * right:Dot(L))
		f.at = CFrame.fromMatrix(heel, right, right:Cross(L))
	end
	for i, p in f.arc do
		if i ~= now then p.p.CFrame = FAR
		else
			local tall = 1 + .35 * math.clamp(x / .08, 0, 1)
			local g = V3(1.15, tall, 1)
			p.p.Size = p.size * g
			p.p.CFrame = f.at * CF(0, .5 * gone / .16, 3.05) * CF(p.mid * g)
			p.p.Transparency = .02 + .98 * H.ss(0, .16, gone) -- never quite 0: at 0 Roblox draws the picture without its holes
		end
	end
	if not W.spot then return end
	-- the ground: cracks, broken paving pushed up round the heel
	local a = t - W.down
	local big = W.at and 1 or .8
	local gone2 = H.ss(1.1, 1.5, a)
	f.crack.Size, f.crack.CFrame = V3((6 + 3 * H.out(a / .1, 2)) * big, .05, (6 + 3 * H.out(a / .1, 2)) * big), CF(W.spot + V3(0, .06, 0)) * CFrame.Angles(0, .7, 0)
	f.crack.Cold.Transparency = math.max(1 - H.ss(0, .03, a), gone2)
	for i, p in f.plate do
		local q = (i - .5) / 6 * math.pi * 2 + .25 * (i % 2)
		local out = V3(math.cos(q), 0, math.sin(q))
		local e = H.out(a / .06, 2) - 1.5 * H.ss(.95 + i * .03, 1.35 + i * .03, a)
		local far = (2.7 + .5 * (i * 3 % 2)) * big
		p.p.CFrame = CF(W.spot + out * (far + .3 * H.out(a / .1, 2)) + V3(0, -.95 + 1.15 * e, 0)) * CFrame.lookAt(Vector3.zero, out) * CFrame.Angles(rad(34 + 8 * (i % 3)), 0, rad(9 * (i % 3 - 1))) * p.mid
	end
end
function M.shake(W, t)
	if W.down then return (W.at and .42 or .24) * math.max(0, 1 - (t - W.down) / .24) ^ 2 end
	return W.at and .15 or 0
end
return M
