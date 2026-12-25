-- Run in Studio (Edit) via execute_luau. Set REGION and LIMIT. Read-only: changes nothing.
-- Finds, for one MapExpansion region:
--   CLIP  trees/rocks cutting into structures, and structures cutting into each other
--   GROW  foliage poking into structures (often fine; listed short)
--   FLOAT props whose bottom is more than 1.5 studs above whatever is under them
--   DUP   duplicate parts (same size and place: flickering surfaces)
-- Returns a compact text report (counts + first LIMIT hits per kind, with positions).
local REGION, LIMIT = "RegionNorth", 25

local NATURE = {Trees=1, Rocks=1, Foliage=1}
local IGNORE = {Ground=1, Border=1, Boundary=1, Water=1, Cliffs=1, Paths=1, Connections=1, Life=1}
local region = workspace.MapExpansion[REGION]

-- collect "objects": direct children of nature folders, and models one level under structure folders
local nature, structures = {}, {}
local function addStructures(folder, depth)
	for _, c in ipairs(folder:GetChildren()) do
		if c:IsA("Model") or c:IsA("BasePart") then table.insert(structures, c)
		elseif c:IsA("Folder") and depth < 3 and not IGNORE[c.Name] and not NATURE[c.Name] then addStructures(c, depth + 1) end
	end
end
local function walk(folder, depth)
	for _, c in ipairs(folder:GetChildren()) do
		if NATURE[c.Name] then
			for _, k in ipairs(c:GetChildren()) do table.insert(nature, k) end
		elseif not IGNORE[c.Name] and c:IsA("Folder") then
			if depth < 2 then walk(c, depth + 1) end
			addStructures(c, 0)
		end
	end
end
walk(region, 0)

local function box(o)
	if o:IsA("BasePart") then return o.CFrame, o.Size end
	if o:IsA("Model") then return o:GetBoundingBox() end
	return nil
end
-- part -> structure it belongs to (only structure parts can be hit, see OverlapParams below)
local ownerOf = {}
for i, s in ipairs(structures) do
	if s:IsA("BasePart") then ownerOf[s] = s end
	for _, d in ipairs(s:GetDescendants()) do if d:IsA("BasePart") then ownerOf[d] = s end end
	if i % 200 == 0 then task.wait() end
end
local function owner(part) return ownerOf[part] end

local out = {CLIP = {}, GROW = {}, FLOAT = {}, DUP = {}}
local counts = {CLIP = 0, GROW = 0, FLOAT = 0, DUP = 0}
local function add(kind, s)
	counts[kind] += 1
	if #out[kind] < (kind == "GROW" and 8 or LIMIT) then table.insert(out[kind], s) end
end
local function v(p) return string.format("(%d,%d,%d)", p.X, p.Y, p.Z) end

-- CLIP: nature vs structures, structures vs other structures (part-level check)
local structSet = {}
for _, s in ipairs(structures) do table.insert(structSet, s) end
local op = OverlapParams.new()
op.FilterType = Enum.RaycastFilterType.Include
op.FilterDescendantsInstances = structSet
local seen = {}
local n = 0
local function clipCheck(o)
	local parts = o:IsA("BasePart") and {o} or {}
	if #parts == 0 then for _, d in ipairs(o:GetDescendants()) do if d:IsA("BasePart") and d.Transparency < 0.9 then table.insert(parts, d) end end end
	for _, p in ipairs(parts) do
		if p.Transparency < 0.9 and p.Size.Magnitude > 1 then
			for _, hit in ipairs(workspace:GetPartsInPart(p, op)) do
				local other = owner(hit)
				if other and other ~= o and hit.Transparency < 0.9 and not o:IsAncestorOf(hit) then
					local key = o:GetFullName() .. "|" .. other:GetFullName()
					local rkey = other:GetFullName() .. "|" .. o:GetFullName()
					if not seen[key] and not seen[rkey] then
						seen[key] = true
						add(o.Parent.Name == "Foliage" and "GROW" or "CLIP", o.Name .. " x " .. other.Name .. " at " .. v(p.Position) .. "  [" .. o:GetFullName():gsub("^Workspace%.MapExpansion%.", "") .. "]")
					end
					return
				end
			end
		end
	end
end
for _, o in ipairs(nature) do n += 1 clipCheck(o) if n % 200 == 0 then task.wait() end end
for _, o in ipairs(structures) do n += 1 clipCheck(o) if n % 100 == 0 then task.wait() end end

-- FLOAT: gap under the bottom centre of each object
for _, o in ipairs(nature) do table.insert(structures, o) end
local rp = RaycastParams.new()
rp.FilterType = Enum.RaycastFilterType.Exclude
for i, o in ipairs(structures) do
	local cf, size = box(o)
	-- only props up to 60 studs wide (big builds have foundations in the ground); bridges/piers may span gaps
	if cf and size.Y < 400 and math.max(size.X, size.Z) < 60 and not o.Name:find("Pier") and not o.Name:find("Bridge") and not o.Name:find("Crossing") and not o.Name:find("Truss") then
		local bottom = cf.Position - Vector3.new(0, size.Y / 2, 0)
		rp.FilterDescendantsInstances = {o}
		-- cast from the box centre so a start point inside the ground can't hide the hit
		local hit = workspace:Raycast(cf.Position, Vector3.new(0, -(size.Y / 2 + 60), 0), rp)
		if hit then
			local gap = bottom.Y - hit.Position.Y
			if gap > 1.5 then add("FLOAT", string.format("%s floats %.1f studs at %s", o.Name, gap, v(bottom))) end
		end
	end
	if i % 300 == 0 then task.wait() end
end

-- DUP: identical size and position
local hash = {}
for i, d in ipairs(region:GetDescendants()) do
	if d:IsA("BasePart") and d.Transparency < 0.5 and d.Name ~= "HumanoidRootPart" and not d.Parent:FindFirstChildOfClass("Humanoid") then
		local p, s = d.Position, d.Size
		local k = string.format("%.1f,%.1f,%.1f|%.1f,%.1f,%.1f", p.X, p.Y, p.Z, s.X, s.Y, s.Z)
		if hash[k] then add("DUP", d.Name .. " doubled at " .. v(p) .. " (" .. d.Parent.Name .. ")") else hash[k] = true end
	end
	if i % 5000 == 0 then task.wait() end
end

local lines = {string.format("%s: %d nature objects, %d structures. CLIP %d, GROW %d, FLOAT %d, DUP %d", REGION, #nature, #structures - #nature, counts.CLIP, counts.GROW, counts.FLOAT, counts.DUP)}
for _, kind in ipairs({"CLIP", "GROW", "FLOAT", "DUP"}) do
	table.insert(lines, "== " .. kind .. " (first " .. #out[kind] .. ")")
	for _, s in ipairs(out[kind]) do table.insert(lines, s) end
end
return table.concat(lines, "\n")
