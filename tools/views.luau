-- Run in Studio (Edit) via execute_luau. Set REGION, MAX_VIEWS, INTERVAL, DELAY, SKIP_FIRST below.
-- Builds an overview + a player-height view for each area of a MapExpansion region (camera spots
-- are checked for a clear line of sight), then moves the edit camera through them on a fixed clock
-- (DateTime ms) so tools/capture-series.ps1 captures on the same schedule.
-- StarterGui ScreenGuis are disabled during the run and restored after (backup in attribute KInspectWasEnabled).
-- Returns "startMs|name1;name2;...".
local REGION, MAX_VIEWS, INTERVAL, DELAY, SKIP_FIRST = "RegionNorth", 40, 3, 20, 0

local SKIP = {Ground=1, Border=1, Water=1, Cliffs=1, Paths=1, Trees=1, Foliage=1, Rocks=1, Clutter=1, Life=1, Props=1, Boundary=1, Connections=1, PointsOfInterest=1}
local me = workspace.MapExpansion
local region = me[REGION]
local anchors = {}
local poi = region:FindFirstChild("PointsOfInterest")
if poi then for _, c in ipairs(poi:GetChildren()) do if #c:GetDescendants() > 40 then table.insert(anchors, c) end end end
for _, c in ipairs(region:GetChildren()) do
	if not SKIP[c.Name] and #c:GetDescendants() > 50 then
		-- big area folders (e.g. Northeast's Mistwatch): use their big children as anchors too
		local big = 0
		for _, k in ipairs(c:GetChildren()) do
			if not SKIP[k.Name] and #k:GetDescendants() > 300 then table.insert(anchors, k) big += 1 end
		end
		if big == 0 then table.insert(anchors, c) end
	end
end

local function bounds(inst)
	if inst:IsA("BasePart") then return inst.Position, inst.Size end
	local mn, mx = Vector3.new(math.huge, math.huge, math.huge), Vector3.new(-math.huge, -math.huge, -math.huge)
	local n = 0
	for _, d in ipairs(inst:GetDescendants()) do
		if d:IsA("BasePart") then
			n += 1
			mn, mx = mn:Min(d.Position), mx:Max(d.Position)
			if n > 4000 then break end
		end
	end
	if n == 0 then return nil end
	return (mn + mx) / 2, mx - mn
end

local soft = {me:FindFirstChild("Border")}
for _, r in ipairs(me:GetChildren()) do
	for _, n in ipairs({"Border", "Boundary", "Trees", "Foliage"}) do
		local f = r:FindFirstChild(n) if f then table.insert(soft, f) end
	end
end
local groundParams = RaycastParams.new()
groundParams.FilterType = Enum.RaycastFilterType.Exclude
groundParams.FilterDescendantsInstances = soft
local function groundY(p)
	local hit = workspace:Raycast(p + Vector3.new(0, 1500, 0), Vector3.new(0, -3000, 0), groundParams)
	return hit and hit.Position.Y or p.Y
end
local function clear(from, to, anchor)
	local lp = RaycastParams.new()
	lp.FilterType = Enum.RaycastFilterType.Exclude
	lp.FilterDescendantsInstances = {anchor}
	local hit = workspace:Raycast(from, (to - from) * 0.92, lp)
	return hit == nil
end
local function pick(look, anchor, dist, height, startAng, onGround)
	local best
	for k = 0, 11 do
		local ang = startAng + k * math.pi / 6
		local p = look + Vector3.new(math.cos(ang) * dist, 0, math.sin(ang) * dist)
		p = onGround and Vector3.new(p.X, groundY(p) + height, p.Z) or (p + Vector3.new(0, height, 0))
		best = best or p
		local roomy = #workspace:GetPartBoundsInRadius(p, onGround and 3 or 25) == 0
		if roomy and clear(p, look, anchor) then return p, true end
	end
	return best, false
end

local views, names, used = {}, {}, {}
for i, a in ipairs(anchors) do
	if i > SKIP_FIRST then
		if #views >= MAX_VIEWS then break end
		local c, s = bounds(a)
		if c then
			local e = math.clamp(math.max(s.X, s.Z), 40, 1500)
			local look = Vector3.new(c.X, groundY(c) + 4, c.Z)
			local base = a.Name:gsub("[^%w]", "")
			used[base] = (used[base] or 0) + 1
			if used[base] > 1 then base = base .. used[base] end
			local a0 = math.rad((i * 67) % 360)
			local op, ok1 = pick(look, a, e * 0.7 + 60, e * 1.0 + 140, a0, false)
			table.insert(views, CFrame.lookAt(op, look))
			table.insert(names, base .. "-over" .. (ok1 and "" or "-blocked"))
			local pp, ok2 = pick(look, a, e * 0.45 + 15, 6, a0 + math.pi, true)
			table.insert(views, CFrame.lookAt(pp, look + Vector3.new(0, 2, 0)))
			table.insert(names, base .. "-player" .. (ok2 and "" or "-blocked"))
		end
	end
end

local startMs = DateTime.now().UnixTimestampMillis + DELAY * 1000
local cam = workspace.CurrentCamera
local prevCF = cam.CFrame
local guis = {}
for _, g in ipairs(game:GetService("StarterGui"):GetChildren()) do
	if g:IsA("LayerCollector") and g.Enabled then table.insert(guis, g) end
end
task.spawn(function()
	for _, g in ipairs(guis) do g:SetAttribute("KInspectWasEnabled", true) g.Enabled = false end
	game:GetService("Selection"):Set({})
	for i, cf in ipairs(views) do
		local due = startMs + (i - 1) * INTERVAL * 1000
		while DateTime.now().UnixTimestampMillis < due do task.wait(0.05) end
		cam.CFrame = cf
	end
	task.wait(INTERVAL)
	for _, g in ipairs(guis) do g.Enabled = true g:SetAttribute("KInspectWasEnabled", nil) end
	cam.CFrame = prevCF
end)
return startMs .. "|" .. table.concat(names, ";")
