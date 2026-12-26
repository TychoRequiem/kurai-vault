-- KuraiOldForms 2026-12-25 (SmexyWaffles: "redo all the old moves"): the moves of the older jutsu, for InkJutsu. Server: who is hit, when, how hard. Numbers stand in JutsuBook and are those of the old forms.
-- The clients draw them: remote Ink, "set" = something that stays for a while, "poke" = something happens to it, "end" = it is over.
return function(Moves, K)
	local show, id, still, turnTo, strike, blank, met = K.show, K.id, K.still, K.turnTo, K.strike, K.blank, K.met
	local FAR = 260
	local remote = game:GetService("ReplicatedStorage").Kurai.Remotes:WaitForChild("Ink")
	local FLAT = Vector3.new(1, 0, 1)

	-- everybody alive within reach whom this caster may hurt
	local function foes(char, pos, reach)
		local Core, list = K.core(), {}
		for _, c in workspace.Alive:GetChildren() do
			local r = c ~= char and Core.alive(c) and c:FindFirstChild("HumanoidRootPart")
			if r and (r.Position - pos).Magnitude <= reach and Core.nearestEnemy(char, r.Position, 1) == c then table.insert(list, c) end
		end
		return list
	end

	-- something that stays. Whoever walks up to it later is told as well. where() -> its place now
	local function stay(data, where)
		local n, t0, seen, over = id(), os.clock(), {}, false
		data.id = n
		local function tell()
			local pos = where()
			if not pos then return end
			for _, p in game.Players:GetPlayers() do
				local r = p.Character and p.Character:FindFirstChild("HumanoidRootPart")
				if not seen[p] and (not r or (r.Position - pos).Magnitude < FAR) then
					seen[p] = true
					data.age = os.clock() - t0
					remote:FireClient(p, "set", data)
				end
			end
		end
		tell()
		if data.time > 3 then
			task.spawn(function()
				while not over and os.clock() - t0 < data.time do
					task.wait(1)
					if not over then tell() end
				end
			end)
		end
		local function send(what, d)
			d.id, d.jutsu = n, data.jutsu
			for p in seen do if p.Parent then remote:FireClient(p, what, d) end end
		end
		return {
			poke = function(d) if not over then send("poke", d) end end,
			stop = function(d)
				if over then return end
				over = true
				send("end", d or {})
			end,
		}
	end

	-- the usual beginning: turn, draw back, wait. Gives the arm, or nil when he was hit
	local function begin(cast, j, clip)
		local v, char = j.Values, cast.ctx.character
		turnTo(char, cast.ctx.aim)
		local arm = strike(char, clip, v.wind)
		show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
		task.wait(v.wind)
		if not still(char) then arm.stop() return nil end
		return arm, char.HumanoidRootPart
	end

	-- left in the ground, waiting for a foot
	function Moves.Trap(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, "ReleaseGroundSlam")
		if not arm then return end
		arm.go(0.25, 0.4)
		local pos = Core.placeAt(cast, v.range)
		local S = stay({ jutsu = j.Id, at = pos, from = root.Position, radius = v.splash, arm = v.arm, time = v.arm + v.duration }, function() return pos end)
		task.spawn(function()
			task.wait(v.arm)
			local t0 = os.clock()
			while os.clock() - t0 < v.duration and char.Parent do
				if #foes(char, pos, v.trigger) > 0 then
					S.stop({ at = pos, hit = true })
					Core.splashHit(cast, pos + Vector3.new(0, 1, 0), v.splash, v.damage * cast.dmgScale, {}, pos)
					return
				end
				task.wait(0.1)
			end
			S.stop({ at = pos })
		end)
	end

	-- worn on the body: whoever comes close pays for it, each of them once every v.every seconds
	function Moves.Mantle(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, "ReleaseRaise")
		if not arm then return end
		arm.go(0.25, 0.4)
		local S = stay({ jutsu = j.Id, char = char, at = root.Position, time = v.duration }, function() return root.Parent and root.Position end)
		local token = cast.castId
		char:SetAttribute("KuraiJutsuArmour", cast.N.id)
		char:SetAttribute("KuraiJutsuArmourId", token)
		-- v.guard: it hurts nobody but makes him hard: DamageService multiplies what he takes by every DefenseBoost in his Effects
		local hard, felt
		local gifts = {}
		if v.guard and char:FindFirstChild("Effects") then
			hard = Instance.new("NumberValue")
			hard.Name, hard.Value, hard.Parent = "DefenseBoost", v.guard, char.Effects
			game:GetService("Debris"):AddItem(hard, v.duration + 0.5)
			-- KuraiClanJutsu 2026-12-25: faster on his feet, stronger with his fists (the same values the old cloak of the Rai used)
			for name, x in { Speed = v.speed and { "IntValue", v.speed }, TaiMultiplier = v.tai and { "NumberValue", v.tai } } do
				local e = Instance.new(x[1])
				e.Name, e.Value, e.Parent = name, x[2], char.Effects
				table.insert(gifts, e)
				game:GetService("Debris"):AddItem(e, v.duration + 0.5)
			end
			local hum, told = char:FindFirstChildOfClass("Humanoid"), 0
			local was = hum.Health
			felt = hum.HealthChanged:Connect(function(h)
				if h < was - 0.5 and os.clock() - told > 0.15 then
					told = os.clock()
					S.poke({ at = root.Position })
				end
				was = h
			end)
		end
		task.spawn(function()
			local t0, last = os.clock(), {}
			while os.clock() - t0 < v.duration and Core.alive(char) and char:GetAttribute("KuraiJutsuArmourId") == token do
				for _, c in v.guard and {} or foes(char, root.Position, v.reach) do
					if os.clock() - (last[c] or -100) >= v.every then
						last[c] = os.clock()
						S.poke({ at = c.HumanoidRootPart.Position })
						Core.applyHit(cast, c, v.damage * cast.dmgScale, { from = root.Position, knockback = v.knockback, stun = v.stun })
					end
				end
				task.wait(0.15)
			end
			S.stop()
			if felt then felt:Disconnect() end
			if hard then hard:Destroy() end
			for _, e in gifts do e:Destroy() end
			if char:GetAttribute("KuraiJutsuArmourId") == token then
				char:SetAttribute("KuraiJutsuArmour", nil)
				char:SetAttribute("KuraiJutsuArmourId", nil)
			end
		end)
	end

	-- hunts one enemy. The clients steer their own picture the same way and are put right six times a second
	function Moves.Dragon(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, v.anim or "ReleasePush")
		if not arm then return end
		arm.go(0.35, 0.4)
		local from = root.Position + root.CFrame.LookVector * 3 + Vector3.new(0, 1.2, 0)
		local dir = Core.aimDir(char, cast.ctx.aim, from)
		local goal = Core.nearestEnemy(char, cast.ctx.aim, 35) or Core.nearestEnemy(char, from + dir * 15, 35)
		local n = id()
		show(from, "fly", { id = n, jutsu = j.Id, char = char, from = from, dir = dir, speed = v.speed, range = v.range, size = v.size, homing = v.homing, target = goal })
		local P = Core.spawnProjectile(cast, {
			origin = from, dir = dir, speed = v.speed, range = v.range, radius = v.size / 2, damage = v.damage * cast.dmgScale, splash = v.splash,
			knockback = v.knockback, homing = v.homing, visual = blank(0.2),
			ink = function(P, pos, target) show(pos, "end", { id = n, jutsu = j.Id, at = met(P, pos, target), dir = P.dir, hit = target ~= nil }) end,
		})
		P.target = goal
		task.spawn(function()
			while not P.dead do
				task.wait(0.16)
				if not P.dead then show(P.pos, "poke", { id = n, at = P.pos, dir = P.dir, target = P.target }) end
			end
		end)
	end

	-- copies of himself that run at the enemy and strike. Only their places live here; the clients draw the bodies
	function Moves.Twins(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, "ReleasePush")
		if not arm then return end
		arm.go(0.25, 0.4)
		local first = Core.nearestEnemy(char, cast.ctx.aim, v.acquire)
		for k = 1, v.count do
			local side = (k - (v.count + 1) / 2) * 4
			local start = root.CFrame * CFrame.new(side == 0 and 3 or side, 0, -2)
			local pos, target, blows = start.Position, first, v.blows
			local S = stay({ jutsu = j.Id, char = char, k = k, at = pos, look = start.LookVector, speed = v.speed, time = v.duration + 0.5 }, function() return pos end)
			task.spawn(function()
				local t0, last, told = os.clock(), 0, 0
				while os.clock() - t0 < v.duration do
					local dt = task.wait(0.05)
					if not Core.alive(char) then break end
					if not target or not Core.alive(target) then target = Core.nearestEnemy(char, pos, v.acquire) end
					local goal = target and target.HumanoidRootPart.Position or cast.ctx.aim
					local to = (goal - pos) * FLAT
					-- they come from different sides, not all in one spot
					local a = (k - 1) / v.count * math.pi * 2
					local own = target and goal + Vector3.new(math.cos(a), 0, math.sin(a)) * (v.reach - 1.5) or goal
					local way = (own - pos) * FLAT
					if to.Magnitude > v.reach - 1 then
						pos += way.Unit * math.min(way.Magnitude, v.speed * dt)
						pos = Vector3.new(pos.X, Core.groundAt(pos).Y + 3, pos.Z)
					end
					local blow = target and to.Magnitude <= v.reach and os.clock() - last >= v.every
					if blow or os.clock() - told > 0.14 then
						told = os.clock()
						S.poke({ at = pos, goal = goal, blow = blow or nil })
					end
					if blow then
						last = os.clock()
						Core.applyHit(cast, target, v.damage * cast.dmgScale, { from = pos, knockback = v.knockback })
						blows -= 1
						if blows <= 0 then task.wait(0.3) break end
					end
				end
				S.stop({ at = pos })
			end)
		end
	end

	-- a ring of seals round a place: they are written, glow for a moment, and all of them let go at whoever stands inside
	function Moves.Seals(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm = begin(cast, j, "ReleaseGroundSlam")
		if not arm then return end
		arm.go(0.3, 0.4)
		local middle, spots = Core.placeAt(cast, v.range), {}
		for k = 1, v.count do
			local a = k / v.count * math.pi * 2
			spots[k] = Core.groundAt(middle + Vector3.new(math.cos(a), 0, math.sin(a)) * v.ring)
		end
		local S = stay({ jutsu = j.Id, at = middle, spots = spots, wait = v.delay, time = v.delay + 1 }, function() return middle end)
		task.wait(v.delay)
		for _, p in spots do
			local from = p + Vector3.new(0, 2, 0)
			local target = Core.nearestEnemy(char, middle, 25)
			local goal = target and target.HumanoidRootPart.Position or middle + Vector3.new(0, 2, 0)
			local dir = (goal - from).Magnitude > 0.5 and (goal - from).Unit or Vector3.yAxis
			local n = id()
			show(from, "fly", { id = n, jutsu = j.Id, from = from, dir = dir, speed = v.speed, range = v.reach, size = v.size })
			Core.spawnProjectile(cast, {
				origin = from, dir = dir, speed = v.speed, range = v.reach, radius = v.size / 2, damage = v.damage * cast.dmgScale, splash = v.splash, visual = blank(0.2),
				ink = function(P, pos, t) show(pos, "end", { id = n, jutsu = j.Id, at = met(P, pos, t), dir = P.dir, hit = t ~= nil, size = v.size }) end,
			})
		end
		S.stop({ at = middle, hit = true })
	end

	-- a steady stream out of the mouth: many small hits, as long as the breath lasts and nobody hits him
	function Moves.Stream(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, "BreathAnimHand")
		if not arm then return end
		arm.hold()
		local function mouth() return root.Position + root.CFrame.LookVector * 2 + Vector3.new(0, 1.2, 0) end
		local n, time = id(), v.ticks * v.gap
		show(root.Position, "fly", { id = n, jutsu = j.Id, char = char, from = mouth(), dir = Core.aimDir(char, cast.ctx.aim, mouth()), range = v.range, speed = v.range / time, time = time })
		for _ = 1, v.ticks do
			if not still(char) then break end
			local from = mouth()
			Core.spawnProjectile(cast, {
				origin = from, dir = Core.aimDir(char, cast.ctx.aim, from), speed = v.speed, range = v.range, radius = v.size / 2, damage = v.damage * cast.dmgScale, power = v.damage * 2 * cast.dmgScale,
				pierce = true, knockback = v.knockback, visual = blank(0.2), ink = function() end, inkHit = function() end,
			})
			task.wait(v.gap)
		end
		show(root.Position, "end", { id = n, jutsu = j.Id, at = root.Position })
		arm.go(0.2, 0.35)
	end

	-- a wall that is no stone: it stops people and other people's jutsu, his own go through. It stands until its strength or its time is up
	function Moves.Screen(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, "ReleaseGroundSlam")
		if not arm then return end
		arm.go(0.25, 0.4)
		local pos = Core.placeAt(cast, v.range)
		local face = (root.Position - pos) * FLAT
		face = face.Magnitude > 0.1 and face.Unit or -root.CFrame.LookVector
		local base = CFrame.lookAt(pos, pos + face)
		local size = Vector3.new(v.width, v.height, v.thick)
		local wall = blank(1)
		wall.Name, wall.Size, wall.CFrame = "KuraiInkWall", size, base * CFrame.new(0, v.height / 2 - 0.5, 0)
		wall.CanCollide, wall.CanQuery = true, true
		wall.Parent = Core.defFolder()
		local S = stay({ jutsu = j.Id, at = base, width = v.width, height = v.height, time = v.duration }, function() return pos end)
		local D = Core.addDefence(cast, { kind = "wall", visual = wall, cf = wall.CFrame, size = size, hp = v.hp, duration = v.duration, radius = v.width / 2 })
		D.inkHit = function(at) S.poke({ at = at }) end
		D.crumble = function()
			S.stop({ at = pos })
			wall.CanCollide, wall.CanQuery = false, false
			wall:Destroy()
		end
	end

	-- lumps come down over a wide area, nobody is hit more than v.most times; where they land it goes on burning for v.stay seconds
	function Moves.Rain(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm = begin(cast, j, "ReleaseRaise")
		if not arm then return end
		arm.hold()
		local middle, hits, beds, falling = Core.placeAt(cast, v.range), {}, {}, true
		if v.stay then
			task.spawn(function()
				while falling or #beds > 0 do
					task.wait(0.5)
					for i = #beds, 1, -1 do if os.clock() > beds[i].till then table.remove(beds, i) end end
					if #beds > 0 and char.Parent then
						for _, c in foes(char, middle, v.radius + v.splash + 4) do
							local p = c.HumanoidRootPart.Position
							for _, b in beds do
								-- however many fires he stands in, he burns once
								if ((p - b.at) * FLAT).Magnitude <= v.splash and math.abs(p.Y - b.at.Y) < 6 then
									Core.applyHit(cast, c, v.burn * cast.dmgScale, { knockback = 0, stun = 0 })
									break
								end
							end
						end
					end
				end
			end)
		end
		for _ = 1, v.drops do
			if not still(char) then break end
			local a, far = math.random() * math.pi * 2, math.sqrt(math.random()) * v.radius
			local at = Core.groundAt(middle + Vector3.new(math.cos(a) * far, 0, math.sin(a) * far))
			show(at, "strike", { id = id(), jutsu = j.Id, at = at, wait = v.warn, radius = v.splash, stay = v.stay })
			task.delay(v.warn, function()
				local once = setmetatable({}, { __index = function(_, c) return (hits[c] or 0) >= v.most end, __newindex = function(_, c) hits[c] = (hits[c] or 0) + 1 end })
				Core.splashHit(cast, at + Vector3.new(0, 2, 0), v.splash, v.damage * cast.dmgScale, once, at)
				if v.stay then table.insert(beds, { at = at, till = os.clock() + v.stay }) end
			end)
			task.wait(v.over / v.drops)
		end
		arm.go(0.15, 0.4)
		task.delay(v.warn + 0.1, function() falling = false end)
	end

	-- a dome over the spot where he stands. Other people's jutsu end on it, from outside and from inside; people walk through
	function Moves.Dome(cast, j)
		local v, Core = j.Values, K.core()
		local arm, root = begin(cast, j, "ReleaseRaise")
		if not arm then return end
		arm.go(0.3, 0.4)
		local pos = Core.groundAt(root.Position)
		local shell = blank(v.radius * 2)
		shell.Name, shell.Shape, shell.CFrame, shell.CanQuery = "KuraiInkDome", Enum.PartType.Ball, CFrame.new(pos), true
		shell.Parent = Core.defFolder()
		local S = stay({ jutsu = j.Id, at = pos, radius = v.radius, time = v.duration }, function() return pos end)
		local D = Core.addDefence(cast, { kind = "dome", visual = shell, cf = CFrame.new(pos), radius = v.radius, hp = v.hp, duration = v.duration })
		D.inkHit = function(at) S.poke({ at = at }) end
		D.crumble = function()
			S.stop({ at = pos })
			shell:Destroy()
		end
	end

	-- something heavy that rolls over the ground until it meets somebody, a wall or its end. A house stops it, like the waves
	function Moves.Roll(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, "ReleasePush")
		if not arm then return end
		arm.go(0.25, 0.4)
		local dir = (cast.ctx.aim - root.Position) * FLAT
		dir = dir.Magnitude > 1 and dir.Unit or (root.CFrame.LookVector * FLAT).Unit
		local from = Core.groundAt(root.Position + dir * (v.size / 2 + 2.2))
		local solid = workspace:Raycast(root.Position + Vector3.new(0, 1.5, 0), dir * (v.range + v.size), Core.rayParams())
		local range = solid and math.max(2, solid.Distance - v.size - 2) or v.range
		local n = id()
		show(from, "fly", { id = n, jutsu = j.Id, from = from, dir = dir, speed = v.speed, range = range, size = v.size })
		Core.spawnProjectile(cast, {
			origin = from, dir = dir, speed = v.speed, range = range, radius = v.size / 2, damage = v.damage * cast.dmgScale, splash = v.splash,
			knockback = v.knockback, ground = true, height = v.size, explodeAtEnd = true, visual = blank(0.2),
			ink = function(P, pos, target) show(pos, "end", { id = n, jutsu = j.Id, at = met(P, pos, target), dir = P.dir, hit = target ~= nil }) end,
		})
	end

	-- KuraiClanJutsu 2026-12-25. RAI: a stamp that hits everybody round him
	function Moves.Tread(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, "LightningStomp")
		if not arm then return end
		arm.go(0.3, 0.35)
		local pos = Core.groundAt(root.Position)
		-- KuraiTreadFern 2026-12-26: first who it strikes, so everybody sees it (ends), then the blow
		local struck, ends = {}, {}
		for _, c in foes(char, pos, v.radius) do
			local r = c.HumanoidRootPart
			-- it runs over the ground: who is high in the air is out of it
			if r.Position.Y - pos.Y < 9 and not Core.behindStone(pos + Vector3.new(0, 2, 0), c) then
				table.insert(struck, c)
				table.insert(ends, r.Position)
			end
		end
		show(pos, "hit", { jutsu = j.Id, at = pos, radius = v.radius, ends = ends })
		for _, c in struck do Core.applyHit(cast, c, v.damage * cast.dmgScale, { from = pos, knockback = v.knockback, stun = v.stun }) end
	end

	-- RAI: straight through everybody in front of him; walls, houses and other people's jutsu walls stop him
	local solidParams
	function Moves.Ram(cast, j)
		local v, char, Core = j.Values, cast.ctx.character, K.core()
		local arm, root = begin(cast, j, "Lariat")
		if not arm then return end
		local from = root.Position
		local dir = (cast.ctx.aim - from) * FLAT
		dir = dir.Magnitude > 1 and dir.Unit or (root.CFrame.LookVector * FLAT).Unit
		local far = v.range
		-- at the knee, at the chest and over the head, so he does not end up in a fence or under a roof beam
		for _, h in { -1.6, 0.5, 2 } do
			local hit = workspace:Raycast(from + Vector3.new(0, h, 0), dir * (v.range + 2), Core.rayParams())
			if hit then far = math.min(far, hit.Distance - 2.5) end
			if not solidParams then
				solidParams = RaycastParams.new()
				solidParams.FilterType = Enum.RaycastFilterType.Include
			end
			solidParams.FilterDescendantsInstances = { Core.defFolder() }
			local wall = workspace:Raycast(from + Vector3.new(0, h, 0), dir * (v.range + 2), solidParams)
			if wall and wall.Instance.CanCollide then far = math.min(far, wall.Distance - 2.5) end
		end
		far = math.max(far, 0)
		-- the end lies on the ground, but he does not climb a cliff or jump into a hole
		local high = from.Y - Core.groundAt(from).Y
		local to = from + dir * far
		local floor = Core.groundAt(to)
		if math.abs(floor.Y + high - from.Y) < 7 then to = Vector3.new(to.X, floor.Y + high, to.Z) end
		local struck, ends = {}, {}
		for _, c in foes(char, from + dir * far / 2, far / 2 + v.width + 6) do
			local at = c.HumanoidRootPart.Position
			local along = (at - from):Dot(dir)
			if along > -1 and along < far + 4 and ((at - from - dir * along) * FLAT).Magnitude <= v.width and math.abs(at.Y - from.Y) < 7 then
				table.insert(struck, c)
				table.insert(ends, at)
			end
		end
		root.CFrame = CFrame.lookAt(to, to + dir)
		root.AssemblyLinearVelocity = Vector3.zero
		show(from, "hit", { jutsu = j.Id, from = from, to = to, ends = ends })
		for _, c in struck do Core.applyHit(cast, c, v.damage * cast.dmgScale, { from = from, knockback = v.knockback, stun = v.stun }) end
		arm.go(0.35, 0.35)
	end
end
