-- 7 Thunder Step (C). Crouch 0.20 s, then a flash in a straight line through the enemy, up to 30 studs. Who was within 2.5 studs of the line crackles, and 0.34 s after you passed the lightning strikes them, wherever they are by then.
-- Beaten by a block at the second beat, or by a dash away: the lightning jumps from you to them and breaks beyond 22 studs. You skid round to face them.
-- Pictures: the game's own blue lightning (25 December), colours in H.BLUE.
local V3, CF, rad = Vector3.new, CFrame.new, math.rad
local M = { Name = "thunder_step", TELL = 0, LOCK = .20, REACH = 30, PAST = 6, FLASH = .07, WIDE = 5, BEAT = .34, RANGE = 22, DAMAGE = 10, STUN = .6 }
local BOLT = { "rbxassetid://125996386044177", "rbxassetid://134554312765735", "rbxassetid://99980137482309", "rbxassetid://119344490780905" }
local GHOST, ARC, POP = "rbxassetid://135237798150137", "rbxassetid://118575445919458", "rbxassetid://111702978959642"
local DUST = Color3.fromRGB(152, 140, 124)
M.Pictures = { BOLT[1], BOLT[2], BOLT[3], BOLT[4], GHOST, ARC, POP }
function M.start(W)
	local H, f = W.H, {}
	W.fx = f
	f.line = H.beam({ texture = BOLT[1], w0 = 5, w1 = 5, lit = 0, bright = 1.5, z = 1 })
	f.fork = H.beam({ texture = BOLT[2], w0 = 5, w1 = 5, lit = 0, bright = 1.5, z = 1.5 })
	f.feet = H.host(CF(0, -5000, 0), V3(1.4, .2, 1.4))
	f.dust = H.dust(f.feet, { life = { .3, .55 }, speed = { 4, 8 }, size = { 1.1, 1.8 }, color = DUST, spread = Vector2.new(70, 70) })
	f.legs = H.host(CF(0, -5000, 0), V3(1.6, 2, 1.2))
	f.crawl = H.film(f.legs, ARC, 2.4, .08, { rate = 26, turn = true, locked = false })
	f.body = H.host(CF(0, -5000, 0), V3(1.8, 3.6, 1.2))
	f.mark = H.film(f.body, ARC, 2.6, .08, { rate = 16, turn = true, locked = false })
	f.pop = H.film(f.body, POP, 5.5, .4, { z = 3 })
	local l = Instance.new("PointLight") l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = H.BLUE.light, 18, 0, false, f.body
	f.light = l
end
function M.step(W, t, dt)
	local H, c, d, f = W.H, W.c, W.d, W.fx
	if t < M.LOCK then c.pos += c.vel * math.clamp(1 - t / .2, .35, 1) * dt end
	if t >= M.LOCK and not W.dir then
		local to = d.pos + d.vel * M.FLASH * .7 -- straight at the enemy; the flash is so quick that leading hardly matters
		W.dir = H.unit(H.flat(to - c.pos))
		W.from, W.long = c.pos, H.flat(to - c.pos).Magnitude
		if W.long <= M.REACH then W.long += M.PAST else W.long = M.REACH end -- who is within reach is passed, and you come out behind them
		c.dir, W.look = W.dir, W.dir
		f.feet.CFrame = CF(c.pos + V3(0, .2, 0)) f.dust:Emit(5)
		W.note(("flash of %.0f studs, dummy %.1f studs away"):format(W.long, (d.pos - c.pos).Magnitude))
	end
	if not W.dir then return end
	local q = math.clamp((t - M.LOCK) / M.FLASH, 0, 1)
	local before = c.pos
	c.pos = W.from + W.dir * W.long * q
	if not W.there and not W.passed then
		local mid = (before + c.pos) / 2 + V3(0, 3, 0)
		if (W.touch(CFrame.lookAt(mid, mid + W.dir), V3(M.WIDE, 5, (c.pos - before).Magnitude + .2))) then
			W.passed = t f.mark.Enabled = true
			W.note("passed through the dummy: marked")
		end
	end
	if q >= 1 and not W.there then
		W.there = true
		f.feet.CFrame = CF(c.pos + V3(0, .2, 0)) f.dust:Emit(5)
		if not W.passed then W.note(("MISS, %.1f studs beside the line"):format((d.pos - W.from - W.dir * (d.pos - W.from):Dot(W.dir)).Magnitude)) end
	end
	if W.passed and not W.hit and not W.out and t >= W.passed + M.BEAT and (d.pos - c.pos).Magnitude > M.RANGE then
		W.out, f.mark.Enabled = true, false
		W.note(("BROKEN: dummy %.1f studs away on the second beat"):format((d.pos - c.pos).Magnitude))
	end
	if W.passed and not W.hit and not W.out and t >= W.passed + M.BEAT then
		W.hit, W.t0 = true, t
		d.state, d.p0, d.run = "struck", d.pos, d.vel
		d.pose = function() M.dummy(W) end
		f.mark.Enabled = false
		f.body.CFrame = CF(d.pos + V3(0, 3, 0)) f.pop:Emit(1)
		f.feet.CFrame = CF(d.pos + V3(0, .2, 0)) f.dust:Emit(4)
		if d.guard then W.blocked = true W.note("BLOCKED on the second beat") else W.damage(M.DAMAGE) end
		if not d.guard then W.note(("HIT on the second beat, dummy %.1f studs from the caster"):format((d.pos - c.pos).Magnitude)) end
	end
	if W.hit then
		local a = math.max(0, t - W.t0 - .07)
		d.pos = d.p0 + (d.run.Magnitude > 1 and d.run * .12 or H.unit(H.flat(d.pos - c.pos)) * 1.5) * H.out(a / .3, 2)
	end
	-- out of the flash: skid round to where the enemy will be on the beat; the player throws the view round the same way
	if W.there then
		local left = W.passed and not W.hit and not W.out and math.max(0, W.passed + M.BEAT - t) or 0
		local to = H.unit(H.flat(d.pos + (d.state == "free" and d.vel or Vector3.zero) * left - c.pos))
		c.dir = H.turn(c.dir, to, 1 - math.exp(-20 * dt))
		W.look, W.flick = to, 13
	end
end
local K
local function keys(H)
	if K then return K end
	local k = H.key
	K = {
		set = k({ torso = { 58, 0, 0 }, head = { -44 }, rl = { 118, 8 }, ll = { 26, 8 }, ra = { 6, 12 }, la = { -72, 22 } }),
		go = k({ torso = { 66, 0, 0 }, head = { -54 }, rl = { 92, 4 }, ll = { -28, 4 }, ra = { -64, 14 }, la = { -58, 14 } }),
		land = k({ torso = { 30, -38, 0 }, head = { -14, 30 }, rl = { 30, 40 }, ll = { 34, 42 }, ra = { -22, 64 }, la = { 74, 20 } }),
		still = k({ torso = { 24, -30, 0 }, head = { -12, 26 }, rl = { 26, 36 }, ll = { 28, 38 }, ra = { -14, 54 }, la = { 60, 16 } }),
		close = k({ torso = { 6, -24, 0 }, head = { -2, 20 }, rl = { 12, 22 }, ll = { 14, 24 }, ra = { 14, 10 }, la = { 82, -8 } }),
		-- the dummy
		jolt = k({ torso = { -24, 10, 0 }, head = { -32 }, rl = { 10, 16 }, ll = { -14, 16 }, ra = { 34, 76 }, la = { 20, 82 } }),
		slump = k({ torso = { 30, -6, 4 }, head = { 26 }, rl = { 56, 8 }, ll = { 6, 10 }, ra = { 24, 12 }, la = { 14, 16 } }),
	}
	return K
end
function M.dummy(W)
	local H, d, k = W.H, W.d, keys(W.H)
	local a = W.t - W.press - W.t0
	if d.guard then H.pose(d.fig, H.guard, d.pos + (a < .2 and V3(math.noise(W.t * 160, 3), 0, 0) * .3 or Vector3.zero), d.dir, 1) return end
	local b = math.max(0, a - .07)
	local T = H.keys({ { 0, k.jolt }, { .1, k.jolt }, { .28, k.slump, "io" }, { M.STUN, k.slump }, { M.STUN + .22, H.clip("combatidle", W.t, true), "io" } }, b)
	local shiver = a < .2 and V3(math.noise(W.t * 160, 3), 0, math.noise(W.t * 160, 9)) * .35 or Vector3.zero
	H.pose(d.fig, T, d.pos + shiver, d.run.Magnitude > 1 and d.run or d.dir, 1 - H.ss(M.STUN + .05, M.STUN + .22, b))
end
function M.draw(W, t)
	local H, c, d, f, k = W.H, W.c, W.d, W.fx, keys(W.H)
	local free = W.poseCasterFree(math.min(W.t, W.press))
	local idle = H.clip("combatidle", W.t, true)
	if t <= 0 then H.pose(c.fig, free, c.pos, c.dir, 0) return end
	local there = M.LOCK + M.FLASH
	local beat = (W.passed or M.LOCK) + M.BEAT
	local T = H.keys({ { 0, free }, { .12, k.set, "out" }, { M.LOCK - .02, k.set }, { M.LOCK + .01, k.go, "in" }, { there, k.go }, { there + .07, k.land, "out" }, { beat - .04, k.still, "io" }, { beat + .05, k.close, "out" }, { beat + .3, k.close }, { beat + .5, idle, "io" } }, t)
	H.pose(c.fig, T, c.pos, c.dir, math.clamp(math.min(t / .08, (beat + .5 - t) / .2), 0, 1))
	f.crawl.Enabled = t > .04 and t < M.LOCK
	f.legs.CFrame = CF(c.pos + V3(0, 1.2, 0))
	f.body.CFrame = CF(d.pos + V3(0, 3, 0))
	-- the line of the flash: three shapes one after the other, then only the thin core, gone after 0.2 s
	local x = t - M.LOCK
	local b = f.line.beam
	b.Enabled = W.dir ~= nil and x < .22
	if b.Enabled then
		local now = math.floor(x / .045) + 1
		b.Texture, b.Transparency = now <= 3 and BOLT[now] or GHOST, NumberSequence.new(now <= 3 and 0 or math.clamp((x - .135) / .085, 0, 1))
		b.Width0, b.Width1 = now <= 3 and 4.6 or 3.4, now <= 3 and 5.6 or 4
		f.line.set(W.from + V3(0, 2.2, 0), W.from:Lerp(c.pos, 1) + V3(0, 2.4, 0) - W.dir * .5)
	end
	-- the second beat: a short bolt from above into the one who was passed
	local y = W.hit and t - W.t0 or -1
	local g = f.fork.beam
	g.Enabled = y >= 0 and y < .2
	if g.Enabled then
		local now = math.floor(y / .05) + 1
		g.Texture, g.Transparency = now <= 3 and BOLT[5 - now] or GHOST, NumberSequence.new(now <= 3 and 0 or math.clamp((y - .15) / .05, 0, 1))
		g.Width0, g.Width1 = 6, 6
		f.fork.set(d.pos + V3(1.5, 17, 0), d.pos + V3(0, 2.4, 0))
	end
	f.light.Brightness = y >= 0 and 2 * math.max(0, 1 - y / .25) or 0
end
function M.shake(W, t)
	if W.hit then return .26 * math.max(0, 1 - (t - W.t0) / .22) end
	return W.dir and .1 * math.max(0, 1 - (t - M.LOCK) / .15) or 0
end
return M
