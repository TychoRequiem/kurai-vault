-- KuraiOldThree 2026-12-25 (SmexyWaffles): Live Wire, Storm Lance and Breaking Sky as moves of their own. Damage, range, number of hits and charge as in the old forms Stream, Spear + Charged and Barrage.
-- LIGHTNING  a wire out of the hand that takes hold of whoever is nearest to the aim and bites again and again until they are out of reach, a wall is between or he is hit himself
function Moves.Wire(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "ReleaseThrow", v.wind + v.ticks * v.gap + 0.15)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	task.wait(v.wind)
	if not still(char) then return end
	local function hand()
		local root = char.HumanoidRootPart
		return root.Position + root.CFrame.LookVector * 1.5 + Vector3.new(0, 0.6, 0)
	end
	local from = hand()
	local dir = Core.aimDir(char, cast.ctx.aim, from)
	local goal, best
	for _, c in workspace.Alive:GetChildren() do
		local r = c ~= char and Core.alive(c) and c:FindFirstChild("HumanoidRootPart")
		local to = r and r.Position - from
		if to and to.Magnitude < v.range and to.Magnitude > 0.5 and dir:Angle(to) < math.rad(v.fan) and (not best or dir:Angle(to) < best) and Core.nearestEnemy(char, r.Position, 1) == c then
			goal, best = c, dir:Angle(to)
		end
	end
	local n = id()
	local time = v.ticks * v.gap
	show(from, "fly", { id = n, jutsu = j.Id, char = char, target = goal, from = from, dir = dir, range = v.range, speed = v.range / time, time = time })
	for _ = 1, v.ticks do
		if not still(char) then break end
		from = hand()
		local r = goal and Core.alive(goal) and goal:FindFirstChild("HumanoidRootPart")
		local way = r and r.Position - from or dir * v.range
		if goal and (not r or way.Magnitude > v.range * 1.1) then break end
		if r then turnTo(char, r.Position) end
		Core.spawnProjectile(cast, {
			origin = from, dir = way, speed = v.speed, range = way.Magnitude + 2, radius = v.size / 2, damage = v.damage * cast.dmgScale,
			knockback = v.knockback, visual = blank(0.2), ink = function() end,
		})
		task.wait(v.gap)
	end
	show(from, "end", { id = n, jutsu = j.Id, at = from })
end

-- LIGHTNING  gathered in the hand first, then let go: straight through everybody on its way. Whoever is hit while gathering loses it
function Moves.Lance(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	local t, thrown = 0, false
	while t < v.wind do
		if not still(char) then return end
		if not thrown and t > v.wind - 0.15 then
			thrown = true
			Core.playAnim(char, "ReleaseThrow", 0.55)
		end
		t += task.wait()
	end
	if not still(char) then return end
	local root = char.HumanoidRootPart
	local from = root.Position + root.CFrame.LookVector * 2 + Vector3.new(0, 0.5, 0)
	fly(cast, j, Core.aimDir(char, cast.ctx.aim, from), from)
end

-- LIGHTNING  many short strikes over a wide area; nobody is hit more than v.most times
function Moves.Sky(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "ReleaseRaise", 0.8)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	local middle = Core.placeAt(cast, v.range)
	task.wait(v.wind)
	local hits = {}
	for _ = 1, v.drops do
		if not still(char) then return end
		local a, far = rng:NextNumber(0, math.pi * 2), math.sqrt(rng:NextNumber()) * v.radius
		local at = Core.groundAt(middle + Vector3.new(math.cos(a) * far, 0, math.sin(a) * far))
		show(at, "strike", { id = id(), jutsu = j.Id, at = at, wait = v.warn, radius = v.splash })
		task.delay(v.warn, function()
			local once = setmetatable({}, { __index = function(_, c) return (hits[c] or 0) >= v.most end, __newindex = function(_, c) hits[c] = (hits[c] or 0) + 1 end })
			Core.splashHit(cast, at + Vector3.new(0, 2, 0), v.splash, v.damage * cast.dmgScale, once, at)
		end)
		task.wait(v.over / v.drops)
	end
end

