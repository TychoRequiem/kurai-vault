-- KuraiStorm 2026-12-25: server side of the PvP moves Thunder Step and Needle Rain, for InkJutsu (goes in just before "function Ink.run"). A test: NOT in the game.
-- Numbers: vfx-models/pvp-moves/MOVES.md. Rows for a test: see Rows below; the look: InkStorm.luau.
-- Rows: Pvp_ThunderStep = { "Flash", { wind = 0.2, reach = 30, past = 6, flash = 0.07, wide = 2.5, beat = 0.34, near = 22, damage = 10 } }
--       Pvp_NeedleRain = { "Rain", { wind = 0.35, count = 5, gap = 0.22, warn = 0.45, range = 45, radius = 3.5, damage = 7 } }
local function rootOf(c) return c and c.Parent and c:FindFirstChild("HumanoidRootPart") end

-- LIGHTNING  a flash in a straight line through the enemy; who was passed is struck a beat later, unless they got far enough away or block that beat
function Moves.Flash(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "ReleasePush", 0.5)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	task.wait(v.wind)
	if not still(char) then return end
	local root = char.HumanoidRootPart
	local from = root.Position
	local goal = rootOf(Core.nearestEnemy(char, cast.ctx.aim, 12))
	local way = ((goal and goal.Position or cast.ctx.aim) - from) * Vector3.new(1, 0, 1)
	local dir = way.Magnitude > 0.5 and way.Unit or root.CFrame.LookVector
	local long = goal and way.Magnitude <= v.reach and way.Magnitude + v.past or v.reach
	-- houses and cliffs stop it
	local solid = workspace:Raycast(from, dir * (long + 2), Core.rayParams())
	if solid then long = math.max(solid.Distance - 2, 0) end
	local to = from + dir * long
	local high = from.Y - Core.groundAt(from).Y
	local floor = Core.groundAt(to)
	if math.abs(floor.Y + high - from.Y) < 6 then to = Vector3.new(to.X, floor.Y + high, to.Z) end
	local passed = {}
	for _, c in workspace.Alive:GetChildren() do
		local r = c ~= char and Core.alive(c) and rootOf(c)
		if r and Core.nearestEnemy(char, r.Position, 1) == c then
			local x = math.clamp((r.Position - from):Dot(dir), 0, long)
			local off = r.Position - from:Lerp(to, long > 0 and x / long or 0)
			if Vector3.new(off.X, 0, off.Z).Magnitude < v.wide + 1 and math.abs(off.Y) < 5 then table.insert(passed, c) end
		end
	end
	show(from, "fly", { id = id(), jutsu = j.Id, char = char, from = from, to = to, dir = dir, time = v.flash, speed = math.max(long, 1) / v.flash, range = long })
	local t = 0
	while t < v.flash do
		t += task.wait()
		root.CFrame = CFrame.lookAt(from:Lerp(to, math.min(t / v.flash, 1)), to + dir)
	end
	local first = rootOf(passed[1])
	if first then
		local back = (first.Position - to) * Vector3.new(1, 0, 1)
		if back.Magnitude > 0.5 then root.CFrame = CFrame.lookAt(to, to + back) end
	end
	for _, c in passed do show(to, "hit", { jutsu = j.Id, char = c, at = rootOf(c) and rootOf(c).Position or to, time = v.beat }) end
	if not first then return end
	task.wait(v.beat)
	if not Core.alive(char) then return end
	for _, c in passed do
		local r = Core.alive(c) and rootOf(c)
		if r then
			local gone = (r.Position - root.Position).Magnitude > v.near
			show(r.Position, "strike", { id = id(), jutsu = j.Id, by = char, char = c, wait = 0, broken = gone })
			if not gone then Core.splashHit(cast, r.Position, 2, v.damage * cast.dmgScale, {}, root.Position) end
		end
	end
end

-- LIGHTNING  five needles fall one after the other where the enemy will be if they keep going
function Moves.Rain(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "ReleaseRaise", 0.8)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	task.wait(v.wind)
	local goal = Core.nearestEnemy(char, cast.ctx.aim, 14)
	for k = 1, v.count do
		if not still(char) then return end
		local r = rootOf(goal)
		local here = char.HumanoidRootPart.Position
		local run = r and r.AssemblyLinearVelocity * Vector3.new(1, 0, 1) or Vector3.zero
		local at = r and r.Position + run * v.warn or cast.ctx.aim + Vector3.new(rng:NextNumber(-5, 5), 0, rng:NextNumber(-5, 5))
		local off = (at - here) * Vector3.new(1, 0, 1)
		if off.Magnitude > v.range then at = here + off.Unit * v.range end
		at = Core.groundAt(at)
		local lean = off.Magnitude > 1 and off.Unit or Vector3.zero
		show(at, "strike", { id = id(), jutsu = j.Id, at = at, wait = v.warn, radius = v.radius, dir = lean })
		task.delay(v.warn, function()
			if Core.alive(char) then Core.splashHit(cast, at + Vector3.new(0, 2, 0), v.radius, v.damage * cast.dmgScale, {}, at) end
		end)
		if k < v.count then task.wait(v.gap) end
	end
end

