-- 11 Mire (B). Down on one knee, the palm on the ground, and at 0.30 s a surge of mud shoots forward: 8 wide, 37 studs at 110/s. The strip stays 3 s. Who is in it cannot sprint: 12 studs/s instead of 41; the surge itself does 4 damage. A block does not help, it is about the feet.
-- Beaten by jumping (over the front, or out of it to the side), by a dash (half as long in the mud, still enough sideways), and before that by stopping or turning in the wind-up. The caster is stuck until 0.66 s and is not slowed by their own mud.
-- Test: test.after = "run" (keeps going, or walks away from the caster) | "jump" | "dash", from 0.25 s after it is caught; test.follow = the caster runs after it once free
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "mire", TELL = 0, LOCK = .22, GO = .30, SPEED = 110, LONG = 37, HALF = 3.6, STAY = 3, DAMAGE = 4, SLOW = 12, LEAP = 38, LEAPOUT = 28, DASHLONG = 14, THINK = .25, SHED = .25, FREE = .66, SINK = .55 }
local A = "rbxasset://n2r/pvp/mire/"
local PIC, DROP = A .. "mud3.png", "rbxasset://n2r/pvp/water_lash/drop.png"
local WET = Color3.fromRGB(56, 44, 34)
M.Pictures = { PIC, DROP }
M.AGE = .5 -- see SmokeStep: only for filming in the editor
local GONE, SEG = CF(0, -5000, 0), 38 / 6

function M.start(W)
	local H, f = W.H, { strip = {}, wave = {}, boot = {} }
	W.fx = f
	local function piece(n, shadow) local p, mid = H.mesh("mire", n, M.about[n], Enum.Material.SmoothPlastic, Color3.new(1, 1, 1)) p.TextureID, p.CastShadow, p.Reflectance = PIC, shadow or false, .05 return { p = p, mid = CF(mid), size = p.Size } end
	for i = 0, 5 do f.strip[i + 1] = piece("strip" .. i) end
	f.wave = { piece("wave0", true), piece("wave1", true) }
	f.ring = piece("ring")
	f.boot = { ["Right Leg"] = piece("boot"), ["Left Leg"] = piece("boot") }
	f.front, f.feet, f.palm = H.host(GONE, V3(6, .6, 1)), H.host(GONE, V3(1.6, .3, 1.6)), H.host(GONE, V3(1, .2, 1))
	local function drops(host, o)
		local e = H.chips(host, { life = o.life, speed = o.speed, size = 1, color = WET, spread = o.spread })
		e.Texture, e.Squash = DROP, NumberSequence.new(0)
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, o.size, o.size * .45), NumberSequenceKeypoint.new(1, o.size * .6, o.size * .2) })
		e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(.8 * M.AGE, 0), NumberSequenceKeypoint.new(M.AGE, 1), NumberSequenceKeypoint.new(1, 1) })
		e.Drag, e.Acceleration, e.Rate = .3, V3(0, -85, 0), o.rate or 0
		return e
	end
	f.dFront = drops(f.front, { life = { .4, .65 }, speed = { 12, 26 }, size = .34, spread = Vector2.new(34, 34), rate = 70 })
	f.dFeet = drops(f.feet, { life = { .35, .6 }, speed = { 8, 18 }, size = .3, spread = Vector2.new(50, 50) })
	f.dPalm = drops(f.palm, { life = { .3, .5 }, speed = { 8, 16 }, size = .4, spread = Vector2.new(62, 62) })
	if W.test.guard then W.d.guard = true end
end

---------------------------------------------------------------- the strip
local function front(t) return math.clamp((t - M.GO) * M.SPEED, 0, M.LONG) end
local function there(W, t) return W.at0 and t > M.GO and t < M.GO + M.LONG / M.SPEED + M.STAY end
-- are the feet in it? real parts of the dummy, in two boxes: the narrow start and the full width
local function inMud(W, t)
	if not there(W, t) then return false end
	local s = front(t)
	local cf = CFrame.lookAt(W.at0, W.at0 + W.dir)
	local a = math.min(s, 5)
	if (W.touch(cf * CF(0, .45, -a / 2), V3(4, .9, a))) then return true end
	return s > 5 and (W.touch(cf * CF(0, .45, -(5 + s) / 2), V3(M.HALF * 2, .9, s - 5))) or false
end
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	if t < M.GO then
		c.pos += c.vel * (1 - .8 * H.ss(.14, M.GO, t)) * dt -- brakes on the way down
		if t >= 0 and t < M.LOCK then
			local at = H.lead(c.pos, d.pos + H.flat(d.vel) * (M.GO - t), H.flat(d.vel), M.SPEED)
			c.dir = H.turn(c.dir, H.unit(H.flat(at - c.pos)), 1 - math.exp(-24 * dt))
		end
	elseif not W.at0 then
		c.vel, W.dir = Vector3.zero, c.dir
		W.at0 = c.pos + c.dir * 1.7
		f.palm.CFrame = CF(W.at0 + V3(0, .1, 0)) f.dPalm:Emit(7)
		W.note(("palm down, dummy %.1f studs away"):format(H.flat(d.pos - c.pos).Magnitude))
	end
	local s = front(t)
	f.dFront.Enabled = t > M.GO and s < M.LONG - 3
	if W.at0 and not W.caught and not W.missed then
		if inMud(W, t) then M.catch(W, t, s)
		elseif t > M.GO + M.LONG / M.SPEED + .5 then W.missed = true W.note(("MISS, dummy %.1f studs from the palm"):format(H.flat(d.pos - W.at0).Magnitude)) end
	end
	if W.caught then M.wade(W, t, dt) end
	-- the caster runs after the enemy
	if W.test.follow and t >= M.FREE and W.caught and not W.reached then
		local to = H.flat(d.pos - c.pos)
		if to.Magnitude < 4.5 then W.reached = t c.vel = Vector3.zero W.note(("the caster has caught up, %.2f s after the hit"):format(t - W.caught))
		else c.vel = to.Unit * H.RUN c.pos += c.vel * dt c.dir = H.turn(c.dir, to.Unit, 1 - math.exp(-20 * dt)) end
	end
end
function M.catch(W, t, s)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	W.caught, W.inside = t, true
	W.hit = true
	local how = H.flat(d.pos - W.at0):Dot(W.dir)
	local surge = s < M.LONG and s - how < 6
	d.state, d.y, d.vy = "mire", 0, nil
	d.face = d.vel.Magnitude > 1 and d.vel.Unit or d.dir
	d.want = d.vel.Magnitude > 1 and d.vel.Unit or nil
	d.speed = d.vel.Magnitude
	d.pose = function() M.dummy(W) end
	if surge and not d.guard then W.damage(M.DAMAGE) end
	W.slap = surge
	f.feet.CFrame = CFrame.lookAt(d.pos + V3(0, .4, 0), d.pos + V3(0, .4, 0) + W.dir) * CFrame.Angles(rad(-25), 0, 0) f.dFeet:Emit(surge and 10 or 6)
	W.note(("%s %.1f studs from the palm%s"):format(surge and "HIT by the surge" or "steps into the mud", how, d.guard and ", the block does not help" or ""))
end
-- the dummy in the mud, and how it gets out
function M.wade(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	local a, plan = t - W.caught, W.test.after or "run"
	local side = W.dir:Cross(Vector3.yAxis)
	if a >= M.THINK and not W.does then
		W.does = true
		local off = H.flat(d.pos - W.at0):Dot(side)
		local out = d.want and math.abs(d.want:Dot(side)) > .5 and d.want or side * (off >= 0 and 1 or -1)
		if W.test.guard then d.guard = false end
		if plan == "jump" then d.want, W.vy, W.air = out, M.LEAP, true f.dFeet:Emit(6) W.note("jumps for the side")
		elseif plan == "dash" then d.want, W.rush = out, 0 f.dFeet:Emit(6) W.note("dashes for the side")
		elseif not d.want then d.want = H.unit(H.flat(d.pos - c.pos)) end
	end
	local goal
	if W.air then goal = M.LEAPOUT d.speed = goal
	elseif W.rush then goal = H.DASH d.speed = goal W.rush += goal * dt if W.rush >= (W.inside and M.DASHLONG or M.DASHLONG) then W.rush = nil end
	else goal = d.want and (W.inside and M.SLOW or (t - (W.out or t) < M.SHED and M.SLOW + 10 or H.RUN)) or 0 end
	d.speed += (goal - d.speed) * (1 - math.exp(-(goal < d.speed and 22 or 12) * dt))
	if d.want then d.pos += d.want * d.speed * dt d.face = H.turn(d.face, d.want, 1 - math.exp(-14 * dt)) end
	if W.air then
		W.vy -= 196.2 * dt
		d.y += W.vy * dt
		if d.y <= 0 then d.y, W.air = 0, false end
	end
	W.phase = (W.phase or 0) + d.speed * dt / 7
	local now = not W.air and inMud(W, t) or false
	if now then W.last = t end
	if W.inside and not now and not W.air and t - (W.last or t) < .05 then now = true end -- both feet off the ground for a moment is not out
	if now and not W.inside then W.inside, W.out = true, nil W.note("back in the mud")
	elseif W.inside and not now and not W.air then
		W.inside, W.out = false, t
		if there(W, t) then W.note(("OUT of the mud, %.2f s after the hit"):format(a)) else W.note(("the mud is gone, was held %.2f s"):format(a)) end
	end
	-- every step throws a little mud
	local n = math.floor(W.phase * 2)
	if W.inside and n ~= W.lastStep then W.lastStep = n f.feet.CFrame = CF(d.pos + V3(0, .4, 0)) f.dFeet:Emit(3) end
end

---------------------------------------------------------------- poses
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		raise = k({ free = true, torso = { -10, -26, 0 }, head = { 8, 14 }, ra = { 166, 14 }, la = { 46, 46 }, rl = { 44, 8 }, ll = { -28, 8 } }),
		slam = k({ torso = { 58, 8, 0 }, head = { -30 }, rl = { 128, 14 }, ll = { -4, 12 }, ra = { 62, -4 }, la = { -40, 52 } }),
		hold = k({ torso = { 55, 4, 0 }, head = { -34 }, rl = { 124, 14 }, ll = { -4, 12 }, ra = { 58, -4 }, la = { -26, 44 } }),
		-- the enemy
		trip = k({ free = true, torso = { 44, 0, 0 }, head = { 10 }, rl = { 34, 12 }, ll = { -34, 14 }, ra = { 70, 60 }, la = { 58, 72 } }),
		knock = k({ free = true, torso = { 34, 0, 6 }, head = { 40 }, rl = { 20, 16 }, ll = { -26, 18 }, ra = { 40, 62 }, la = { 34, 70 } }),
		stuck = k({ free = true, torso = { 20, 0, 0 }, head = { 48 }, rl = { 14, 14 }, ll = { -18, 14 }, ra = { 26, 40 }, la = { 22, 46 } }),
		wadeR = k({ free = true, torso = { 26, 12, -5 }, head = { 14 }, rl = { 72, 10 }, ll = { -30, 10 }, ra = { -34, 34 }, la = { 66, 30 } }),
		wadeL = k({ free = true, torso = { 26, -12, 5 }, head = { 14 }, rl = { -30, 10 }, ll = { 72, 10 }, ra = { 66, 30 }, la = { -34, 34 } }),
		leap = k({ free = true, torso = { 24, 0, 0 }, head = { 10 }, rl = { 72, 10 }, ll = { -34, 14 }, ra = { 104, 34 }, la = { 60, 60 } }),
		rush = k({ free = true, torso = { 46, 0, 0 }, head = { 14 }, rl = { 60, 8 }, ll = { -58, 8 }, ra = { -50, 24 }, la = { -44, 26 } }),
	}
	return K
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local a = W.t - W.press - W.caught
	local wade = H.mix(k.wadeR, k.wadeL, .5 - .5 * math.cos((W.phase or 0) * math.pi * 2))
	local T, stand = nil, 1
	if W.air then T, stand = k.leap, 0
	elseif W.rush then T = k.rush
	elseif not W.inside and W.out then
		local x = H.ss(0, M.SHED, W.t - W.press - W.out)
		T, stand = H.mix(wade, d.speed > 1 and H.clip("sprint", W.t, true) or H.clip("combatidle", W.t, true), x), 1 - x
	else T = d.speed > 2 and wade or k.stuck end
	if a < .34 then
		local first = d.guard and H.guard or H.clip(d.speed > 14 and "sprint" or "combatidle", W.press + W.caught, true)
		local jolt = d.guard and H.guard or d.want and k.trip or k.knock
		T = H.keys({ { 0, first }, { .07, jolt, "out" }, { .16, jolt }, { .34, T, "io" } }, a)
	end
	local sink = W.inside and -.12 * H.ss(0, .1, a) or 0
	H.pose(d.fig, T, d.pos + V3(0, (d.y or 0) + sink, 0), d.face, stand)
end
function M.draw(W, t)
	local H, c, d, f, k = W.H, W.c, W.d, W.fx, keys(W.H)
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, W.poseCasterFree(W.t), c.pos, c.dir, 0)
	else
		local after = c.vel.Magnitude > 1 and t > M.FREE and H.clip("sprint", W.t, true) or idle
		local T = H.keys({ { 0, W.poseCasterFree(math.min(W.t, W.press + .05)) }, { .15, k.raise, "out" }, { M.GO, k.slam, "in" }, { .46, k.hold, "out" }, { M.FREE, idle, "io" } }, t)
		if t > M.FREE then T = H.mix(idle, after, H.ss(0, .12, t - M.FREE)) end
		H.pose(c.fig, T, c.pos, c.dir, math.min(1, t / .08) * (1 - H.ss(M.FREE - .12, M.FREE, t)))
	end
	local s, x = front(t), t - M.GO
	local cf = W.at0 and CFrame.lookAt(W.at0, W.at0 + W.dir)
	-- the front
	local over = x - M.LONG / M.SPEED
	for i, p in f.wave do
		local on = cf and over < .2 and (math.floor(x / .045) % 2 + 1 == i)
		if not on then p.p.CFrame = GONE
		else
			local wide = .3 + .7 * H.ss(0, 6, s)
			local high = (.35 + .65 * H.out(x / .06, 2)) * (1 - .45 * H.ss(24, M.LONG, s)) * (1 - H.ss(0, .2, over)) + .02
			local long = .45 + .55 * H.ss(0, 9, s)
			p.p.Size = p.size * V3(wide, high, long)
			p.p.CFrame = cf * CF(0, 0, -s + 1.2) * CF(p.mid.Position * V3(wide, high, long)) + V3(0, -.3 * H.ss(0, .2, over), 0)
		end
	end
	if cf then f.front.CFrame = cf * CF(0, 1.2, -s) * CFrame.Angles(rad(-42), 0, 0) end
	-- the strip: every piece swells up behind the front, settles, and in the end sinks between the stones
	local stay = M.GO + M.LONG / M.SPEED + M.STAY
	for i, p in f.strip do
		local a = cf and x - ((i - 1) * SEG + SEG * .7) / M.SPEED or -1
		local z = (t - stay - (i - 1) * .03) / M.SINK
		if a < 0 or z > 1 then p.p.CFrame = GONE
		else
			local high = (.5 + .5 * H.out(a / .05, 2)) * (1 + .7 * math.exp(-a * 9) * math.cos(a * 16)) * (1 - .85 * H.ss(0, 1, z))
			p.p.Size = p.size * V3(1, high, 1)
			p.p.CFrame = cf * CF(p.mid.Position * V3(1, high, 1)) - V3(0, .06 * H.ss(.5, 1, z), 0)
			p.p.Transparency = math.max(.02, H.ss(.25, 1, z)) -- at 0 Studio ignores the soft edge in the picture
		end
	end
	-- mud round the feet and on the legs
	local wet = W.caught and t >= W.caught
	if wet and W.inside and not W.air then
		local a = t - W.caught
		local q = .55 + .45 * H.out(a / .08, 2)
		local high = q * (.75 + 1.1 * math.exp(-a * 9) + .22 * math.sin((W.phase or 0) * math.pi * 4))
		f.ring.p.Size = f.ring.size * V3(q, high, q)
		f.ring.p.CFrame = CF(d.pos.X, H.O.Y + .12, d.pos.Z) * CFrame.lookAt(Vector3.zero, d.face) * CF(f.ring.mid.Position * V3(q, high, q))
	else f.ring.p.CFrame = GONE end
	local gone = W.out and H.ss(.7, 1.3, t - W.out) or 0
	for n, p in f.boot do
		if wet and gone < 1 then
			local q = 1 - .12 * gone
			p.p.Size = p.size * V3(q, 1 - .6 * gone, q)
			p.p.CFrame = d.fig.rig[n].CFrame * CF(0, -1, 0) * CF(p.mid.Position * V3(q, 1 - .6 * gone, q))
		else p.p.CFrame = GONE end
	end
end
function M.shake(W, t)
	local k = t > M.GO and .16 * math.max(0, 1 - (t - M.GO) / .3) or 0
	return W.caught and math.max(k, .16 * math.max(0, 1 - (t - W.caught) / .18)) or k
end
return M