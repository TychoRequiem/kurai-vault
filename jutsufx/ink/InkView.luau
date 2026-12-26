-- KuraiInkJutsu 2026-12-23: what every player sees of the basic elemental jutsu. Client only; the server says what, where and when.
-- The pictures and shapes come from the Blender scenes in vfx-models/elemental-3d; the timings are those scenes' timings.
local FX = require(script.Parent:WaitForChild("InkFX"))
local View = {}
local ss, out, C, V3 = FX.ss, FX.out, Color3.fromRGB, Vector3.new
local rng = Random.new()
local function r(a, b) return rng:NextNumber(a, b) end
local TAU, AWAY = math.pi * 2, CFrame.new(0, -5000, 0)

-- the dust and crumbs that go with each kind of ground; the stones themselves wear the ground's own material (FX.ground, FX.skin)
local C3 = ColorSequence.new
local STONE = {
	earth = { Dust = C(238, 214, 178), Crumb = C3(C(112, 88, 68), C(78, 60, 48)) },
	sand = { Dust = C(248, 224, 180), Crumb = C3(C(178, 146, 102), C(130, 104, 72)) },
	grey = { Dust = C(216, 212, 206), Crumb = C3(C(120, 118, 115), C(84, 82, 80)) },
}
----------------------------------------------------------------- shared moves of the rings
local function crown(cf, s, rx, rz, h, time, delay, grow, clear, color, glow)
	return FX.shell("crown", { cf = cf, time = time, delay = delay, color = color, glow = glow, at = function(q)
		local g = out(q, 2.2)
		return V3(rx * s * (1 + grow * g), h * s * (0.85 + 0.15 * g), rz * s * (1 + grow * 1.7 * g)), nil, 1 - (1 - clear) * (1 - ss(0.48, 0.78, q))
	end })
end

-- a blade of wind round the ring: y0..y1 climb, from = where on the ring it starts, turns = how far round it runs
local function ribbon(cf, s, rx, rz, y0, y1, h, time, delay, from, turns, grow, tilt)
	local base = cf * (tilt or CFrame.identity)
	FX.ribbon({ time = time, delay = delay, width = h * s, path = function(x, q)
		local a, g = (from + turns * x) * TAU, out(q, 2.3)
		return base * V3(math.cos(a) * rx * s * (1 + grow * g), (y0 + (y1 - y0) * x) * s, math.sin(a) * rz * s * (1 + grow * 1.8 * g))
	end })
end
-- stones that are thrown up, fall and lie still for a moment
local BITS = { "chip0", "chip1", "chip3", "rubble0", "rubble3" }
local function bits(cf, spread, rock, n, side, up, size, delay)
	for k = 1, n do
		local a = (k + r(-0.5, 0.5)) / n * TAU
		local d = cf:VectorToWorldSpace(V3(math.cos(a), 0, math.sin(a)))
		local p = FX.stone(BITS[rng:NextInteger(1, #BITS)])
		p.Size *= r(size[1], size[2]) * 0.7
		FX.skin(p, rock)
		local at = cf * V3(math.cos(a) * spread.X, r(0.3, 0.8), math.sin(a) * spread.Z)
		local ground = FX.ground(at).Y + p.Size.Y * 0.3
		local v, turn, axis = d * r(side[1], side[2]) + V3(0, r(up[1], up[2]), 0), r(4, 13), rng:NextUnitVector()
		local bounced, angle, pos, full = 0, r(0, 6), at, p.Size
		p.CFrame = AWAY
		FX.run(r(1.1, 1.6), (delay or 0) + r(0, 0.25), function(q, _, dt)
			v -= V3(0, 44 * dt, 0)
			pos += v * dt
			angle += turn * dt
			if pos.Y < ground and v.Y < 0 then
				pos = V3(pos.X, ground, pos.Z)
				bounced += 1
				v = V3(v.X * 0.5, bounced < 3 and -v.Y * 0.3 or 0, v.Z * 0.5)
				turn *= 0.45
				if bounced >= 3 then v, turn = Vector3.zero, 0 end
			end
			if q > 0.78 then p.Size = full * math.max(0.02, 1 - ss(0.78, 1, q)) end
			p.CFrame = CFrame.new(pos) * CFrame.fromAxisAngle(axis, angle)
		end, function() p:Destroy() end)
	end
end

local function later(t, fn) if t <= 0 then fn() else task.delay(t, fn) end end

----------------------------------------------------------------- EARTH: the wall
local walls, spare = {}, {}

local function takeWall()
	local w = table.remove(spare)
	if w then return w end
	w = { Stones = {}, Foot = {}, Trail = {}, All = {} }
	for _, src in FX.Parts.Wall:GetChildren() do
		local p = src:Clone()
		local it = { Part = p, Base = p.Size, Mid = p:GetAttribute("Mid"), T0 = p:GetAttribute("T0"), Dur = p:GetAttribute("Dur"), H = p:GetAttribute("H"),
			Tip = CFrame.Angles(r(-0.09, 0.09), 0, r(-0.07, 0.07)), Phase = r(0, 6) }
		if it.T0 then
			table.insert(w.Stones, it)
		elseif p.Name:find("^Foot") then
			it.T0 = 0.10 + 0.03 * math.abs(it.Mid.X)
			table.insert(w.Foot, it)
		else
			it.T0 = tonumber(p.Name:sub(6)) * 0.095
			table.insert(w.Trail, it)
		end
		table.insert(w.All, it)
		p.Parent = FX.Home
	end
	w.Cracks = FX.Parts.Cracks:Clone()
	w.Cracks.Parent = FX.Home
	return w
end

local function putAway(w)
	for _, it in w.All do it.Part.CFrame = AWAY end
	w.Cracks.CFrame = AWAY
	if #spare < 2 then
		table.insert(spare, w)
	else
		for _, it in w.All do it.Part:Destroy() end
		w.Cracks:Destroy()
	end
end

local function place(w, it, lift)
	local s = w.S
	it.Part.CFrame = w.CF * CFrame.new(it.Mid.X * s, it.Mid.Y * s + lift, it.Mid.Z * s)
end

local BOX = Enum.ParticleEmitterShape.Box
local function wallDust(w, tint)
	local s = w.S
	local ring = FX.host(w.CF * CFrame.new(0, 0.9 * s, 0), V3(14.4, 0.4, 6) * s, 7)
	local face = FX.host(w.CF * CFrame.new(0, 3.6 * s, 0), V3(13, 5.4, 5) * s, 7)
	local up = V3(0, 3, 0)
	return {
		A = FX.dust(ring, "puffA", { life = { 0.7, 1.1 }, speed = { 7, 17 }, size = { 2.6 * s, 4.8 * s }, color = tint, pull = up }),
		B = FX.dust(ring, "puffB", { life = { 0.65, 1.05 }, speed = { 5, 14 }, size = { 2.4 * s, 4.4 * s }, color = tint, pull = up }),
		L = FX.dust(ring, "billow", { life = { 0.95, 1.3 }, speed = { 12, 18 }, size = { 4.6 * s, 6.4 * s }, color = tint, turn = 8, roll = 6, pull = up }),
		C1 = FX.dust(ring, "curlA", { life = { 0.65, 1.05 }, speed = { 5, 12 }, size = { 2.2 * s, 4.2 * s }, color = tint, turn = 60, roll = 70, drag = 3.4, z = 0.6, spread = Vector2.new(50, 35), pull = V3(0, 6, 0) }),
		C2 = FX.dust(face, "curlA", { life = { 0.6, 1.0 }, speed = { 4, 9 }, size = { 1.8 * s, 3.6 * s }, color = tint, turn = 60, roll = 80, drag = 3.4, z = 0.6, spread = Vector2.new(40, 40), shape = BOX, pull = up }),
		C3 = FX.dust(face, "curlA", { life = { 0.55, 0.95 }, speed = { 4, 11 }, size = { 2.0 * s, 3.8 * s }, color = tint, turn = 170, roll = 80, drag = 3.4, z = 0.6, spread = Vector2.new(40, 40), shape = BOX, pull = up }),
		F = FX.flecks(ring, { life = { 0.4, 1.0 }, speed = { 10, 27 }, size = 0.4 * s, color = w.Crumb, kind = "crumb" }),
	}
end

function View.rise(d)
	local w = takeWall()
	local pos, _, rock = FX.ground(d.at.Position)
	w.S = d.width / 14
	w.CF = CFrame.new(pos - V3(0, d.sink or 0, 0)) * d.at.Rotation * CFrame.Angles(0, math.pi, 0)
	w.gone = nil
	local s, cf = w.S, w.CF
	local tint = STONE[rock.Dust].Dust
	w.Rock, w.Tint, w.Crumb = rock, tint, STONE[rock.Dust].Crumb
	walls[d.id] = w
	for _, it in w.All do
		it.Part.Size = it.Base * s
		FX.skin(it.Part, rock)
		it.Part.CFrame = AWAY
	end
	local rise = d.wait                          -- the stone comes up; the hand hit the ground just before
	local slam = math.max(0, rise - 0.48)
	local E = wallDust(w, tint)
	-- the hand: dust round it, cracks and stones run to the place
	local handAt = FX.ground(d.from)
	local hand = FX.host(CFrame.new(handAt + V3(0, 0.4, 0)), V3(2, 0.3, 2), 3)
	local h1 = FX.dust(hand, "puffB", { life = { 0.4, 0.6 }, speed = { 4, 8 }, size = { 1.2, 2.2 }, color = tint, pull = V3(0, 3, 0) })
	local run = FX.host(cf * CFrame.new(0.4 * s, 0.4, 5.2 * s), V3(2.6, 0.3, 5.4) * s, 3)
	local r1 = FX.dust(run, "curlA", { life = { 0.45, 0.7 }, speed = { 2, 5 }, size = { 1.4 * s, 2.4 * s }, color = tint, turn = 50, z = 0.5, shape = BOX, pull = V3(0, 5, 0) })
	local r2 = FX.flecks(run, { life = { 0.3, 0.7 }, speed = { 6, 16 }, size = 0.3 * s, kind = "crumb", color = w.Crumb }) -- KuraiZonito 2026-12-25
	later(slam, function()
		h1:Emit(9)
		r1:Emit(8)
		r2:Emit(34)
	end)
	FX.shake(pos, 0.25, 0.25, slam)
	-- the ground breaks open
	local k = w.Cracks
	k.Size, k.CFrame = V3(28 * s, 0.05, 15.2 * s), cf * CFrame.new(0, 0.1, 0)
	k.Cold.Transparency = 1
	FX.run(1.9, slam, function(_, t)
		if w.gone then return end
		k.Cold.Transparency = 1 - 0.85 * ss(0.05, 0.3, t)
	end)
	-- every stone: a poke, the heavy shove, a small overshoot, rest
	local list, frames = {}, {}
	for i, it in w.Stones do list[i] = it.Part end
	FX.run(1.4, math.max(0, rise - 0.15), function(_, t)
		if w.gone then return end
		t -= 0.15
		for i, it in w.Stones do
			local x = (t - it.T0) / it.Dur
			local poke = 0.13 * out((t - (it.T0 - 0.13)) / 0.12, 2)
			local e = poke + (1 - poke) * (x > 0 and out(x, 2.7) or 0)
			if x > 0 and x < 1.45 then e += 0.02 * math.sin(math.clamp((x - 0.55) / 0.9, 0, 1) * math.pi) end
			local left = 1 - math.clamp(e, 0, 1)
			local j = 0.045 * left * s
			frames[i] = cf * CFrame.new(it.Mid.X * s + j * math.sin(t * 140 + it.Phase), -(it.H + 1.6) * s * (1 - e), it.Mid.Z * s + j * math.cos(t * 117 + it.Phase))
				* CFrame.identity:Lerp(it.Tip, left) * CFrame.new(0, it.Mid.Y * s, 0)
		end
		workspace:BulkMoveTo(list, frames, Enum.BulkMoveMode.FireCFrameChanged)
	end, function()
		if w.gone then return end
		for _, it in w.Stones do
			place(w, it, 0)
		end
	end)
	local function settle(it)
		return function()
			if not w.gone then place(w, it, 0) end
		end
	end
	for _, it in w.Foot do
		FX.run(0.36, rise + it.T0, function(q)
			if w.gone then return end
			place(w, it, -1.5 * s * (1 - out(q, 2.4)))
		end, settle(it))
	end
	for _, it in w.Trail do
		FX.run(0.62, slam + 0.02 + it.T0, function(q)
			if w.gone then return end
			local u = math.clamp(q / 0.62, 0, 1)
			place(w, it, (-0.9 * (1 - u) ^ 1.5 + 2.6 * u * (1 - u)) * s)
		end, settle(it))
	end
	-- the ground bursts along the wall
	later(rise - 0.04, function()
		if w.gone then return end
		E.A:Emit(7) E.B:Emit(6) E.F:Emit(80) E.C1:Emit(5)
		task.wait(0.12)
		E.L:Emit(5) E.C1:Emit(6) E.C2:Emit(2) E.A:Emit(4)
		task.wait(0.14)
		E.C1:Emit(5) E.C2:Emit(3) E.C3:Emit(2) E.B:Emit(4)
		task.wait(0.16)
		E.C1:Emit(4) E.C2:Emit(2) E.C3:Emit(2)
	end)
	bits(cf, V3(6.6, 0, 2.6) * s, rock, 20, { 4, 13 }, { 12, 24 }, { 0.14 * s, 0.5 * s }, rise - 0.02)
	crown(cf, s, 7.5, 3.0, 4.6, 0.32, rise + 0.03, 0.30, 0.08, tint)
	crown(cf, s, 8.0, 3.4, 2.2, 0.36, rise + 0.10, 0.55, 0.15, tint)
	ribbon(cf, s, 7.9, 3.3, 0.8, 7.4, 0.42, 0.8, rise + 0.12, 0.05, 0.95, 0.22, CFrame.Angles(0.05, 0, 0.05))
	ribbon(cf, s, 8.6, 4.4, 0.3, 1.4, 0.3, 0.8, rise + 0.08, 0.55, 0.8, 0.4)
	FX.shake(pos, 0.6, 0.55, rise)
	later(slam, function() FX.sound(handAt, "earthHit", 0.5, 1) end)
	later(rise - 0.05, function() FX.sound(pos, "earthUp", 0.8, 1) end)
	-- never left behind, even if the word that it fell got lost
	task.delay(d.time + rise + 1.5, function() if walls[d.id] == w then View.fall({ id = d.id }) end end)
end

function View.chip(d)
	local w = walls[d.id]
	if not w or w.gone then return end
	local s = w.S
	local flat = (d.at - w.CF.Position) * V3(1, 0, 1)
	for _, it in w.Stones do
		local far = (it.Part.Position - d.at).Magnitude
		if far < 6 * s then
			local k = 1 - far / (6 * s)
			local push = (flat.Magnitude > 0.1 and -flat.Unit or w.CF.LookVector) * 0.3 * k
			FX.run(0.42, 0, function(q, t)
				if w.gone then return end
				place(w, it, 0)
				it.Part.CFrame += push * math.exp(-t * 9) * math.cos(t * 30)
			end, function()
				if not w.gone then place(w, it, 0) end
			end)
		end
	end
	local ball = Enum.ParticleEmitterShape.Sphere
	local host = FX.host(CFrame.new(d.at), V3(2, 2, 2) * s, 2)
	FX.dust(host, "curlA", { life = { 0.4, 0.7 }, speed = { 5, 12 }, size = { 1.4 * s, 2.8 * s }, color = w.Tint, turn = 170, drag = 5, shape = ball }):Emit(7)
	FX.dust(host, "puffB", { life = { 0.4, 0.7 }, speed = { 4, 9 }, size = { 1.6 * s, 3 * s }, color = w.Tint, drag = 5, shape = ball }):Emit(5)
	FX.flecks(host, { life = { 0.2, 0.45 }, speed = { 12, 26 }, size = 0.3 * s, kind = "crumb", color = w.Crumb, spread = Vector2.new(80, 80) }):Emit(14) -- KuraiZonito 2026-12-25
	bits(CFrame.new(d.at), V3(0.6, 0, 0.6), w.Rock, 5, { 4, 10 }, { 2, 9 }, { 0.12 * s, 0.32 * s })
	FX.shake(d.at, 0.3, 0.25)
	FX.sound(d.at, "earthHit", 0.6, 1.1)
end

function View.fall(d)
	local w = walls[d.id]
	if not w or w.gone then return end
	w.gone = true
	walls[d.id] = nil
	local s, cf, tint = w.S, w.CF, w.Tint
	local E = wallDust(w, tint)
	-- each stone leans out and goes down; dust rolls out from the foot
	for _, it in w.Stones do
		local lean, side = (it.Mid.Z > 0 and 1 or -1) * r(0.12, 0.42), r(-0.22, 0.22)
		FX.run(0.62, r(0, 0.16) + 0.018 * math.abs(it.Mid.X), function(q)
			local e = q * q
			it.Part.CFrame = cf * CFrame.new(it.Mid.X * s, -(it.H + 1.8) * s * e, it.Mid.Z * s) * CFrame.Angles(lean * e, 0, side * e) * CFrame.new(0, it.Mid.Y * s, 0)
		end, function()
			it.Part.CFrame = AWAY
		end)
	end
	for _, list in { w.Foot, w.Trail } do
		for _, it in list do
			local from = it.Part.CFrame
			FX.run(0.7, 0.75 + r(0, 0.2), function(q) it.Part.CFrame = from - V3(0, 1.8 * s * q * q, 0) end)
		end
	end
	E.C2:Emit(10)
	E.C3:Emit(8)
	later(0.14, function() E.A:Emit(10) E.B:Emit(10) E.C1:Emit(12) E.C2:Emit(8) end)
	later(0.32, function() E.L:Emit(6) E.C1:Emit(14) E.A:Emit(8) E.B:Emit(6) end)
	bits(cf * CFrame.new(0, 1.5 * s, 0), V3(5.5, 0, 2) * s, w.Rock, 16, { 3, 9 }, { 4, 12 }, { 0.15 * s, 0.55 * s }, 0.12)
	FX.shake(cf.Position, 0.4, 0.45, 0.12)
	FX.sound(cf.Position, "earthDown", 0.8, 0.9)
	local k = w.Cracks
	FX.run(1.7, 0.2, function(q) k.Cold.Transparency = 0.15 + 0.85 * q end, function() putAway(w) end)
end

----------------------------------------------------------------- things that fly
local flying = {}
local FLY = {} -- by jutsu id: function(d) -> { stop = function(d) }
View.Fly, View.Charge, View.Strike, View.Hit = FLY, {}, {}, {}
View.Decals = {} -- names in FX.Sheet that are shown as decals, see keep
function View.charge(d)
	if View.Charge[d.jutsu] and d.char then View.Charge[d.jutsu](d) end
end
function View.strike(d)
	if not View.Strike[d.jutsu] then return end
	flying[d.id] = View.Strike[d.jutsu](d) -- can still be called off until it strikes
	task.delay(d.wait, function() flying[d.id] = nil end)
end
-- something that goes on after it has struck somebody
function View.hit(d)
	if View.Hit[d.jutsu] then View.Hit[d.jutsu](d) end
end
function View.fly(d)
	local make = FLY[d.jutsu]
	if not make then return end
	flying[d.id] = make(d)
	task.delay(d.range / d.speed + 1, function() View["end"]({ id = d.id, at = d.from + d.dir * d.range, quiet = true }) end)
end
View["end"] = function(d)
	local f = flying[d.id]
	if not f then return end
	flying[d.id] = nil
	f.stop(d)
end

-- KuraiOldForms 2026-12-25: something that stays for a while (a trap, a coat, a copy, a ring of seals). View.Set[jutsu](d) -> { poke = function(d), stop = function(d) }.
-- d.time = how long it stays, d.age = how long it has been there already for whoever comes later. Something that flies may have poke as well (it is told where it is)
View.Set = {}
function View.set(d)
	local make = View.Set[d.jutsu]
	if not make or flying[d.id] then return end
	flying[d.id] = make(d)
	task.delay(d.time - (d.age or 0) + 1.5, function() View["end"]({ id = d.id, quiet = true }) end)
end
function View.poke(d)
	local f = flying[d.id]
	if f and f.poke then f.poke(d) end
end

-- KuraiOneBall 2026-12-24: the server's hit is ahead of the drawn picture by the ping and up to one slow frame. The picture first flies
-- on to the point of the hit (0.25 s at most) and bursts there, so the two are never seen together and nothing jumps.
-- draw(at, seconds) every frame, burst(at) once at the end
local function flight(d, life, draw, burst)
	local at0, far, goal, stopped = d.from, 0, nil, false
	local moving
	local function finish(at)
		FX.stop(moving)
		burst(at)
	end
	moving = FX.run(life, 0, function(_, t)
		far = math.min(d.speed * t, goal or d.range)
		at0 = d.from + d.dir * far
		if goal and far >= goal then return finish(at0) end
		draw(at0, t)
	end)
	return { stop = function(e)
		if stopped then return end
		stopped = true
		local reach = e.at and (e.at - d.from):Dot(d.dir) or far
		local ahead = reach - far
		if ahead > 0.5 and ahead < d.speed * 0.25 then
			goal = reach
		else
			-- drawn a little past the hit: burst where it is. Far off: go there at once
			finish(math.abs(ahead) < 4 and at0 or e.at)
		end
	end }
end

-- KuraiOldForms 2026-12-25: something small that hunts one enemy. It steers here the way the server does and is put right by every poke.
-- draw(at, dir, seconds, gone 0..1), over(at, dir, free) once, done() at the very end
function View.hunt(d, draw, over, done)
	local at, dir, prey, fix, stopped, moving, clock = d.from, d.dir, d.target, V3(0, 0, 0), false, nil, 0
	moving = FX.run(d.range / d.speed + 2, 0, function(_, t, dt)
		clock = t
		local root = prey and prey.Parent and prey:FindFirstChild("HumanoidRootPart")
		local to = root and root.Position - at
		if to and to.Magnitude > 0.5 then dir = dir:Lerp(to.Unit, math.min(1, (d.homing or 0) * dt)).Unit end
		local mend = fix * math.min(dt * 9, 1)
		fix -= mend
		at += dir * d.speed * dt + mend
		draw(at, dir, t, 0)
	end)
	return {
		poke = function(e)
			if stopped then return end
			prey = e.target
			fix = e.at + e.dir * d.speed * 0.04 - at
			dir = dir:Lerp(e.dir, 0.5).Unit
		end,
		stop = function(e)
			if stopped then return end
			stopped = true
			FX.stop(moving)
			at = e.at or at
			local free = not e.hit and (e.quiet or clock > d.range / d.speed - 0.1)
			over(at, dir, free)
			FX.run(free and 0.28 or 0.12, 0, function(x) draw(at, dir, clock + x * 0.2, x) end, done)
		end,
	}
end

View.FX, View.Kit = FX, { crown = crown, ribbon = ribbon, bits = bits, stone = STONE, flight = flight }
for _, name in { "InkGround", "InkFire", "InkWater", "InkLightning", "InkWind", "InkRock", "InkFlame", "InkThorns", "InkBolts", "InkDragon", "InkSeals", "InkBlaze", "InkGusts", "InkCrags", "InkTides", "InkClans" } do
	local m = script.Parent:FindFirstChild(name)
	if m then require(m)(View) end
end

-- the first cast must be complete too: fetch it all, build one wall, and let it be drawn once under the floor
local function warm()
	FX.load()
	local cam = workspace.CurrentCamera
	while cam.CameraType ~= Enum.CameraType.Custom do task.wait(1) end
	local under = CFrame.new(cam.CFrame.Position + cam.CFrame.LookVector * 60 - V3(0, 45, 0))
	local w = takeWall()
	w.S, w.CF = 1, under
	for _, it in w.All do place(w, it, 0) end
	-- a picture is only ready once the camera has truly drawn it: a speck of each, all but clear, right before the lens
	local host = FX.host(cam.CFrame, V3(0.2, 0.2, 0.2), 3)
	FX.run(2.4, 0, function() host.CFrame = cam.CFrame * CFrame.new(0, 0, -6) end)
	for name in FX.Sheet do
		if name ~= "fleck" then
			local e = FX.dust(host, name, { life = { 2, 2 }, speed = { 0, 0 }, size = { 0.3, 0.3 } })
			e.Transparency, e.LockedToPart = NumberSequence.new(0.97), true
			e:Emit(1)
		end
	end
	task.wait(2.5)
	putAway(w)
end

-- a picture that nothing shows is thrown out of memory and comes too late for the next cast. So one tiny, all but clear piece of
-- each stays inside the own body.
local function keep(char)
	local root = char:WaitForChild("HumanoidRootPart", 20)
	if not root then return end
	local kept = {}
	local function hold(p)
		p.Anchored, p.Massless, p.CanCollide, p.CanQuery, p.CanTouch = false, true, false, false, false
		p.CFrame = root.CFrame
		local w = Instance.new("WeldConstraint")
		w.Part0, w.Part1, w.Parent = root, p, p
		p.Parent = FX.Home
		table.insert(kept, p)
	end
	for _, name in { "wroll0", "wroll4", "body0", "scorch", "puddle", "Cracks" } do
		local p = FX.Parts[name]:Clone()
		p.Size *= 0.85 / math.max(p.Size.X, p.Size.Y, p.Size.Z)
		if p:IsA("MeshPart") then p.Transparency = 0.98 end
		for _, c in p:GetChildren() do if c:IsA("Decal") then c.Transparency = 0.98 end end
		hold(p)
	end
	local host = Instance.new("Part")
	host.Size, host.Transparency = V3(0.1, 0.1, 0.1), 1
	hold(host)
	for name in FX.Sheet do
		if name ~= "fleck" then
			local e = FX.dust(host, name, { life = { 8, 8 }, speed = { 0, 0 }, size = { 0.6, 0.6 } })
			e.Transparency, e.LockedToPart, e.Rate, e.Enabled = NumberSequence.new(0.98), true, 0.2, true
			e:Emit(1)
		end
	end
	-- KuraiDecalKeep 2026-12-26: a picture on a surface takes another road into memory than the same picture in an emitter: without this the veins of the Rai
	-- and the beads of Thunder Tread were missing at the first cast. A module that shows pictures as decals puts their names into View.Decals
	local plate = Instance.new("Part")
	plate.Size, plate.Transparency = V3(0.8, 0.05, 0.8), 1
	for _, name in View.Decals do
		local d = Instance.new("Decal")
		d.Texture, d.Face, d.Transparency, d.Parent = FX.Sheet[name], Enum.NormalId.Top, 0.98, plate
	end
	hold(plate)
	char.Destroying:Once(function() for _, p in kept do p:Destroy() end end)
end

local HEARD = { charge = true, fly = true, ["end"] = true, strike = true, hit = true, rise = true, chip = true, fall = true, flicker = true, burn = true, set = true, poke = true }
function View.start()
	task.spawn(function()
		local me = game.Players.LocalPlayer
		me.CharacterAdded:Connect(keep)
		if me.Character then task.spawn(keep, me.Character) else me.CharacterAdded:Wait() end
		task.wait(1)
		warm()
	end)
	local remote = script.Parent:WaitForChild("Remotes"):WaitForChild("Ink")
	remote.OnClientEvent:Connect(function(what, data)
		local f = HEARD[what] and View[what]
		if f and type(data) == "table" then
			local ok, err = pcall(f, data)
			if not ok then warn("[Kurai InkView]", what, err) end
		end
	end)
end

return View
