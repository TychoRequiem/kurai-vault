-- 3 Wire Snap (D). A weighted wire, 0.24 s, 140 studs/s, 42 studs. It goes round the arm, comes tight, and yanks the enemy to 5 studs in front of you, where they stumble for 0.45 s: time for an M1.
-- You keep running while you throw. A miss: the wire has to come back first (0.5 s).
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "wire_snap", TELL = 0, LOCK = .24, SPEED = 140, REACH = 42, WIDE = 3, DAMAGE = 3, NEAR = 5, STUN = .45 }
local WRAP, TIGHT, PULL = .06, .10, .28
local LET, HOME = .16, .2 -- the wire lets go this long after the pull, and is back in the sleeve this long after that
local IRON, WIRE, DUST = Color3.fromRGB(92, 94, 102), Color3.fromRGB(176, 176, 178), Color3.fromRGB(152, 140, 124)
function M.start(W)
	local H, f = W.H, {}
	W.fx = f
	local function piece(n) local p, mid = H.mesh("wire_snap", n, M.about[n], Enum.Material.Metal, IRON) return { p = p, mid = CF(mid) } end
	local BIG = 1.3 -- the weight, to be seen at 140 studs/s
	f.weight, f.coil = piece("weight"), piece("coil") f.weight.p.Size *= BIG f.weight.mid = CF(f.weight.mid.Position * BIG)
	f.wire = H.beam({ w0 = .15, w1 = .15, color = WIRE, segments = 24 })
	f.feet = H.host(CF(0, -5000, 0), V3(1.4, .2, 1.4))
	f.skid = H.dust(f.feet, { life = { .3, .5 }, speed = { 2, 5 }, size = { .9, 1.5 }, color = DUST, spread = Vector2.new(50, 50), rate = 24 })
	f.brace = H.host(CF(0, -5000, 0), V3(1.2, .2, 1.2))
	f.dust = H.dust(f.brace, { life = { .3, .5 }, speed = { 3, 6 }, size = { .9, 1.5 }, color = DUST, spread = Vector2.new(70, 70) })
end
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	local keep = W.hit and math.max(0, 1 - (t - W.t0) / .1) or t < .4 and 1 or math.max(0, 1 - (t - .4) / .2)
	c.pos += c.vel * keep * dt
	if t >= M.LOCK and not W.dir then
		W.from = c.pos + V3(0, 3.2, 0)
		local to = H.lead(W.from, d.pos, d.vel, M.SPEED)
		W.dir, W.s = H.unit(H.flat(to - c.pos)), 1.5
		c.dir = W.dir
		W.note(("throw: dummy %.1f studs away"):format((d.pos - c.pos).Magnitude))
	end
	if W.dir and not W.hit and not W.gone then
		W.s += M.SPEED * dt
		W.at = W.from + W.dir * W.s
		W.near = math.min(W.near or 99, H.flat(d.pos - W.at).Magnitude)
		if (W.touch(CFrame.lookAt(W.at, W.at + W.dir), V3(M.WIDE, 1.6, M.SPEED * dt + .6))) then
			W.hit, W.t0 = true, t
			d.state, d.p0, d.run = "wire", d.pos, d.vel
			d.pose = function() M.dummy(W) end
			W.damage(M.DAMAGE)
			W.note(("HIT after %.0f studs of wire"):format(W.s))
		elseif W.s > M.REACH then W.gone = t W.note(("MISS, closest %.1f studs"):format(W.near)) end
	end
	if W.hit then
		local a = t - W.t0
		if a < WRAP + TIGHT then -- still moving, the wire runs out and stops them
			local k = WRAP + TIGHT
			d.pos = d.p0 + d.run * (a - a * a / (2 * k))
			W.p1, W.fly = d.pos, 0
		else
			if not W.goal then
				W.goal = c.pos + H.unit(H.flat(d.pos - c.pos)) * math.min(M.NEAR, H.flat(d.pos - c.pos).Magnitude)
				f.feet.CFrame, f.skid.Enabled = CF(d.pos), true
				f.brace.CFrame = CF(c.pos + c.dir * 1.2 + V3(0, .2, 0)) f.dust:Emit(4)
				W.note(("yank from %.1f studs"):format((d.pos - c.pos).Magnitude))
			end
			local q = math.clamp((a - WRAP - TIGHT) / PULL, 0, 1)
			d.pos = W.p1:Lerp(W.goal, q < 1 and 1 - (1 - q) ^ 1.6 or 1)
			W.fly = 1.3 * math.sin(math.pi * math.min(1, q * 1.05))
			f.feet.CFrame = CF(d.pos + V3(0, .2, 0))
			if q >= 1 and f.skid.Enabled then f.skid.Enabled = false f.brace.CFrame = f.feet.CFrame f.dust:Emit(4) W.note(("in front of the caster, %.1f studs, open for %.2f s"):format((d.pos - c.pos).Magnitude, M.STUN)) end
		end
		c.dir = H.unit(H.flat(d.pos - c.pos))
	end
end
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		wind = k({ torso = { -8, -48, 0 }, head = { 6, 40 }, rl = { -20, 12 }, ll = { 34, 10 }, ra = { -50, 62 }, la = { 84, 10 } }),
		throw = k({ torso = { 20, 32, 0 }, head = { -12, -28 }, rl = { -34, 12 }, ll = { 54, 10 }, ra = { 104, -4 }, la = { -34, 30 } }),
		reach = k({ torso = { 12, 22, 0 }, head = { -8, -18 }, rl = { -24, 12 }, ll = { 42, 10 }, ra = { 94, 0 }, la = { 20, 24 } }),
		grip = k({ torso = { 16, 14, 0 }, head = { -10, -12 }, rl = { -20, 14 }, ll = { 48, 12 }, ra = { 88, -10 }, la = { 82, -22 } }),
		yank = k({ torso = { -26, -52, 0 }, head = { 14, 46 }, rl = { 6, 16 }, ll = { 60, 14 }, ra = { -22, 42 }, la = { 34, -6 } }),
		ready = k({ torso = { 8, -30, 0 }, head = { -4, 26 }, rl = { -8, 12 }, ll = { 34, 10 }, ra = { -24, 26 }, la = { 66, 4 } }),
		-- the dummy
		caught = k({ torso = { -4, 18, 0 }, head = { -4, -10 }, rl = { 18, 8 }, ll = { -20, 8 }, ra = { 78, 16 }, la = { -20, 38 } }),
		dragged = k({ torso = { 0, 28, 0 }, head = { -26, -16 }, rl = { -26, 8 }, ll = { -52, 12 }, ra = { 122, -4 }, la = { -58, 44 } }),
		stumble = k({ torso = { 38, 16, 0 }, head = { 8 }, rl = { 78, 8 }, ll = { -8, 10 }, ra = { 46, 14 }, la = { -30, 46 } }),
		sway = k({ torso = { 24, -8, 4 }, head = { 14 }, rl = { 46, 8 }, ll = { -8, 10 }, ra = { 16, 14 }, la = { 8, 22 } }),
	}
	return K
end
function M.dummy(W)
	local H, d, c, k = W.H, W.d, W.c, keys(W.H)
	local a = W.t - W.press - W.t0
	local j = WRAP + TIGHT
	local e = j + PULL
	local base = d.run.Magnitude > 1 and H.clip("sprint", W.t - a, true) or H.clip("combatidle", W.t - a, true)
	local T = H.keys({ { 0, base }, { j, k.caught, "out" }, { j + .07, k.dragged, "out" }, { e - .05, k.dragged }, { e + .05, k.stumble, "out" }, { e + .28, k.sway, "io" }, { e + M.STUN, k.sway }, { e + M.STUN + .2, H.clip("combatidle", W.t, true), "io" } }, a)
	local dir = H.unit(d.run.Magnitude > 1 and d.run or d.dir):Lerp(H.unit(H.flat(c.pos - d.pos)), H.ss(.02, j + .04, a))
	local tip = 52 * H.ss(j - .02, j + .1, a) * (1 - H.ss(e - .08, e + .06, a))
	local air = H.ss(j, j + .04, a) * (1 - H.ss(e - .04, e, a))
	H.pose(d.fig, T, d.pos + V3(0, (W.fly or 0) * air, 0), dir, 1 - air, CFrame.Angles(rad(-tip), 0, 0))
end
function M.draw(W, t)
	local H, c, d, f, k = W.H, W.c, W.d, W.fx, keys(W.H)
	local free = W.poseCasterFree(W.t)
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, free, c.pos, c.dir, 0) return end
	local list = { { 0, free }, { .13, k.wind, "out" }, { M.LOCK, k.throw, "in" }, { .34, k.reach, "io" } }
	local stop = .95
	if W.hit then
		local j = W.t0 + WRAP + TIGHT
		list = { { 0, free }, { .13, k.wind, "out" }, { M.LOCK, k.throw, "in" }, { math.max(W.t0, M.LOCK + .01), k.reach, "io" }, { j - .03, k.grip, "out" }, { j + .08, k.yank, "out" }, { j + PULL - .04, k.yank }, { j + PULL + .14, k.ready, "io" }, { j + PULL + .5, idle, "io" } }
		stop = j + PULL + .5
	elseif W.gone then list[#list + 1] = { W.gone + .2, k.reach } list[#list + 1] = { W.gone + .5, idle, "io" } stop = W.gone + .5 end
	local T = H.keys(list, t)
	if c.vel.Magnitude > 1 and not W.hit and t < .4 then local w = H.mix(free, T, .25) T["Right Leg"], T["Left Leg"] = w["Right Leg"], w["Left Leg"] end
	H.pose(c.fig, T, c.pos, c.dir, math.clamp(math.min(t / .08, (stop - t) / .2), 0, 1))

	-- the wire: slack while it flies, dead straight when it bites
	local hand = H.hand(c.fig)
	local head
	local free0 = W.hit and t - (W.t0 + WRAP + TIGHT + PULL + LET) or -1 -- > 0: let go
	if free0 > HOME or W.gone and t > W.gone + .5 then f.wire.beam.Enabled = false f.weight.p.CFrame, f.coil.p.CFrame = CF(0, -5000, 0), CF(0, -5000, 0) return end
	if t < M.LOCK then -- it swings from the hand
		head = hand + V3(0, -1.1, 0) + c.dir * math.sin(t * 40) * .5
	elseif W.hit then
		head = (d.fig.rig["Right Arm"].CFrame * CF(0, -.55, 0)).Position
		if free0 > 0 then head = head:Lerp(hand, H.ss(0, HOME, free0)) - V3(0, 1.1 * math.sin(math.pi * math.clamp(free0 / HOME, 0, 1)), 0) end
	elseif W.gone then head = W.at:Lerp(hand + V3(0, -.8, 0), H.ss(0, .4, t - W.gone)) - V3(0, 2.6 * math.sin(math.pi * math.clamp((t - W.gone) / .4, 0, 1)), 0)
	else head = W.at end
	f.wire.set(hand, head)
	local b, way = f.wire.beam, head - hand
	b.Enabled = true
	local slack = W.hit and 1 - H.ss(WRAP, WRAP + .05, t - W.t0) or 1
	if W.hit and t > W.t0 + WRAP + TIGHT + PULL then slack = 1 end
	local side = way.Magnitude > .1 and way.Unit or c.dir
	f.wire.a.WorldCFrame = CFrame.lookAt(hand, hand + (side + V3(0, -.28, 0) * slack)) * CFrame.Angles(0, rad(90), 0)
	f.wire.b.WorldCFrame = CFrame.lookAt(head, head + (side + V3(0, .3, 0) * slack)) * CFrame.Angles(0, rad(90), 0)
	b.CurveSize0, b.CurveSize1 = way.Magnitude / 3, way.Magnitude / 3
	local bite = W.hit and math.max(0, 1 - math.abs(t - W.t0 - WRAP - .06) / .09) or 0 -- light runs along it as it comes tight
	b.Color, b.Brightness, b.LightInfluence = ColorSequence.new(WIRE:Lerp(Color3.fromRGB(250, 246, 232), bite)), 1 + bite, 1 - bite
	f.weight.p.CFrame = W.hit and free0 <= 0 and (d.fig.rig["Right Arm"].CFrame * CF(.62, -.95, 0) * CFrame.Angles(rad(180), 0, 0) * f.weight.mid) or CFrame.lookAt(head, head + side) * CFrame.Angles(rad(90), 0, 0) * CFrame.Angles(0, t * 14, 0) * f.weight.mid
	local on = W.hit and H.out((t - W.t0) / WRAP, 2) or 0
	f.coil.p.CFrame = on > 0 and free0 <= 0 and d.fig.rig["Right Arm"].CFrame * CF(0, -.35, 0) * CFrame.Angles(0, (1 - on) * 9, 0) * f.coil.mid or CF(0, -5000, 0)
end
function M.shake(W, t)
	if not W.hit then return 0 end
	return .14 * math.max(0, 1 - math.abs(t - W.t0 - WRAP - TIGHT) / .1)
end
return M
