-- 16 Breaker Palm (A), the heaviest finisher. Press: the right palm goes back to the hip, the left hand points at the enemy. Who runs runs on until 0.40 s; then the front foot stamps into the paving.
-- The palm lands at 0.55 s, or whenever you let go, up to 1.0 s. From 0.10 s until it lands ONE blow does not stop you; the second one breaks it (0.70 s open). A miss leaves you open 0.85 s.
-- Hit: 0.12 s everything stands still, then the enemy flies 40 studs, low, the air bursts out of their back and dust rolls out over the ground. Lands on the feet and skids (H.landing). Through a block: guard broken, 26 studs, half the damage.
-- Test: test.hold = when the palm lands; test.run = the caster comes running (away: always); test.punch = how many punches the dummy gives from 0.25 s on; test.past = it dashes past at 0.25 s and punches from behind; test.guard = blocks from the start
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "breaker_palm", TELL = 0, LOCK = .42, PLANT = .40, HIT = .55, MAX = 1, FIXED = .13, GO = .08, OPEN = .05, LUNGE = 5.2, RUSH = 10, NEAR = 2.6, ARMOUR = .10, DAMAGE = 26, STOP = .12, FAR = 40, UP = 4.5, G = 110, SKID = 5,
	BLOCKED = { damage = 13, far = 26 }, FREE = .5, MISSED = .85, STAGGER = .7, TURN = { 260, 120 }, WIND = .2, ACTIVE = .2 }
local AIR = "rbxasset://n2r/pvp/heel_drop/air.png"
local SAND = "rbxasset://n2r/pvp/breaker_palm/dust.png"
local ROCK, DUST, CHIP, CLOTH = Color3.fromRGB(204, 182, 154), Color3.fromRGB(152, 140, 124), Color3.fromRGB(132, 118, 100), Color3.fromRGB(214, 206, 192)
-- torn dust that stands on the ground, ZonitoVisuals (vfx-textures/zonito/used.md): Stylized Smoke67, by Aestellux
local TORN = "rbxassetid://95791849628501"
M.Pictures = { AIR, SAND, TORN }
M.AGE = 1 -- H.filmClock keeps the particles at the right age on film
local GONE = CF(0, -5000, 0)
local UP = Vector3.yAxis

function M.start(W)
	local H, c, d, f = W.H, W.c, W.d, { bell = {}, plate = {} }
	W.fx = f
	local function air(name)
		local p, mid = H.mesh("breaker_palm", name, M.about[name], Enum.Material.SmoothPlastic, Color3.new(1, 1, 1))
		p.TextureID, p.CastShadow = AIR, false
		return { p = p, mid = mid, size = p.Size }
	end
	for i = 0, 2 do f.bell[i + 1] = air("bell" .. i) end
	f.ring, f.wall, f.wake, f.tick = air("ring"), air("wall"), air("bell0"), air("ring")
	f.draw = air("ring") -- lies on the ground and closes in while you wind up
	for _, q in { f.wall, f.draw } do q.p.TextureID, q.p.Material = SAND, Enum.Material.Sand end
	for i = 1, 6 do
		local n = "plate" .. i % 3
		local p, mid = H.mesh("stone_kickup", n, M.all.stone_kickup[n], Enum.Material.Slate, ROCK:Lerp(Color3.new(1, 1, 1), .07 * (i % 2)))
		local k = 1.25 + .14 * (i * 5 % 4) p.Size *= k
		f.plate[i] = { p = p, mid = CF(mid * k) }
	end
	f.crack = game.ReplicatedStorage.Kurai.InkParts.Cracks:Clone() f.crack.CFrame, f.crack.Parent = GONE, H.fx
	f.crack.Cold.Color3, f.crack.Cold.Transparency = Color3.fromRGB(44, 36, 32), 1
	f.feet, f.body, f.lane, f.round, f.skid = H.host(GONE, V3(2, .2, 2)), H.host(GONE, V3(1, 1, 1)), H.host(GONE, V3(3.4, .2, 2)), H.host(GONE, V3(11, .2, 11)), H.host(GONE, V3(1.4, .2, 1.4))
	local function squeeze(e, a, b) e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(.5 * M.AGE, b), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) }) return e end
	local pale = DUST:Lerp(Color3.new(1, 1, 1), .25)
	-- the picture has a flat foot, so it stays upright and grows from the ground
	local function torn(host, o, n)
		o.sheet, o.size, o.color = TORN, { 1, 1 }, DUST:Lerp(Color3.new(1, 1, 1), .55)
		local e = H.dust(host, o)
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, n * .7, n * .1), NumberSequenceKeypoint.new(.2, n, n * .18), NumberSequenceKeypoint.new(1, n * 1.35, n * .2) })
		e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, .05), NumberSequenceKeypoint.new(.5, .15), NumberSequenceKeypoint.new(1, 1) })
		e.Rotation, e.RotSpeed, e.FlipbookBlendFrames = NumberRange.new(-9, 9), NumberRange.new(-6, 6), true
		return e
	end
	f.dStamp = torn(f.feet, { life = { .5, .8 }, speed = { 13, 20 }, spread = Vector2.new(88, 88), drag = 7, pull = V3(0, -3, 0) }, 1.7)
	f.dPuff = squeeze(H.dust(f.body, { life = { .22, .4 }, speed = { 8, 15 }, size = { .7, 1.2 }, color = CLOTH, spread = Vector2.new(180, 180), drag = 8 }), .2, .5)
	f.dLane = torn(f.lane, { life = { .6, 1 }, speed = { 1, 3 }, spread = Vector2.new(60, 60), pull = V3(0, 1, 0) }, 3.8)
	f.dSkid = torn(f.skid, { life = { .45, .75 }, speed = { 1, 3 }, spread = Vector2.new(60, 60), pull = V3(0, 1, 0) }, 2.8)
	-- the wind-up: dust on the ground is drawn in towards the feet
	f.dIn = squeeze(H.dust(f.round, { life = { .3, .45 }, speed = { 12, 17 }, size = { .7, 1.2 }, color = pale, spread = Vector2.zero, drag = 1, pull = Vector3.zero }), .5, .3)
	f.dIn.Shape, f.dIn.ShapeStyle, f.dIn.ShapeInOut = Enum.ParticleEmitterShape.Cylinder, Enum.ParticleEmitterShapeStyle.Surface, Enum.ParticleEmitterShapeInOut.Inward
	f.chips = H.chips(f.feet, { life = { .4, .7 }, speed = { 16, 34 }, size = .42, color = CHIP })
	for _, n in { "Torso", "Head", "Right Arm", "Left Arm", "Right Leg", "Left Leg" } do H.C.rig[n].CanQuery = true end
	W.R = math.clamp(W.test.hold or M.HIT, M.HIT, M.MAX)
	W.armour, W.pull = 1, 0
	W.G0 = c.vel.Magnitude > 1 and W.R < .7 and M.GO * 1.5 or M.GO -- out of a run the lunge is longer
	if W.test.guard then d.guard = true end
	if W.test.run and W.kind ~= "away" then W.G0 = W.R < .7 and M.GO * 1.5 or M.GO c.pos += V3(0, 0, H.RUN * W.press) c.vel = V3(0, 0, -H.RUN) end
	W.runs = c.vel.Magnitude > 1
end
local function turnTo(H, a, b, most) -- most = radians
	local x = math.atan2(a.X * b.Z - a.Z * b.X, a:Dot(b))
	return CFrame.Angles(0, -math.clamp(x, -most, most), 0) * a
end

---------------------------------------------------------------- the test itself
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	M.enemy(W, t, dt)
	if W.broken then c.pos = W.c0 + W.pushed * 3.5 * H.out((t - W.broken) / .3, 2) return end
	if t < 0 then c.pos += c.vel * dt return end
	W.pull -= dt
	if t < W.R - .1 and t > .04 and W.pull <= 0 then W.pull = .13 f.round.CFrame = CF(c.pos + c.vel * .1 + V3(0, .3, 0)) f.dIn:Emit(2) end
	local R = W.R
	local to = H.flat(d.pos + H.flat(d.vel) * math.max(0, R - t) - c.pos)
	if t < R - M.FIXED then c.dir = turnTo(H, c.dir, H.unit(to), rad(M.TURN[t < M.PLANT and 1 or 2]) * dt) end
	if t < M.PLANT then
		if W.runs then
			local v = math.min(H.RUN, math.max(0, to.Magnitude - M.NEAR - M.RUSH * .6) / (M.PLANT - t))
			c.vel = c.dir * v
			c.pos += c.vel * dt
		end
		return
	end
	if not W.plant then
		W.plant, c.vel = t, Vector3.zero
		W.foot = c.pos + c.dir * 1.3
		f.feet.CFrame = CF(W.foot + V3(0, .75, 0)) f.dStamp:Emit(6)
	end
	if t >= R - W.G0 and not W.go then
		local far = W.runs and R < .7 and M.RUSH or M.LUNGE
		W.go = c.dir * math.clamp(to:Dot(c.dir) - M.NEAR, 0, far) / W.G0
		W.look = c.dir
		W.note(("lunges %.1f studs, dummy %.1f away"):format(W.go.Magnitude * W.G0, H.flat(d.pos - c.pos).Magnitude))
	end
	if W.go and t < R then c.pos += W.go * dt end
	if t >= R - .005 and t <= R + M.OPEN and not W.at then
		local mid = c.pos + c.dir * 2.6 + V3(0, 3.2, 0)
		if (W.touch(CFrame.lookAt(mid, mid + c.dir), V3(3.4, 3.6, 4.2))) then M.strike(W, t) end
	elseif t > R + M.OPEN and not W.at and not W.missed then
		W.missed = t
		W.spot = c.pos + c.dir * 3
		W.note(("MISS, dummy %.1f studs away, %.1f high; open for %.2f s"):format(H.flat(d.pos - c.pos).Magnitude, d.pos.Y - H.O.Y, M.MISSED))
	end
	if W.at then
		local b = t - W.at - M.STOP
		if b < 0 then d.pos = W.p0 + W.dir * .7 * H.out((t - W.at) / .04, 2) d.y = 0 return end
		if not W.off then W.off, W.lane = t, 0 end
		local x = math.min(b / W.air, 1)
		d.y = b < W.air and math.max(0, W.v0 * b - M.G * b * b / 2) or 0
		local out = (W.far - M.SKID) * x + (b > W.air and M.SKID * H.out((b - W.air) / .4, 2.4) or 0)
		d.pos = W.p0 + W.dir * (.7 + out)
		if W.lane < 6 and out > 1.5 + W.lane * 4.5 then W.lane += 1 f.lane.CFrame = CF(d.pos + V3(0, 1.2, 0)) f.dLane:Emit(2) end -- the ground under the flight
		if b > W.air and b < W.air + .3 then
			W.dust = (W.dust or 0) - dt
			if W.dust <= 0 then W.dust = .07 f.skid.CFrame = CF(d.pos + V3(0, .9, 0)) f.dSkid:Emit(2) end
		end
		if b >= W.air and not W.landed then W.landed = true W.note(("on their feet, free again %.2f s after the blow, %.0f studs away"):format(M.STOP + W.air + H.LAND.LAG, W.far + H.flat(W.p0 - c.pos).Magnitude)) end
	end
end
function M.strike(W, t)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.at, W.hit, W.dir = t, true, c.dir
	W.p0 = H.flat(d.pos) + V3(0, H.O.Y, 0)
	W.high = d.pos.Y - H.O.Y
	W.block = d.guard and d.dir:Dot(-c.dir) > 0
	W.far = W.block and M.BLOCKED.far or M.FAR
	W.v0 = math.sqrt(2 * M.G * M.UP)
	W.air = 2 * W.v0 / M.G
	d.ran, d.face0 = d.vel.Magnitude > 1 and d.state == "free", d.vel.Magnitude > 1 and d.vel.Unit or d.dir
	W.back = c.dir:Dot(d.face0) > .35
	d.state, d.y = "hit", 0
	d.pose = function() M.dummy(W) end
	W.damage(W.block and M.BLOCKED.damage or M.DAMAGE)
	W.spot = c.pos + c.dir * 1.6
	f.feet.CFrame = CF(W.spot + V3(0, .75, 0)) f.dStamp:Emit(5) f.chips:Emit(8)
	f.body.CFrame = CF(W.p0 + V3(0, 3.4, 0)) f.dPuff:Emit(5)
	W.note(("HIT %.1f studs in front%s%s"):format(H.flat(W.p0 - c.pos).Magnitude, W.block and ", GUARD BROKEN" or "", W.absorbed and ", after taking a punch" or ""))
end
-- the enemy's answers
function M.enemy(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	if d.state == "hit" then return end
	if W.test.past and t >= .25 then
		if not W.pastTo then
			local away = H.unit(H.flat(c.pos - d.pos))
			W.pastTo = c.pos + away * 3 + away:Cross(UP) * 3.2
			d.state = "past" W.note("the dummy dashes past")
			W.pastFrom = d.pos
		end
		local to = H.flat(W.pastTo - d.pos)
		if not W.passed then
			d.vel = H.unit(to) * H.DASH
			d.pos += d.vel * dt
			d.dir = H.unit(to)
			if to.Magnitude < 1.2 then W.passed, d.vel = t, Vector3.zero end
		else d.dir = H.turn(d.dir, H.unit(H.flat(c.pos - d.pos)), 1 - math.exp(-20 * dt)) end
	end
	local many = W.test.punch or W.passed and 1 or 0
	local first = W.passed and W.passed + .12 or .25
	if many > 0 and not W.jab and t >= first then W.jab, W.count, d.state, d.vel = t, 1, "jab", Vector3.zero d.pose = function() M.puncher(W) end W.note("the dummy punches") end
	if not W.jab then return end
	local b = t - W.jab
	if b >= M.WIND and b < M.WIND + M.ACTIVE and W.fist ~= W.count then
		M.you(W, t)
		local at = d.pos + d.dir * 3 + V3(0, 3, 0)
		local q = OverlapParams.new()
		q.FilterType, q.FilterDescendantsInstances = Enum.RaycastFilterType.Include, { H.C.rig }
		if #workspace:GetPartBoundsInBox(CFrame.lookAt(at, at + d.dir), Vector3.one * 3.25, q) > 0 then
			W.fist = W.count
			f.body.CFrame = CF(c.pos + (d.pos - c.pos).Unit * .8 + V3(0, 3.4, 0)) f.dPuff:Emit(4)
			W.blowAt = CFrame.lookAt(c.pos + (d.pos - c.pos).Unit * 1 + V3(0, 3.4, 0), d.pos + V3(0, 3.4, 0))
			W.pushed = d.dir
			if W.armour > 0 and t >= M.ARMOUR and t < W.R and not W.missed then W.armour, W.absorbed = 0, t W.note("ARMOUR takes the punch, the palm goes on")
			elseif t < W.R then W.broken, W.absorbed, W.c0 = t, t, c.pos W.note(("ARMOUR BROKEN by punch %d, %.2f s before the palm"):format(W.count, W.R - t))
			else W.broken, W.absorbed, W.c0 = t, t, c.pos W.note(("PUNISHED, %.2f s before the caster is free"):format(W.missed and W.missed + M.MISSED - t or 0)) end
		end
	elseif b >= M.WIND + M.ACTIVE then
		if W.count < many then W.count += 1 W.jab = t
		elseif b >= .62 then W.jab, W.test0 = math.huge, true d.state, d.pose = "stand", nil end
	end
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		cock = k({ free = true, torso = { 14, -56, 0, 0, 0, .1 }, head = { 4, 44 }, ra = { -56, 30 }, la = { 88, -2 }, rl = { -40, 14 }, ll = { 42, 10 } }),
		load = k({ free = true, torso = { 26, -72, 0, 0, 0, .35 }, head = { 0, 58 }, ra = { -78, 34 }, la = { 94, -8 }, rl = { -54, 16 }, ll = { 60, 10 } }),
		carry = k({ torso = { 26, -26 }, head = { 0, 22 }, ra = { -76, 30 }, la = { 74, 10 } }),
		thrust = k({ free = true, torso = { 34, 58, 0, 0, 0, -.6 }, head = { 0, -46 }, ra = { 90, -8 }, la = { -72, 34 }, rl = { 52, 8 }, ll = { -50, 8 } }),
		after = k({ free = true, torso = { 24, 40, 0, 0, 0, -.3 }, head = { 0, -30 }, ra = { 84, 0 }, la = { -40, 34 }, rl = { 54, 10 }, ll = { -50, 10 } }),
		over = k({ free = true, torso = { 58, 48, 0, 0, 0, -.5 }, head = { -10, -28 }, ra = { 50, 10 }, la = { -20, 60 }, rl = { 74, 10 }, ll = { -46, 12 } }),
		knee = k({ free = true, torso = { 52, 10, 0 }, head = { -4 }, ra = { 38, 10 }, la = { 30, 20 }, rl = { 62, 12 }, ll = { -36, 14 } }),
		hurt = k({ free = true, torso = { -28, 30, 12 }, head = { -36, 30 }, ra = { 70, 66 }, la = { -20, 72 }, rl = { 34, 12 }, ll = { -44, 14 } }),
		-- the enemy: folded round the palm; hit in the back: bent open
		fold = k({ torso = { 54 }, head = { 34 }, ra = { 104, 14 }, la = { 96, 18 }, rl = { 92, 10 }, ll = { 80, 14 } }),
		fly = k({ torso = { 36 }, head = { 24 }, ra = { 112, 26 }, la = { 98, 32 }, rl = { 74, 14 }, ll = { 58, 18 } }),
		arch = k({ torso = { -34 }, head = { -34 }, ra = { -40, 60 }, la = { -30, 66 }, rl = { -30, 12 }, ll = { -44, 14 } }),
		pcock = k({ free = true, torso = { 6, -36, 0 }, head = { 4, 28 }, ra = { -30, 40 }, la = { 70, 10 }, rl = { -20, 8 }, ll = { 28, 8 } }),
		punch = k({ free = true, torso = { 26, 42, 0 }, head = { 4, -30 }, rl = { 48, 6 }, ll = { -48, 8 }, ra = { 94, -4 }, la = { -34, 28 } }),
		pcock2 = k({ free = true, torso = { 6, 36, 0 }, head = { 4, -28 }, la = { -30, 40 }, ra = { 70, 10 }, ll = { -20, 8 }, rl = { 28, 8 } }),
		punch2 = k({ free = true, torso = { 26, -42, 0 }, head = { 4, 30 }, ll = { 48, 6 }, rl = { -48, 8 }, la = { 94, -4 }, ra = { -34, 28 } }),
	}
	return K
end
function M.you(W, t)
	local H, c, k = W.H, W.c, keys(W.H)
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0) return end
	if W.broken then
		local a = t - W.broken
		H.pose(c.fig, H.keys({ { 0, k.load }, { .06, k.hurt, "out" }, { .28, k.hurt }, { M.STAGGER, idle, "io" } }, a), c.pos, c.dir, 1 - H.ss(M.STAGGER - .14, M.STAGGER, a)) return
	end
	local R, T, stand = W.R, nil, nil
	if t < M.PLANT and W.runs then
		local run = H.clip("sprint", W.t, true)
		local up = {}
		for part, cf in k.carry do up[part] = (part == "Right Leg" or part == "Left Leg") and run[part] or cf end
		T = H.mix(run, up, H.out(t / .14, 2))
		local w = H.ss(M.PLANT - .10, M.PLANT, t)
		T, stand = H.mix(T, k.load, w), w
	elseif t < R - W.G0 then
		T = W.runs and k.load or H.keys({ { 0, W.poseCasterFree(W.press) }, { .15, k.cock, "out" }, { M.PLANT - .05, k.load, "io" } }, t)
		stand = math.min(1, t / .1)
	elseif not W.missed then
		local a = W.at and t - W.at - M.STOP or 0
		T = H.keys({ { R - W.G0, k.load }, { R - .01, k.thrust, "in" } }, t)
		if a > 0 then T = H.keys({ { 0, k.thrust }, { .18, k.thrust }, { .34, k.after, "io" }, { M.FREE, idle, "io" } }, a) end
		stand = 1 - H.ss(M.FREE - .14, M.FREE, a)
	else
		local a = t - W.missed
		T = H.keys({ { 0, k.thrust }, { .16, k.over, "out" }, { .38, k.over }, { .6, k.knee, "io" }, { M.MISSED, idle, "io" } }, a)
		stand = 1 - H.ss(M.MISSED - .16, M.MISSED, a)
	end
	-- the strain of holding it, and the jolt of a blow that is taken
	local j = t < R - W.G0 and .05 * H.ss(.2, .55, t) + .05 * H.ss(.55, .9, t) or 0
	local at = c.pos + V3(math.noise(W.t * 38, 2), 0, math.noise(W.t * 38, 6)) * j
	if W.absorbed then local a = t - W.absorbed at += W.pushed * .55 * H.out(a / .04, 2) * (1 - H.ss(.06, .24, a)) end
	H.pose(c.fig, T, at, c.dir, stand)
end
function M.puncher(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local b = W.t - W.press - W.jab
	local even = W.count % 2 == 0
	local idle = H.clip("combatidle", W.t, true)
	local list = { { 0, even and k.punch or idle }, { .09, even and k.pcock2 or k.pcock, "out" }, { M.WIND, even and k.punch2 or k.punch, "in" }, { .4, even and k.punch2 or k.punch }, { .62, idle, "io" } }
	H.pose(d.fig, H.keys(list, b), d.pos, d.dir, (even and 1 or math.min(1, b / .08)) * (1 - H.ss(.5, .62, b)))
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local a = W.t - W.press - W.at
	local face = W.back and W.dir or -W.dir
	local first = W.block and H.guard or H.clip(d.ran and "sprint" or "combatidle", W.press + W.at, true)
	local fold, fly, s = W.back and k.arch or k.fold, W.back and k.arch or k.fly, W.back and -1 or 1
	if a < M.STOP then
		local j = V3(math.noise(W.t * 120, 3), 0, math.noise(W.t * 120, 9)) * .34 * (1 - a / M.STOP * .5)
		H.pose(d.fig, H.mix(first, fold, H.out(a / .05, 2)), d.pos + V3(0, W.high * (1 - H.out(a / .06, 2)) + .25, 0) + j, H.turn(d.face0, face, math.min(1, a / .05)), 0) return
	end
	local b = a - M.STOP
	if H.landing(W, b - W.air, { air = fly, tip = 34 * s, y = d.y, face = face }) then return end
	local x = H.ss(0, W.air - H.LAND.TURN, b)
	H.pose(d.fig, H.mix(fold, fly, x), d.pos + V3(0, d.y + .25 * (1 - x), 0), face, 0, CFrame.Angles(rad(34 * s * x), 0, 0))
end
local function show(q, cf, g, clear)
	q.p.Size = q.size * g
	q.p.CFrame = cf * CF(q.mid * g)
	q.p.Transparency = math.clamp(clear, .02, 1)
end
function M.draw(W, t)
	local H, c, f = W.H, W.c, W.fx
	H.filmClock(W)
	M.you(W, t)
	-- air dragged along by the palm during the lunge
	if W.go and t < W.R + .05 and t > W.R - W.G0 * .6 and not W.broken then show(f.wake, CFrame.lookAt(H.hand(c.fig), H.hand(c.fig) - c.dir), V3(.62, .62, .9), .25 + .75 * H.ss(W.R, W.R + .05, t)) else f.wake.p.CFrame = GONE end
	local z = t / .26 % 1
	if t > .05 and t < W.R - W.G0 and not W.broken then local g = 2.6 - 1.9 * z show(f.draw, CF(c.pos + V3(0, .12, 0)) * CFrame.Angles(0, t * 1.2 + math.floor(t / .26) * 2, 0) * CFrame.Angles(math.pi / 2, 0, 0), V3(g, g, 1.6), 1 - .8 * H.ss(0, .35, z) * (1 - H.ss(.75, 1, z))) else f.draw.p.CFrame = GONE end
	-- a blow that is taken
	local a = W.absorbed and t - W.absorbed or 1
	if a < .16 then local g = .22 + .30 * H.out(a / .12, 2) show(f.tick, W.blowAt, V3(g, g, g), .05 + .95 * H.ss(.05, .16, a)) else f.tick.p.CFrame = GONE end
	-- the foot in the paving
	if W.plant then
		local x = t - W.plant
		local big = W.spot and (W.at and 1 or .75) or .55
		local late = W.spot and t - (W.at or W.missed) or 0
		local gone = H.ss(1.2, 1.6, late)
		local s = (W.spot and 5 + 6 * H.out(late / .1, 2) or 4 * H.out(x / .06, 2) + 1) * (W.at and 1 or W.spot and .6 or 1)
		f.crack.Size, f.crack.CFrame = V3(s, .05, s), CF((W.spot or W.foot) + V3(0, .06, 0)) * CFrame.Angles(0, .7, 0)
		f.crack.Cold.Transparency = math.max(1 - H.ss(0, .03, x), gone)
		if W.at then
			for i, p in f.plate do
				local q = (i - .5) / 6 * math.pi * 2 + .25 * (i % 2)
				local out = V3(math.cos(q), 0, math.sin(q))
				local e = H.out(late / .06, 2) - 1.5 * H.ss(1.05 + i * .03, 1.45 + i * .03, late)
				p.p.CFrame = CF(W.spot + out * (2.6 + .5 * (i * 3 % 2) + .35 * H.out(late / .1, 2)) + V3(0, -.95 + 1.1 * e, 0)) * CFrame.lookAt(Vector3.zero, out) * CFrame.Angles(rad(32 + 8 * (i % 3)), 0, rad(9 * (i % 3 - 1))) * p.mid
			end
		end
	end
	if not W.at then return end
	-- the air: out of the enemy's back, a ring round the blow, a wall of dust over the ground
	local x = t - W.at
	local mid = W.p0 + V3(0, 3.3, 0)
	local face = CFrame.lookAt(mid, mid + W.dir)
	local n = x < .015 and 0 or x < .07 and 1 or x < .14 and 2 or x < .42 and 3 or 0
	for i, q in f.bell do
		if i ~= n then q.p.CFrame = GONE
		else
			local g = (W.block and .8 or 1) * (1 + .5 * H.out((x - .14) / .28, 2) * (i == 3 and 1 or 0))
			show(q, face * CF(0, 0, -.6 - 9 * H.out((x - .14) / .3, 2)), V3(g, g, g), .02 + .98 * H.ss(.18, .42, x))
		end
	end
	local g = .35 + 1.85 * H.out(x / .2, 2.6)
	if x < .3 then show(f.ring, face * CF(0, 0, .4), V3(g, 1.2, g) , .22 + .78 * H.ss(.08, .28, x)) else f.ring.p.CFrame = GONE end
	local w = .45 + 1.9 * H.out(x / .7, 2.2)
	if x < .75 then show(f.wall, CFrame.lookAt(W.p0, W.p0 + W.dir) * CF(0, .05, 1.5 - 5 * H.out(x / .7, 2)), V3(w, .8 + .5 * w, w), .12 + .88 * H.ss(.25, .75, x)) else f.wall.p.CFrame = GONE end
end
function M.shake(W, t)
	if W.broken then return .35 * math.max(0, 1 - (t - W.broken) / .22) ^ 2 end
	if W.at then return .8 * math.max(0, 1 - (t - W.at) / .42) ^ 2 end
	if W.absorbed and t - W.absorbed < .2 then return .22 * math.max(0, 1 - (t - W.absorbed) / .18) ^ 2 end
	return W.plant and .16 * math.max(0, 1 - (t - W.plant) / .14) ^ 2 or 0
end
return M
