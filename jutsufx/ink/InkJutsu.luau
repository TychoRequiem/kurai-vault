-- KuraiInkJutsu 2026-12-23: the basic elemental jutsu, made new. One clear move each. Server: who is hit, when, how hard.
-- What it looks like is drawn on every client by ReplicatedStorage.Kurai.InkView (remote Kurai.Remotes.Ink).
-- Core = the hit, projectile and defence rules shared with the rest of combat (from Abilities.Jutsu).
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Debris = game:GetService("Debris")

local Ink = {}
local Core
local FAR = 260
local rng = Random.new()

local function show(pos, what, data)
	local remote = ReplicatedStorage.Kurai.Remotes:FindFirstChild("Ink")
	if not remote then return end
	for _, p in game.Players:GetPlayers() do
		local r = p.Character and p.Character:FindFirstChild("HumanoidRootPart")
		if not r or (r.Position - pos).Magnitude < FAR then remote:FireClient(p, what, data) end
	end
end

local function blank(size)
	local p = Instance.new("Part")
	p.Name = "KuraiInk"
	p.Size, p.Transparency = Vector3.one * size, 1
	p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, false
	return p
end

local uid = 0
local function id()
	uid += 1
	return uid
end

local function still(char) return Core.alive(char) and not Core.stunnedNow(char) end

local function turnTo(char, aim)
	local root = char.HumanoidRootPart
	local d = Vector3.new(aim.X - root.Position.X, 0, aim.Z - root.Position.Z)
	if d.Magnitude > 1 then root.CFrame = CFrame.lookAt(root.Position, root.Position + d) end
end

-- KuraiHitPoint 2026-12-23: a hit is found after the whole server step, so P.pos can lie behind whoever was hit. Shown is the point
-- on that step just before the body. Only the picture: damage, range and splash still use P.pos.
local function met(P, pos, target)
	local r = target and target:FindFirstChild("HumanoidRootPart")
	local way = r and P.prev and pos - P.prev
	if not way or way.Magnitude < 0.01 then return pos end
	return P.prev + way.Unit * math.clamp((r.Position - P.prev):Dot(way.Unit) - 1, 0, way.Magnitude)
end

-- something that flies; the clients fly their own picture of it and are told where it ended
local function fly(cast, j, dir, from, extra)
	local n = id()
	local v = j.Values
	local data = { id = n, jutsu = j.Id, from = from, dir = dir, speed = v.speed, range = v.range, size = v.size }
	for k, x in extra or {} do data[k] = x end
	show(from, "fly", data)
	return Core.spawnProjectile(cast, {
		origin = from, dir = dir, speed = v.speed, range = v.range, radius = v.size / 2, damage = v.damage * cast.dmgScale,
		splash = v.splash or 0, pierce = v.pierce, knockback = v.knockback, ground = v.ground, height = v.ground and v.size or nil,
		homing = v.homing, explodeAtEnd = v.splash ~= nil, visual = blank(0.2),
		ink = function(P, pos, target) show(pos, "end", { id = n, jutsu = j.Id, at = met(P, pos, target), dir = P.dir, hit = target ~= nil, size = v.size }) end,
		inkHit = v.pierce and function(P, target)
			local r = target:FindFirstChild("HumanoidRootPart")
			if r then show(r.Position, "hit", { jutsu = j.Id, at = r.Position, dir = P.dir }) end
		end or nil,
	})
end

local Moves = {}

-- FIRE  a breath held for a moment, then one great ball
function Moves.Fireball(cast, j)
	local char = cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "BreathAnimHand", 0.9)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = j.Values.wind })
	task.wait(j.Values.wind)
	if not still(char) then return end
	local root = char.HumanoidRootPart
	local from = root.Position + root.CFrame.LookVector * (j.Values.size / 2 + 1.5) + Vector3.new(0, 1.2, 0)
	fly(cast, j, Core.aimDir(char, cast.ctx.aim, from), from)
end

-- FIRE  a few small ones out of one breath: the first straight at the aim, the others a little to either side
function Moves.Volley(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "BreathAnimHand", 0.9)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	task.wait(v.wind)
	for k, side in { 0, -1, 1 } do
		if not still(char) then return end
		local root = char.HumanoidRootPart
		local from = root.Position + root.CFrame.LookVector * (v.size / 2 + 1.5) + Vector3.new(0, 1.2, 0)
		fly(cast, j, CFrame.Angles(0, math.rad(v.fan * side), 0) * Core.aimDir(char, cast.ctx.aim, from), from)
		if k < 3 then task.wait(v.gap) end
	end
end

-- WIND  one wide stroke that goes through whoever stands in it
function Moves.Blade(cast, j)
	local char = cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, j.Values.anim or "ReleaseThrow", 0.55)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = j.Values.wind })
	task.wait(j.Values.wind)
	if not still(char) then return end
	local root = char.HumanoidRootPart
	local from = root.Position + root.CFrame.LookVector * 2.5 + Vector3.new(0, 0.4, 0)
	fly(cast, j, Core.aimDir(char, cast.ctx.aim, from), from)
end

-- LIGHTNING  a mark on the ground, then the strike
function Moves.Strike(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "ReleaseRaise", 0.7)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	local pos = Core.placeAt(cast, v.range)
	local n = id()
	show(pos, "strike", { id = n, jutsu = j.Id, at = pos, wait = v.wind, radius = v.radius })
	-- KuraiInkJutsu 2026-12-24: whoever is hit while calling it loses it, like every other jutsu; the clients put it out as well
	local t = 0
	while t < v.wind and still(char) do t += task.wait() end
	if not still(char) then
		show(pos, "end", { id = n, jutsu = j.Id, at = pos })
		return
	end
	Core.splashHit(cast, pos + Vector3.new(0, 2, 0), v.radius, v.damage * cast.dmgScale, {}, pos)
end

-- LIGHTNING  one bolt out of the hand that splits towards up to three who stand close together, near the aim. Each of them is hit once.
-- The picture waits for the real hits (a few hundredths), so it always ends where the bolt truly ended: a body, a wall, someone's stone.
function Moves.Fork(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "ReleaseThrow", 0.55)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	task.wait(v.wind)
	if not still(char) then return end
	local root = char.HumanoidRootPart
	local from = root.Position + root.CFrame.LookVector * 1.5 + Vector3.new(0, 0.6, 0)
	local dir = Core.aimDir(char, cast.ctx.aim, from)
	local found = {}
	for _, c in workspace.Alive:GetChildren() do
		local r = c ~= char and Core.alive(c) and c.HumanoidRootPart
		local to = r and r.Position - from
		if to and to.Magnitude < v.range and to.Magnitude > 0.5 and dir:Angle(to) < math.rad(v.fan) and Core.nearestEnemy(char, r.Position, 1) == c then
			table.insert(found, { at = r.Position, off = dir:Angle(to) })
		end
	end
	table.sort(found, function(a, b) return a.off < b.off end)
	local ends, left, struck = {}, 0, {}
	for _, t in found do
		if #ends < 3 and (t.at - found[1].at).Magnitude < v.near then
			local n = #ends + 1
			ends[n] = { at = t.at }
			left += 1
			local P = Core.spawnProjectile(cast, {
				origin = from, dir = t.at - from, speed = v.speed, range = (t.at - from).Magnitude + 2, radius = v.size / 2, damage = v.damage * cast.dmgScale,
				explodeAtEnd = true, knockback = v.knockback, visual = blank(0.2),
				ink = function(P, pos, target)
					ends[n] = { at = met(P, pos, target), hit = target ~= nil }
					left -= 1
				end,
			})
			P.hit = struck
		end
	end
	local t = 0
	while left > 0 and t < 0.35 do t += task.wait() end
	-- never fewer than two ends: the loose ones only go through the air
	local ahead = ends[1] and ends[1].at - from or dir * v.range * 0.6
	for _, side in #ends == 0 and { -1, 1 } or #ends == 1 and { rng:NextInteger(0, 1) * 2 - 1 } or {} do
		local way = CFrame.Angles(0, math.rad(rng:NextNumber(13, 18) * side), 0) * ahead * rng:NextNumber(0.75, 0.9)
		local solid = workspace:Raycast(from, way, Core.rayParams())
		table.insert(ends, { at = solid and solid.Position or from + way })
	end
	show(from, "hit", { jutsu = j.Id, char = char, from = from, ends = ends })
end

-- WATER  a wave that rolls over the ground, takes everyone along that it meets, and breaks
function Moves.Wave(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, v.anim or "ReleasePush", 0.8)
	show(char.HumanoidRootPart.Position, "charge", { jutsu = j.Id, char = char, time = v.wind })
	task.wait(v.wind)
	if not still(char) then return end
	local root = char.HumanoidRootPart
	local dir = root.CFrame.LookVector * Vector3.new(1, 0, 1)
	dir = dir.Magnitude > 0.1 and dir.Unit or Vector3.zAxis
	local from = Core.groundAt(root.Position + dir * 4.5)
	-- houses and cliffs stop it
	local solid = workspace:Raycast(root.Position + Vector3.new(0, 1.5, 0), dir * (v.range + 4.5), Core.rayParams())
	local range = solid and math.max(4, solid.Distance - (v.short or 6)) or v.range
	local n = id()
	show(from, "fly", { id = n, jutsu = j.Id, from = from, dir = dir, speed = v.speed, range = range, width = v.width, height = v.height })
	Core.spawnProjectile(cast, {
		origin = from, dir = dir, speed = v.speed, range = range, radius = v.width / 2 - 1.5, damage = v.damage * cast.dmgScale,
		pierce = true, knockback = v.knockback, ground = true, height = 5, visual = blank(0.2),
		ink = function(P, pos) show(pos, "end", { id = n, jutsu = j.Id, at = pos, dir = P.dir }) end,
		inkHit = function(P, target)
			local r = target:FindFirstChild("HumanoidRootPart")
			if r then show(r.Position, "hit", { jutsu = j.Id, at = r.Position, dir = P.dir }) end
		end,
	})
end
-- EARTH  stone comes up out of the ground: cover that stops people and jutsu
function Moves.Rampart(cast, j)
	local v, char = j.Values, cast.ctx.character
	turnTo(char, cast.ctx.aim)
	Core.playAnim(char, "ReleaseGroundSlam", 0.7)
	local pos, root = Core.placeAt(cast, v.range)
	local face = Vector3.new(root.Position.X - pos.X, 0, root.Position.Z - pos.Z)
	face = face.Magnitude > 0.1 and face.Unit or -root.CFrame.LookVector
	local base = CFrame.lookAt(pos, pos + face)
	local n = id()
	show(pos, "rise", { id = n, jutsu = j.Id, at = base, from = root.Position, width = v.width, height = v.height, wait = v.wind, time = v.duration })
	task.wait(v.wind)
	if not Core.alive(char) then return end
	local size = Vector3.new(v.width, v.height, v.thick)
	local wall = blank(1)
	wall.Name = "KuraiWall"
	wall.Size = size
	wall.CFrame = base * CFrame.new(0, v.height / 2 - 0.5, 0)
	wall.CanCollide, wall.CanQuery = true, true
	wall.Parent = Core.defFolder()
	-- whoever stands on the spot is thrown aside by the stone
	Core.splashHit(cast, pos + Vector3.new(0, 2, 0), v.radius, v.damage * cast.dmgScale, {}, pos + face * -3)
	local D = Core.addDefence(cast, { kind = "wall", visual = wall, cf = wall.CFrame, size = size, hp = v.hp, duration = v.duration, radius = v.width / 2 })
	local full = v.hp
	D.inkHit = function(at) show(pos, "chip", { id = n, at = at, left = math.clamp(D.hp / full, 0, 1) }) end
	D.crumble = function()
		show(pos, "fall", { id = n })
		wall.CanCollide, wall.CanQuery = false, false
		Debris:AddItem(wall, 0.5)
	end
end

function Ink.run(cast, jutsu, core)
	Core = core
	local move = Moves[jutsu.Move]
	if not move then
		warn("[Kurai InkJutsu] no move for", jutsu.Id)
		return
	end
	cast.label = "Kurai " .. jutsu.Id
	move(cast, jutsu)
end

-- a try while practising: a flicker in the hands
function Ink.flicker(char, jutsu)
	local root = char:FindFirstChild("HumanoidRootPart")
	if root then show(root.Position, "flicker", { jutsu = jutsu.Id, char = char }) end
end

return Ink
