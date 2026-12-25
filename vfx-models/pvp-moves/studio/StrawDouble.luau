-- 14 Straw Double (B), a feint, no damage. While you run: 0.10 s after the press your run goes on without you: a copy with your look and your running pose, 41 studs/s, straight on for 1 s.
-- You brake for a moment (so from the front you come out from BEHIND the copy) and cut away to the side. A blow or a thrown thing on the copy: for 0.06 s it stands there as a straw man in the same pose, then it bursts.
-- A fist that goes into it is stuck in the straw for a moment: free 0.80 s after the punch started instead of 0.62.
-- Nobody hits it: it falls apart after 1 s, or when it runs into someone. The copy has no shadow and no footsteps (here: no dust at its feet); you have both.
-- Test: test.run = "at" (at the enemy) | "across" | "flee"; test.rule = how the enemy picks: "near" (nearest) | "ahead" (most straight in front of it) | "sharp" (looks for the shadow, goes for the real one from 0.45 s after the split) | "block" (stands behind its guard); in the first 0.25 s after the split it cannot answer yet and goes on with the runner it was watching, which is the copy;
-- test.stone = when it starts a throw, seconds after the press; test.go = "hunt" (you come back round and punch) | "off"; test.side = 1 right, -1 left; test.cut = degrees; test.out = seconds before you turn back in
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "straw_double", TELL = .10, LOCK = .10, SPLIT = .10, LIFE = 1, NOTICE = .45, STOP = .06, WIND = .2, ACTIVE = .2, FREE = .62, STUCK = .80, REACT = .25, FIST = { ahead = 3, size = 3.25 }, STONE = 95, DAMAGE = 6 }
local PIC = "rbxasset://n2r/pvp/straw_double/straw.png"
local DUST, STRAW, PEBBLE = Color3.fromRGB(152, 140, 124), Color3.fromRGB(214, 180, 112), Color3.fromRGB(150, 146, 140)
M.Pictures = { PIC }
M.AGE = .5 -- see SmokeStep: only for filming in the editor
local GONE = CF(0, -5000, 0)
local UP = Vector3.yAxis
local BODY = { "Torso", "Head", "Right Arm", "Left Arm", "Right Leg", "Left Leg" }
local JOINT = { Torso = { "HumanoidRootPart", "RootJoint" }, Head = { "Torso", "Neck" }, ["Right Arm"] = { "Torso", "Right Shoulder" }, ["Left Arm"] = { "Torso", "Left Shoulder" }, ["Right Leg"] = { "Torso", "Right Hip" }, ["Left Leg"] = { "Torso", "Left Hip" } }

function M.start(W)
	local H, c, d, f = W.H, W.c, W.d, {}
	W.fx = f
	-- the copy: your own figure, without a shadow
	local rig = H.C.rig:Clone()
	rig.Name = "StrawCopy"
	for _, p in rig:GetDescendants() do if p:IsA("BasePart") then p.CastShadow = false end end
	local j = {}
	for part, q in JOINT do j[part] = rig[q[1]][q[2]] end
	f.copy = { rig = rig, j = j, root = rig.HumanoidRootPart, face = rig:FindFirstChild("Fake") and rig.Fake:FindFirstChild("Head"), hair = rig:FindFirstChild("TestHair"), hairOn = H.C.hairOn }
	for _, r in { rig, H.C.rig } do for _, n in BODY do r[n].CanQuery = true end end
	-- the test dummy is straw itself: grey here, so that all straw on the picture comes from the copy
	for _, n in BODY do H.D.rig[n].Color = n:find(" ") and Color3.fromRGB(150, 144, 138) or Color3.fromRGB(112, 108, 112) end
	-- the straw
	local function piece(name, col)
		local p, mid = H.mesh("straw_double", name, M.about[name], Enum.Material.SmoothPlastic, col or Color3.fromRGB(255, 238, 218))
		p.TextureID = PIC
		return { p = p, mid = mid, size = p.Size }
	end
	f.man, f.open, f.bits = {}, {}, {}
	for _, n in BODY do
		f.man[n] = piece(n == "Torso" and "trunk" or n == "Head" and "head" or "limb")
		if n ~= "Head" then f.open[n] = piece(n == "Torso" and "trunk_open" or "limb_open") end
	end
	for i = 1, 7 do f.bits[i] = piece(i == 7 and "rope" or "loose" .. i % 2) end
	f.floor = piece("floor")
	f.feet, f.body = H.host(GONE, V3(.7, .1, .7)), H.host(GONE, V3(1.6, 3, 1.2))
	local function squeeze(e, a, b) e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(.5 * M.AGE, b), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) }) return e end
	f.step = squeeze(H.dust(f.feet, { life = { .3, .45 }, speed = { 1, 3 }, size = { 1, 1.6 }, color = DUST, spread = Vector2.new(50, 50) }), .3, .6)
	f.puff = squeeze(H.dust(f.body, { life = { .4, .7 }, speed = { 5, 12 }, size = { 1.6, 2.6 }, color = STRAW:Lerp(Color3.new(1, 1, 1), .35), spread = Vector2.new(180, 180), drag = 6 }), .35, .6)
	f.chaff = H.chips(f.body, { life = { .5, .9 }, speed = { 12, 26 }, size = .34, color = STRAW, spread = Vector2.new(75, 75) })
	if W.test.stone then f.stone = { H.mesh("skipping_stone", "pebble", M.all.skipping_stone.pebble, Enum.Material.Slate, PEBBLE) } end
	-- how you run
	local run = W.test.run or "at"
	local dir = V3(0, 0, -1)
	if run == "across" then dir = V3(1, 0, 0)
	elseif run == "flee" then dir = V3(0, 0, 1)
	elseif W.kind == "side" or W.kind == "left" then dir = H.unit(H.flat(H.lead(H.O, d.pos + d.vel * W.press, d.vel, H.RUN) - H.O)) end
	c.dir, c.vel, c.pos = dir, dir * H.RUN, H.O - dir * H.RUN * W.press
	if run ~= "at" then W.look = run == "flee" and dir or nil end
	W.rule, W.go, W.stride = W.test.rule or "near", W.test.go or "hunt", 0
end

---------------------------------------------------------------- the test itself
local function rot(v, deg) return CFrame.Angles(0, rad(deg), 0) * v end
local function inBox(cf, size, list)
	local q = OverlapParams.new()
	q.FilterType, q.FilterDescendantsInstances = Enum.RaycastFilterType.Include, list
	return #workspace:GetPartBoundsInBox(cf, size, q) > 0
end
-- does this box touch the copy or the real one? "copy" | "you" | nil; the nearest to `from` first
function M.what(W, t, cf, size, from)
	local H, k = W.H, W.k
	M.you(W, t)
	local list = { { "you", H.C.rig, W.c.pos } }
	if k and k.alive then M.copy(W) table.insert(list, { "copy", W.fx.copy.rig, k.pos }) end
	table.sort(list, function(a, b) return (a[3] - from).Magnitude < (b[3] - from).Magnitude end)
	for _, q in list do if inBox(cf, size, { q[2] }) then return q[1] end end
end
function M.step(W, t, dt)
	local H, c, d, f, k = W.H, W.c, W.d, W.fx, W.k
	-- your steps leave dust, the copy's do not
	if c.vel.Magnitude > 20 then
		W.stride += dt
		if W.stride > .17 then W.stride = 0 W.foot = not W.foot f.feet.CFrame = CF(c.pos + c.vel.Unit:Cross(UP) * (W.foot and .5 or -.5) + V3(0, .15, 0)) f.step:Emit(1) end
	end
	if t < M.SPLIT then c.pos += c.vel * dt
	elseif not k then
		k = { pos = c.pos, vel = c.vel, alive = true }
		W.k, f.copy.rig.Parent, W.way = k, H.fx, rot(c.vel.Unit, -(W.test.cut or 55) * (W.test.side or 1))
		W.note(("split, the enemy is %.1f studs away"):format(H.flat(d.pos - c.pos).Magnitude))
	end
	if k then
		local b = t - M.SPLIT
		if k.alive then
			k.pos += k.vel * dt
			if H.flat(k.pos - d.pos).Magnitude < 2 and d.state ~= "jab" then M.burst(W, t, k.vel.Unit, false) W.note("the copy runs into them and falls apart")
			elseif b >= M.LIFE then M.burst(W, t, k.vel.Unit, false) W.note(("the copy falls apart by itself; the enemy is %.1f studs from you"):format(H.flat(d.pos - c.pos).Magnitude)) end
		end
		if not W.struck and not W.fist then
			local to = H.flat(d.pos - c.pos)
			local want = W.way
			if W.go == "hunt" and b > (W.test.out or .15) then want = H.unit(to) end
			local now = b < .02 and W.way or c.dir
			local a = math.atan2(now.X * want.Z - now.Z * want.X, now:Dot(want))
			c.dir = rot(now, -math.deg(math.clamp(a, -rad(560) * dt, rad(560) * dt)))
			if W.brake == nil then W.brake = k.vel:Dot(to) > 0 and .3 or .9 end -- only when they are in front of you: then you come out from behind the copy
			local speed = H.RUN * (W.brake + (1 - W.brake) * H.ss(.06, .16, b))			if W.go == "hunt" and b > .3 and to.Magnitude < 3.4 then speed = 0 end
			c.vel = c.dir * speed
			c.pos += c.vel * dt
			-- your answer: a normal punch once they have struck at the copy
			if W.go == "hunt" and (W.burst and t > W.burst + .02 or W.jab and t > W.jab + M.WIND + M.ACTIVE) and d.state ~= "hit" and to.Magnitude < 5 then W.fist, W.c0 = t, c.pos c.dir = H.unit(to) W.note(("your punch starts, %.1f studs from them"):format(to.Magnitude)) end
		elseif W.fist then
			c.vel = Vector3.zero
			if t - W.fist < .14 then c.pos += c.dir * math.max(0, H.flat(d.pos - c.pos).Magnitude - 3) / .14 * dt end
			if t - W.fist >= M.WIND and d.state ~= "hit" and not W.landedOn and t - W.fist < M.WIND + M.ACTIVE then
				local at = c.pos + c.dir * M.FIST.ahead + V3(0, 3, 0)
				if (W.touch(CFrame.lookAt(at, at + c.dir), Vector3.one * M.FIST.size)) then
					if d.guard and d.dir:Dot(-c.dir) > 0 then W.landedOn = true W.note("your punch lands on their guard") return end
					local left = W.jab and W.jab + (W.landed and M.STUCK or M.FREE) - t or 0
					d.state, d.at, d.p0, W.hit = "hit", t, d.pos, true
					d.pose = function() M.beaten(W) end
					W.damage(M.DAMAGE)
					W.note(("YOUR PUNCH LANDS, %.2f s %s they could block again"):format(math.abs(left), left > 0 and "before" or "after"))
				end
			end
		end
		if W.struck then c.vel = Vector3.zero c.pos = W.c0 + W.hitDir * 4 * H.out((t - W.struck) / .3, 2) end
	end
	M.enemy(W, t, dt)
	if d.state == "hit" then d.pos = d.p0 + c.dir * 4 * H.out((t - d.at) / .3, 2) end
end
-- the enemy: knows nothing of the move, picks a target by its rule
function M.enemy(W, t, dt)
	local H, c, d, f, k = W.H, W.c, W.d, W.fx, W.k
	if d.state == "hit" then return end
	local aim = c
	if k and k.alive then
		local a, b = H.flat(k.pos - d.pos), H.flat(c.pos - d.pos)
		local copy = a.Magnitude < b.Magnitude
		if W.rule == "ahead" then copy = d.dir:Dot(H.unit(a)) > d.dir:Dot(H.unit(b)) end
		if W.rule == "sharp" and t - M.SPLIT > M.NOTICE then copy = false end
		if t - M.SPLIT < M.REACT then copy = true end
		if copy then aim = k end
	elseif W.burst and t < W.burst + .25 then aim = nil end -- sees only straw for a moment
	local from = d.pos + V3(0, 3.4, 0)
	if W.test.stone then
		if not W.throw and t >= W.test.stone then W.throw = t d.pose = function() M.puncher(W, W.throw) end end
		if aim and not W.fly then d.dir = H.unit(H.flat(aim.pos - d.pos)) end
		if W.throw and not W.fly and t >= W.throw + M.WIND then
			local who = aim or c
			local to, T = H.lead(from, who.pos + V3(0, 3, 0), who.vel, M.STONE)
			W.fly, W.flyDir = { p = from, v = H.unit(to - from) * M.STONE }, H.unit(H.flat(to - from))
			d.dir = W.flyDir
			W.note(("throws at the %s, %.1f studs away, there in %.2f s"):format(who == c and "real one" or "copy", H.flat(who.pos - d.pos).Magnitude, T))
		end
		local s = W.fly
		if s and not s.done then
			s.p += s.v * dt
			local what = M.what(W, t, CFrame.lookAt(s.p, s.p + s.v), V3(1.5, 1.5, s.v.Magnitude * dt + .8), s.p)
			if what then s.done = t M.blow(W, t, what, W.flyDir, "the stone") end
		end
		return
	end
	if W.jab then
		local b = t - W.jab
		if b < M.WIND and aim and b < .1 then d.dir = H.turn(d.dir, H.unit(H.flat(aim.pos + aim.vel * (M.WIND - b) - d.pos)), .2) end
		if b >= M.WIND and b < M.WIND + M.ACTIVE and not W.landed then
			local at = d.pos + d.dir * M.FIST.ahead + V3(0, 3, 0)
			local what = M.what(W, t, CFrame.lookAt(at, at + d.dir), Vector3.one * M.FIST.size, d.pos)
			if what then W.landed = true M.blow(W, t, what, d.dir, "the punch") end
		elseif b >= (W.landed and M.STUCK or M.FREE) then
			if not W.landed then W.note("their punch hits nothing") end
			W.jab, W.landed, d.pose, d.state, d.vel = nil, nil, nil, "free", Vector3.zero
		end
		return
	end
	if t < 0 or not aim then if t >= 0 and d.vel.Magnitude < 1 then d.vel = Vector3.zero end return end
	local to = H.flat(aim.pos - d.pos)
	if W.rule == "block" then if to.Magnitude < 12 and not d.guard then d.guard = true W.note("they block") end d.dir = H.turn(d.dir, H.unit(to), 1 - math.exp(-14 * dt)) return end
	if W.kind == "rush" or W.chasing then d.vel = H.unit(to) * H.RUN W.chasing = true end
	if W.kind == "still" or W.kind == "rush" then d.dir = H.turn(d.dir, H.unit(to), 1 - math.exp(-14 * dt)) end
	if math.min(to.Magnitude, H.flat(aim.pos + aim.vel * M.WIND - d.pos).Magnitude) < 3.6 and not W.fist then -- strikes when the runner will be in reach of the fist
		W.jab, d.state, d.dir, d.vel = t, "jab", H.unit(H.flat(aim.pos + aim.vel * M.WIND - d.pos)), Vector3.zero
		d.pose = function() M.puncher(W, W.jab) end
		W.note(("they strike at the %s"):format(aim == c and "real one" or "copy"))
	end
end
function M.blow(W, t, what, dir, with)
	local c = W.c
	if what == "copy" then M.burst(W, t, dir, true) W.note(("%s HITS THE COPY, you are %.1f studs away"):format(with, W.H.flat(c.pos - W.d.pos).Magnitude))
	else W.struck, W.c0, W.hitDir = t, c.pos, dir W.note(with .. " HITS THE REAL ONE") end
end
function M.burst(W, t, dir, hit)
	local H, f, k = W.H, W.fx, W.k
	k.alive = false
	M.copy(W)
	W.burst = t
	local r = Random.new(11)
	local base = hit and dir * 11 + k.vel * .12 or k.vel * .42
	f.at, f.fly = {}, {}
	for n, p in f.man do
		local cf = f.copy.rig[n].CFrame
		f.at[n] = cf
		local out = H.unit(H.flat(cf.Position - k.pos) + V3(r:NextNumber(-.4, .4), 0, r:NextNumber(-.4, .4)))
		f.fly[n] = { v = base * r:NextNumber(.6, 1.3) + out * r:NextNumber(5, 11) * (hit and 1 or .5) + V3(0, r:NextNumber(12, 22) * (hit and 1 or .35) + (n == "Head" and hit and 8 or 0), 0), axis = r:NextUnitVector(), spin = r:NextNumber(4, 9) * (hit and 1 or .5) }
	end
	for i in f.bits do
		f.fly[i] = { p = k.pos + V3(r:NextNumber(-.8, .8), r:NextNumber(2, 4.6), r:NextNumber(-.5, .5)), v = base * r:NextNumber(.4, 1.5) + H.flat(r:NextUnitVector()) * (hit and 15 or 6) + V3(0, r:NextNumber(14, 30) * (hit and 1 or .4), 0), axis = r:NextUnitVector(), spin = r:NextNumber(5, 12) }
	end
	f.floorAt = k.pos + base * .3
	f.copy.rig.Parent = nil
	f.body.CFrame = CF(k.pos + V3(0, 3, 0))
	f.puff:Emit(hit and 5 or 3) f.chaff:Emit(hit and 10 or 5)
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		cut = k({ free = true, torso = { 44, 0, 0 }, head = { -20 }, ra = { -30, 52 }, la = { 46, 40 }, rl = { 74, 16 }, ll = { -30, 30 } }),
		pcock = k({ free = true, torso = { 6, -36, 0 }, head = { 4, 28 }, ra = { -30, 40 }, la = { 70, 10 }, rl = { -20, 8 }, ll = { 28, 8 } }),
		punch = k({ free = true, torso = { 26, 42, 0 }, head = { 4, -30 }, rl = { 48, 6 }, ll = { -48, 8 }, ra = { 94, -4 }, la = { -34, 28 } }),
		over = k({ free = true, torso = { 44, 50, 0 }, head = { -14, -30 }, rl = { 60, 8 }, ll = { -40, 12 }, ra = { 60, 10 }, la = { -20, 50 } }), -- the fist went through straw
		hurt = k({ free = true, torso = { -20, 26, 10 }, head = { -26, 24 }, ra = { 50, 60 }, la = { -10, 60 }, rl = { 30, 12 }, ll = { -40, 14 } }),
	}
	return K
end
local function strike(H, W, from, t, over)
	local k = keys(H)
	local b = t - from
	local list = { { 0, H.clip("combatidle", W.press + from, true) }, { .09, k.pcock, "out" }, { M.WIND, k.punch, "in" } }
	if over then table.insert(list, { .32, k.over, "out" }) table.insert(list, { .62, k.over }) else table.insert(list, { .36, k.punch }) end
	local free = over and M.STUCK or M.FREE
	table.insert(list, { free, H.clip("combatidle", W.t, true), "io" })
	return H.keys(list, b), math.min(1, b / .08) * (1 - H.ss(free - .12, free, b))
end
function M.puncher(W, from)
	local d = W.d
	local T, stand = strike(W.H, W, from, W.t - W.press, W.burst and not W.test.stone)
	W.H.pose(d.fig, T, d.pos, d.dir, stand)
end
function M.beaten(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local b = W.t - W.press - d.at
	H.pose(d.fig, H.keys({ { 0, k.over }, { .06, k.hurt, "out" }, { .22, k.hurt }, { .5, H.clip("combatidle", W.t, true), "io" } }, b), d.pos, H.turn(d.dir, -W.c.dir, math.min(1, b / .1)), 1 - H.ss(.38, .5, b))
end
function M.copy(W)
	local H, k = W.H, W.k
	H.pose(W.fx.copy, H.clip("sprint", W.t, true), k.pos, k.vel, 0)
end
function M.you(W, t)
	local H, c, k = W.H, W.c, keys(W.H)
	if W.struck then
		local b = t - W.struck
		H.pose(c.fig, H.keys({ { 0, H.clip("sprint", W.t, true) }, { .06, k.hurt, "out" }, { .24, k.hurt }, { .5, H.clip("combatidle", W.t, true), "io" } }, b), c.pos, -W.hitDir, 1 - H.ss(.38, .5, b)) return
	end
	if W.fist then local T, stand = strike(H, W, W.fist, t) H.pose(c.fig, T, c.pos, c.dir, stand) return end
	if c.vel.Magnitude < 1 then H.pose(c.fig, H.clip("combatidle", W.t, true), c.pos, c.dir, 0) return end
	local b = t - M.SPLIT
	local w = H.ss(-.05, .01, b) * (1 - H.ss(.08, .22, b))
	local lean = -(W.test.side or 1) * 20 * w
	H.pose(c.fig, H.mix(H.clip("sprint", W.t, true), k.cut, w), c.pos, c.dir, w, CFrame.Angles(0, 0, rad(lean)))
end
function M.draw(W, t)
	local H, d, f, k = W.H, W.d, W.fx, W.k
	M.you(W, t)
	if k and k.alive then M.copy(W) end
	local s = W.fly
	if f.stone then
		local p, mid = f.stone[1], f.stone[2]
		if s and not s.done then p.CFrame = CFrame.lookAt(s.p, s.p + s.v) * CFrame.Angles(0, t * 40, 0) * CF(mid)
		elseif s then local b = t - s.done p.CFrame = H.thrown(s.p, s.v * -.12 + V3(3, 10, 0), UP, 9, b, H.O.Y, .16) * CF(mid)
		elseif W.throw then M.puncher(W, W.throw) p.CFrame = CF(H.hand(d.fig)) * CF(mid) end
	end
	if not W.burst then return end
	local x = t - W.burst
	local floor = H.O.Y
	local sink = H.ss(1.25, 1.8, x) * 1.6
	-- first the straw man in the same pose, then everything flies
	for n, p in f.man do
		if x < M.STOP then
			local j = V3(math.noise(W.t * 90, 3), 0, math.noise(W.t * 90, 8)) * .22
			p.p.CFrame = (f.at[n] + j) * CF(p.mid)
		elseif n == "Head" then
			local q = f.fly[n]
			p.p.CFrame = H.thrown(f.at[n].Position, q.v, q.axis, q.spin, x - M.STOP, floor, .55) * f.at[n].Rotation * CF(p.mid) - V3(0, sink, 0)
		else p.p.CFrame = GONE end
	end
	local a = x - M.STOP
	for n, p in f.open do
		if a < 0 then p.p.CFrame = GONE
		else
			local q = f.fly[n]
			local g = .62 + .5 * H.out(a / .22, 2)
			p.p.Size = p.size * V3(g, 1 - .1 * g, g)
			p.p.CFrame = H.thrown(f.at[n].Position, q.v, q.axis, q.spin, a, floor, .35) * f.at[n].Rotation * CF(p.mid * V3(g, 1, g)) - V3(0, sink, 0)
		end
	end
	for i, p in f.bits do
		local q = f.fly[i]
		p.p.CFrame = a < 0 and GONE or H.thrown(q.p, q.v, q.axis, q.spin, a, floor, .12) * CF(p.mid) - V3(0, sink, 0)
	end
	local g = .55 + .55 * H.out((a - .15) / .5, 2)
	f.floor.p.Size = f.floor.size * V3(g, 1, g)
	f.floor.p.CFrame = a < .15 and GONE or CF(f.floorAt + V3(0, .02 - sink * .3, 0)) * CF(f.floor.mid * V3(g, 1, g))
end
function M.shake(W, t)
	if W.struck then return .3 * math.max(0, 1 - (t - W.struck) / .2) ^ 2 end
	if W.hit then return .16 * math.max(0, 1 - (t - W.d.at) / .16) ^ 2 end
	return W.burst and .12 * math.max(0, 1 - (t - W.burst) / .16) ^ 2 or 0
end
return M
