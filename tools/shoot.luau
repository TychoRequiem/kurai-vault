-- Kurai photo round (2026-12-23). Edit only, reads the map, changes nothing in it. Works with tools/shoot.ps1 on one clock.
-- First call: run this whole file once per Studio session; it returns the number of pictures.
-- After that per batch: return _G.KuraiShoot(first, count)   -> "startMs first count"; then run shoot.ps1 with those numbers.
-- Pictures: buildings and big things 4 sides + above, rooms 4 directions, every kind of small prop 2 sides,
-- and every patch of ground with anything on it from 2 directions, so every placement is seen at least twice.
local PLACES = {
	[108793610032865] = { name = "Leaf", roots = { workspace.KuraiRegions }, extra = { "TrainingBoard", "MissionBoard", "Train", "MineStuff", "Shops", "PublicKitchens" } },
	[98054327347819] = { name = "Sand", roots = { workspace:FindFirstChild("KuraiRegions") }, extra = { "TrainingBoard", "MissionBoard", "Train", "MineStuff", "Shops", "PublicKitchens" } },
	[118521070278340] = { name = "Mist", roots = { workspace:FindFirstChild("KuraiMist") }, extra = { "TrainingBoard", "MissionBoard", "Train", "MineStuff", "Shops", "PublicKitchens" } },
}
local place = assert(PLACES[game.PlaceId], "not a village")
local INTERVAL, DELAY = 1.1, 6 -- seconds per picture, seconds before the first
local SKIP = { Collision = 1, DetailCollision = 1, NoClimbEdge = 1, Edge = 1, Edges = 1, Markers = 1, Lights = 1, watermist = 1, far = 1, AcademySeats = 1 }
-- seen by patch only: long rows and planting
local PATCH_ONLY = { Walls = 1, Ground = 1, ground = 1, Nature = 1, Greenery = 1, Outskirts = 1, Forest = 1, forest = 1, shore = 1, edge = 1, tops = 1, Paths = 1, WallGreen = 1, Cliffs = 1, Bamboo = 1, Trees = 1, Floor = 1, Rocks = 1, GateSquare = 1, BeyondExit = 1 }

local function seen(p) return p:IsA("BasePart") and p.Transparency < 0.95 end
local function bounds(x)
	local lo, hi, n = Vector3.one * math.huge, -Vector3.one * math.huge, 0
	local function add(p)
		if not seen(p) then return end
		n += 1
		local c, s = p.CFrame, p.Size / 2
		local e = Vector3.new(
			math.abs(c.RightVector.X) * s.X + math.abs(c.UpVector.X) * s.Y + math.abs(c.LookVector.X) * s.Z,
			math.abs(c.RightVector.Y) * s.X + math.abs(c.UpVector.Y) * s.Y + math.abs(c.LookVector.Y) * s.Z,
			math.abs(c.RightVector.Z) * s.X + math.abs(c.UpVector.Z) * s.Y + math.abs(c.LookVector.Z) * s.Z)
		lo, hi = lo:Min(p.Position - e), hi:Max(p.Position + e)
	end
	add(x)
	for _, d in x:GetDescendants() do add(d) end
	if n > 0 then return (lo + hi) / 2, hi - lo end
	return nil
end

-- rays stop on what you can see, not on invisible collision
local function ray(from, dir)
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	local out = {}
	for _ = 1, 12 do
		params.FilterDescendantsInstances = out
		local hit = workspace:Raycast(from, dir, params)
		if not hit then return nil end
		if hit.Instance:IsA("Terrain") or seen(hit.Instance) then return hit end
		table.insert(out, hit.Instance)
	end
	return nil
end

local shots = {} -- { camera position, look at, label, field of view }
local function shot(from, to, label, fov) table.insert(shots, { from, to, label, fov or 60 }) end

-- The camera may never stand inside or right against another part (owner, 2026-12-23).
-- Leaves and cloth often have CanQuery off, so rays go straight through them: those are kept in a grid and tested by shape.
local soft, GRID = {}, 24
for _, root in { workspace } do
	for i, p in root:GetDescendants() do
		if i % 20000 == 0 then task.wait() end
		if p:IsA("BasePart") and not p:IsA("Terrain") and not p.CanQuery and seen(p) and p.Size.Magnitude > 1.5 and p.Size.Magnitude < 160 then
			local r = p.Size.Magnitude / 2
			for x = math.floor((p.Position.X - r) / GRID), math.floor((p.Position.X + r) / GRID) do
				for z = math.floor((p.Position.Z - r) / GRID), math.floor((p.Position.Z + r) / GRID) do
					local key = x .. "|" .. z
					soft[key] = soft[key] or {}
					table.insert(soft[key], p)
				end
			end
		end
	end
end
local function inSoft(at, margin)
	for _, p in soft[math.floor(at.X / GRID) .. "|" .. math.floor(at.Z / GRID)] or {} do
		local o, h = p.CFrame:PointToObjectSpace(at), p.Size / 2
		if (o.X / (h.X + margin)) ^ 2 + (o.Y / (h.Y + margin)) ^ 2 + (o.Z / (h.Z + margin)) ^ 2 < 1.15 then return true end
	end
	return false
end
local SIX = { Vector3.xAxis, -Vector3.xAxis, Vector3.yAxis, -Vector3.yAxis, Vector3.zAxis, -Vector3.zAxis }
local function roomFor(from, to, indoors)
	if inSoft(from, 1.5) then return false end
	for _, d in SIX do if ray(from, d * 1.8) then return false end end
	-- inside a solid thing a ray up finds nothing, while a ray from the sky down does meet something above the camera
	if not indoors then
		local sky = ray(from + Vector3.new(0, 120, 0), Vector3.new(0, -119, 0))
		if sky and not ray(from, Vector3.new(0, 119, 0)) then return false end
	end
	-- nothing right in front of the lens, over the width of the picture
	local look = CFrame.lookAt(from, to)
	local near = math.min(5, (to - from).Magnitude * 0.4)
	for _, a in { { 0, 0 }, { 16, 0 }, { -16, 0 }, { 0, 10 }, { 0, -10 } } do
		local dir = (look * CFrame.Angles(math.rad(a[2]), math.rad(a[1]), 0)).LookVector
		if ray(from, dir * near) then return false end
		for _, s in { 0.5, 1, 1.7 } do if inSoft(from + dir * near * s, 0.3) then return false end end
	end
	return true
end

-- under the ground: something of the terrain (earth or water) lies above the camera
local earth = RaycastParams.new()
earth.FilterType = Enum.RaycastFilterType.Include
earth.FilterDescendantsInstances = { workspace.Terrain }
local function buried(from) return workspace:Raycast(from + Vector3.new(0, 400, 0), Vector3.new(0, -399, 0), earth) ~= nil end
local redo = {} -- numbers that got a better spot than in the first version of the list

-- a free spot around a target: turns and climbs until the camera has room and nothing stands in between
local skipped = 0
local function around(target, distance, yaw, label, first, own)
	local old
	for _, part in { 1, 0.7, 0.5 } do
		for _, pitch in { first or 14, 28, 45, 62 } do
			for _, turn in { 0, 18, -18, 36, -36 } do
				local dir = CFrame.Angles(0, math.rad(yaw + turn), 0) * Vector3.zAxis
				dir = Vector3.new(dir.X * math.cos(math.rad(pitch)), math.sin(math.rad(pitch)), dir.Z * math.cos(math.rad(pitch)))
				local from = target + dir * distance * part
				local hit = ray(from, target - from)
				local free = not hit or (own and hit.Instance:IsDescendantOf(own)) or (hit.Position - target).Magnitude < distance * 0.45
				if free and roomFor(from, target) then
					if not buried(from) then
						shot(from, target, label, part == 1 and 60 or 80)
						if old then table.insert(redo, #shots) end
						return
					end
					old = old or { from, target, label .. "  NO FREE SPOT", part == 1 and 60 or 80 }
				end
			end
		end
	end
	if old then table.insert(shots, old) return end -- keeps the numbers the same
	skipped += 1
end
local function where(c) return string.format("%d,%d,%d", c.X, c.Y, c.Z) end
local kinds, cells, bigs = {}, {}, {}
local home -- true while inside the village itself; the woods and roads around it get wider patches
local function cell(c, size, group)
	local key = math.floor(c.X / size) .. "|" .. math.floor(c.Z / size) .. "|" .. size
	local e = cells[key]
	if not e then e = { sum = Vector3.zero, n = 0, size = size, groups = {} } cells[key] = e end
	e.sum += c e.n += 1 e.groups[group] = true
end

local function unit(x, group)
	local c, s = bounds(x)
	if not c then return end
	local wide = math.max(s.X, s.Z)
	local label = group .. "." .. x.Name .. "  " .. where(c)
	if wide > 220 then return end
	local large = not PATCH_ONLY[group] and (wide > 13 or s.Y > 15)
	if large then bigs[x.Name] = (bigs[x.Name] or 0) + 1 end
	if large and (home or bigs[x.Name] <= 2) then
		local full = bigs[x.Name] <= 2
		local d = math.max(wide * 1.15, s.Y * 1.35, 14)
		for k, yaw in full and { 35, 125, 215, 305 } or { 35, 215 } do around(c, d, yaw, label .. "  side " .. k, 12, x) end
		if full then
			local top = c + Vector3.new(0.1, math.max(wide * 1.1, 18) + s.Y / 2, 0.1)
			if roomFor(top, c) then shot(top, c, label .. "  above") end
		end
		-- a room: floor and roof, and free space around the middle
		local eye = Vector3.new(c.X, c.Y - s.Y / 2 + 6.5, c.Z)
		local up, down = ray(eye, Vector3.new(0, 40, 0)), ray(eye, Vector3.new(0, -12, 0))
		if full and up and down and roomFor(eye, eye + Vector3.zAxis * 4, true) then
			local open = 0
			for a = 0, 315, 45 do
				local hit = ray(eye, CFrame.Angles(0, math.rad(a), 0).LookVector * 60)
				if hit and hit.Distance > 5 then open += 1 end
			end
			if open >= 5 then
				for a = 0, 270, 90 do shot(eye, eye + CFrame.Angles(0, math.rad(a + 20), 0).LookVector * 10 - Vector3.yAxis, label .. "  inside " .. a, 85) end
			end
		end
	else
		if not PATCH_ONLY[group] then
			kinds[x.Name] = (kinds[x.Name] or 0) + 1
			if kinds[x.Name] == 1 then
				for k, yaw in { 30, 210 } do around(c, math.max(wide * 1.7, s.Y * 1.7, 7), yaw, label .. "  kind " .. k, 16, x) end
			end
		end
		cell(c, (group == "Forest" or group == "forest" or group == "Bamboo" or group == "Trees" or group == "Cliffs" or group == "edge" or group == "tops") and 150 or home and 45 or 110, group)
	end
end

for _, root in place.roots do
	local groups = place.name == "Mist" and { root } or root:GetChildren()
	for _, region in groups do
		home = place.name ~= "Leaf" or region.Name == "Leaf"
		for _, group in region:GetChildren() do
			if not SKIP[group.Name] then
				if #group:GetChildren() == 0 then unit(group, region.Name)
				else for i, x in group:GetChildren() do unit(x, group.Name) if i % 40 == 0 then task.wait() end end end
			end
		end
	end
end
home = true
-- working things (boards, trainings, shops): only those standing inside this village
local mid, count = Vector3.zero, 0
for _, e in cells do mid += e.sum / e.n count += 1 end
mid /= math.max(count, 1)
for _, name in place.extra do
	local f = workspace:FindFirstChild(name)
	for _, x in f and f:GetChildren() or {} do
		local parts = x:IsA("Folder") and x:GetChildren() or { x }
		for _, y in parts do
			local c = bounds(y)
			if c and (c - mid).Magnitude < 700 then unit(y, name) end
		end
	end
end
-- every patch, from two opposite sides
for _, e in cells do
	local c, list = e.sum / e.n, {}
	for g in e.groups do table.insert(list, g) end
	for k, yaw in { 60, 240 } do around(c + Vector3.new(0, 2, 0), e.size * 0.95, yaw, "patch " .. where(c) .. "  " .. table.concat(list, ","):sub(1, 60) .. "  way " .. k, 24) end
end

function _G.KuraiShoot(first, many)
	many = math.min(many, #shots - first + 1)
	assert(many > 0, "no pictures left")
	local cam, sg = workspace.CurrentCamera, game:GetService("StarterGui")
	local oldFov, oldGui = cam.FieldOfView, sg.ShowDevelopmentGui
	local gui = Instance.new("ScreenGui")
	gui.Name, gui.Archivable, gui.DisplayOrder = "KuraiShootLabel", false, 9999
	local text = Instance.new("TextLabel")
	text.Size, text.Position = UDim2.new(1, 0, 0, 34), UDim2.new(0, 0, 0, 0)
	text.BackgroundColor3, text.TextColor3, text.TextSize, text.Font = Color3.new(0, 0, 0), Color3.new(1, 1, 1), 24, Enum.Font.SourceSansBold
	text.TextXAlignment, text.Parent = Enum.TextXAlignment.Left, gui
	gui.Parent = game:GetService("CoreGui")
	sg.ShowDevelopmentGui = false
	_G.KuraiShootRun = (_G.KuraiShootRun or 0) + 1 -- a new batch stops the one before
	local run = _G.KuraiShootRun
	local start = DateTime.now().UnixTimestampMillis + DELAY * 1000
	task.spawn(function()
		local ok, err = pcall(function()
			for i = 0, many - 1 do
				local s = shots[first + i]
				while DateTime.now().UnixTimestampMillis < start + i * INTERVAL * 1000 do task.wait() end
				if _G.KuraiShootRun ~= run then break end
				cam.CameraType = Enum.CameraType.Scriptable
				cam.FieldOfView = s[4]
				cam.CFrame = CFrame.lookAt(s[1], s[2])
				text.Text = string.format("  %d  %s", first + i, s[3])
			end
			task.wait(INTERVAL)
		end)
		gui:Destroy()
		sg.ShowDevelopmentGui = oldGui
		cam.FieldOfView = oldFov
		cam.CameraType = Enum.CameraType.Fixed
		if not ok then warn("[KuraiShoot]", err) end
	end)
	return start .. " " .. first .. " " .. many
end
local big = 0
for _, s in shots do if s[3]:find("side 1") then big += 1 end end
return place.name .. ": " .. #shots .. " pictures, " .. big .. " big things, " .. count .. " patches, " .. skipped .. " views without a free camera spot; better spot now: " .. table.concat(redo, " ")
