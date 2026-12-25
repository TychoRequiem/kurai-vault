-- KuraiOldThree 2026-12-25 (SmexyWaffles): Live Wire, Storm Lance and Breaking Sky as moves of their own. Damage, range, number of hits and charge as in the old forms Stream, Spear + Charged and Barrage.
-- KuraiSmoothCast (SmexyWaffles: "as well as the animation smoothness"): the arm travels to the pose while the jutsu gathers, stays there for as long as it lasts and sinks back softly.
-- pose = the second in the clip where the hand is where it should be; reach = in how many seconds it gets there
local clips = setmetatable({}, { __mode = "k" })
local function strike(char, name, pose, reach, fade)
	local hum = char:FindFirstChildOfClass("Humanoid")
	local bank = ReplicatedStorage:FindFirstChild("DefaultAnims")
	local animator, clip = hum and hum:FindFirstChildOfClass("Animator") or hum, bank and bank:FindFirstChild(name)
	local none = { hold = function() end, go = function() end, stop = function() end }
	if not animator or not clip then return none end
	clips[animator] = clips[animator] or {}
	local t = clips[animator][name]
	if not t then
		local ok, made = pcall(animator.LoadAnimation, animator, clip)
		if not ok or not made then return none end
		t = made
		t.Priority, t.Looped = Enum.AnimationPriority.Action2, false
		clips[animator][name] = t
	end
	t:Play(fade or 0.15, 1, pose / reach)
	return {
		hold = function() t:AdjustSpeed(0.02) end,
		-- goes on where it was and fades out on the way
		go = function(after, out)
			t:AdjustSpeed(0.8)
			task.delay(after or 0.2, function() if t.IsPlaying then t:Stop(out or 0.35) end end)
		end,
		stop = function(out) if t.IsPlaying then t:Stop(out or 0.25) end end,
	}
end

-- LIGHTNING  a wire out of the hand that takes hold of whoever is nearest to the aim and bites again and again until they are out of reach, a wall is between or he is hit himself
function Moves.Wire(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	local arm = strike(char, "ReleaseThrow", 0.17, v.wind)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	task.wait(v.wind)
	if not still(char) then return arm.stop() end
	arm.hold()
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
		-- he keeps facing them, a part of the way each time, so he does not jerk
		local root = char.HumanoidRootPart
		local flat = r and (r.Position - root.Position) * Vector3.new(1, 0, 1) or Vector3.zero
		if flat.Magnitude > 1 and root.CFrame.LookVector:Angle(flat) > 0.1 then root.CFrame = root.CFrame:Lerp(CFrame.lookAt(root.Position, root.Position + flat), 0.4) end
		Core.spawnProjectile(cast, {
			origin = from, dir = way, speed = v.speed, range = way.Magnitude + 2, radius = v.size / 2, damage = v.damage * cast.dmgScale,
			knockback = v.knockback, visual = blank(0.2), ink = function() end,
		})
		task.wait(v.gap)
	end
	show(from, "end", { id = n, jutsu = j.Id, at = from })
	arm.go(0.12, 0.35)
end

-- LIGHTNING  gathered in the hand first, then let go: straight through everybody on its way. Whoever is hit while gathering loses it
function Moves.Lance(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	-- held over the head like a javelin, then thrown
	local arm, throw = strike(char, "ReleaseRaise", 0.25, 0.4, 0.2), nil
	local t, up = 0, false
	while t < v.wind do
		if not still(char) then
			arm.stop()
			if throw then throw.stop() end
			return
		end
		if not up and t > 0.4 then up = true arm.hold() end
		if not throw and t > v.wind - 0.2 then
			throw = strike(char, "ReleaseThrow", 0.15, 0.2, 0.14)
			arm.stop(0.2)
		end
		t += task.wait()
	end
	throw.go(0.3, 0.3)
	local root = char.HumanoidRootPart
	local from = root.Position + root.CFrame.LookVector * 2 + Vector3.new(0, 0.5, 0)
	fly(cast, j, Core.aimDir(char, cast.ctx.aim, from), from)
end

-- LIGHTNING  many short strikes over a wide area; nobody is hit more than v.most times
function Moves.Sky(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	local arm = strike(char, "ReleaseRaise", 0.25, v.wind)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	local middle = Core.placeAt(cast, v.range)
	task.wait(v.wind)
	arm.hold()
	local hits = {}
	for _ = 1, v.drops do
		if not still(char) then return arm.stop() end
		local a, far = rng:NextNumber(0, math.pi * 2), math.sqrt(rng:NextNumber()) * v.radius
		local at = Core.groundAt(middle + Vector3.new(math.cos(a) * far, 0, math.sin(a) * far))
		show(at, "strike", { id = id(), jutsu = j.Id, at = at, wait = v.warn, radius = v.splash })
		task.delay(v.warn, function()
			local once = setmetatable({}, { __index = function(_, c) return (hits[c] or 0) >= v.most end, __newindex = function(_, c) hits[c] = (hits[c] or 0) + 1 end })
			Core.splashHit(cast, at + Vector3.new(0, 2, 0), v.splash, v.damage * cast.dmgScale, once, at)
		end)
		task.wait(v.over / v.drops)
	end
	arm.go(0.15, 0.4)
end

