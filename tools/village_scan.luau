-- Village scan, read-only. Run in Studio (Edit) through execute_luau; set ROOT to the village's region folder.
-- BARE   visible meshes/parts without texture, SurfaceAppearance or material variant, grouped by mesh
-- FLOAT  parts that touch nothing at all, grouped per object (nearest thing below, gap in studs)
-- SUNK   objects that lie almost completely under the ground
-- DUP    the same mesh or block twice on the same spot (flickers)
-- FLICK  flat block tops on the same height that overlap and look different
local ROOT, LIMIT = workspace.KuraiRegions.Leaf, 40
local out, t0 = {}, os.clock()
local function add(s) out[#out + 1] = s end
local function v(p) return ("(%.0f, %.0f, %.0f)"):format(p.X, p.Y, p.Z) end
local function breathe(i, n) if i % (n or 400) == 0 then task.wait() end end

local parts = {}
for i, d in ROOT:GetDescendants() do
	if d:IsA("BasePart") and d.Transparency < 0.95 then parts[#parts + 1] = d end
	breathe(i, 4000)
end
local function where(d)
	local s, p = d.Name, d.Parent
	while p and p ~= ROOT do s = p.Name .. "." .. s p = p.Parent end
	return s
end

-- BARE
local bare = {}
for i, d in parts do
	local textured = d.MaterialVariant ~= "" or d:FindFirstChildOfClass("SurfaceAppearance") or d:FindFirstChildOfClass("Texture") or d:FindFirstChildOfClass("Decal") or d:FindFirstChildOfClass("SurfaceGui")
	if d:IsA("MeshPart") and d.TextureID ~= "" then textured = true end
	local m = d.Material
	if not textured and m ~= Enum.Material.Glass and m ~= Enum.Material.Neon and math.max(d.Size.X, d.Size.Y, d.Size.Z) > 0.6 then
		local key = (d:IsA("MeshPart") and d.MeshId:match("%d+") or d.ClassName) .. " " .. m.Name
		local b = bare[key] or { n = 0, big = 0 }
		b.n += 1
		local a = d.Size.X * d.Size.Y + d.Size.Y * d.Size.Z + d.Size.X * d.Size.Z
		if a > b.big then b.big, b.s = a, d end
		bare[key] = b
	end
end
local l = {}
for k, b in bare do l[#l + 1] = { k = k, b = b } end
table.sort(l, function(x, y) return x.b.big * math.sqrt(x.b.n) > y.b.big * math.sqrt(y.b.n) end)
add("BARE kinds " .. #l)
for i = 1, math.min(#l, LIMIT) do
	local b = l[i].b
	add(("  %dx %s area %.0f #%s %s %s"):format(b.n, l[i].k, b.big, b.s.Color:ToHex(), where(b.s), v(b.s.Position)))
end

-- FLOAT and SUNK: group touching parts of one object, then look whether anything else touches it
local rp = RaycastParams.new()
rp.FilterType = Enum.RaycastFilterType.Exclude
rp.IgnoreWater = true
local op = OverlapParams.new()
op.FilterType = Enum.RaycastFilterType.Exclude
op.MaxParts = 12
local objs, seen = {}, {}
for _, d in parts do
	local o = d
	while o.Parent ~= ROOT and o.Parent:IsA("Model") do o = o.Parent end
	if not seen[o] then seen[o] = true objs[#objs + 1] = o end
end
local terrain = workspace.Terrain
local function inGround(p) -- is this point inside solid terrain?
	local r = Region3.new(p - Vector3.new(2, 2, 2), p + Vector3.new(2, 2, 2)):ExpandToGrid(4)
	local _, occ = terrain:ReadVoxels(r, 4)
	local s, n = 0, 0
	for x = 1, #occ do for y = 1, #occ[x] do for z = 1, #occ[x][y] do s += occ[x][y][z] n += 1 end end end
	return s / n
end
local floats, sunk = {}, {}
for i, o in objs do
	local cf, size
	if o:IsA("Model") then cf, size = o:GetBoundingBox() else cf, size = o.CFrame, o.Size end
	op.FilterDescendantsInstances = { o }
	rp.FilterDescendantsInstances = { o }
	if size.Magnitude < 160 then
		local touch = false
		for _, h in workspace:GetPartBoundsInBox(cf, size + Vector3.new(0.3, 0.3, 0.3), op) do
			if h.Transparency < 0.95 then touch = true break end
		end
		-- half height of the box in world space
		local r, u, b = cf.RightVector, cf.UpVector, cf.LookVector
		local hy = (math.abs(r.Y) * size.X + math.abs(u.Y) * size.Y + math.abs(b.Y) * size.Z) / 2
		local bottom = cf.Position.Y - hy
		local best = math.huge
		for _, q in { Vector3.zero, r * size.X * 0.35, -r * size.X * 0.35, b * size.Z * 0.35, -b * size.Z * 0.35 } do
			local h = workspace:Raycast(cf.Position + q, Vector3.new(0, -400, 0), rp)
			if h then best = math.min(best, bottom - h.Position.Y) end
		end
		if best > 0.35 and not touch then floats[#floats + 1] = { o, best, cf.Position, size.Magnitude } end
		if best > 0.35 and touch and o:IsA("Model") == false then o = o end
		if size.Y < 40 and inGround(cf.Position + Vector3.new(0, hy, 0)) > 0.85 and inGround(cf.Position) > 0.95 then
			sunk[#sunk + 1] = { o, cf.Position, size.Magnitude }
		end
	end
	breathe(i, 250)
end
local function group(list, title, f)
	add(title .. " " .. #list)
	local g, order = {}, {}
	for _, e in list do
		local k = where(e[1])
		if not g[k] then g[k] = {} order[#order + 1] = k end
		table.insert(g[k], f(e))
	end
	table.sort(order, function(a, b) return #g[a] > #g[b] end)
	for i = 1, math.min(#order, LIMIT) do
		add(("  %dx %s %s"):format(#g[order[i]], order[i], table.concat(g[order[i]], " ", 1, math.min(4, #g[order[i]]))))
	end
end
group(floats, "FLOAT", function(e) return v(e[3]) .. (e[2] == math.huge and "gap ?" or ("gap %.1f"):format(e[2])) end)
group(sunk, "SUNK", function(e) return v(e[2]) .. ("size %.0f"):format(e[3]) end)

-- DUP
local at, dup = {}, {}
for i, d in parts do
	local p = d.Position
	local key = ("%s|%.1f %.1f %.1f|%.1f %.1f %.1f"):format(d:IsA("MeshPart") and d.MeshId or d.ClassName, p.X, p.Y, p.Z, d.Size.X, d.Size.Y, d.Size.Z)
	if at[key] and (at[key].CFrame.LookVector - d.CFrame.LookVector).Magnitude < 0.05 then dup[#dup + 1] = { d, p } else at[key] = d end
	breathe(i, 4000)
end
group(dup, "DUP", function(e) return v(e[2]) end)

-- FLICK
local flat, flick = {}, {}
for _, d in parts do
	if d:IsA("Part") and d.Shape == Enum.PartType.Block and math.abs(d.CFrame.UpVector.Y) > 0.999 then flat[#flat + 1] = d end
end
local fo = OverlapParams.new()
fo.FilterType = Enum.RaycastFilterType.Include
fo.FilterDescendantsInstances = flat
for i, d in flat do
	local top = d.Position.Y + d.Size.Y / 2
	for _, h in workspace:GetPartBoundsInBox(d.CFrame, d.Size - Vector3.new(0.1, 0, 0.1), fo) do
		if h ~= d and math.abs(h.Position.Y + h.Size.Y / 2 - top) < 0.012 and (h.Color ~= d.Color or h.MaterialVariant ~= d.MaterialVariant or h.Material ~= d.Material or true) and h:GetDebugId() < d:GetDebugId() then
			flick[#flick + 1] = { d, d.Position, h }
		end
	end
	breathe(i, 400)
end
group(flick, "FLICK", function(e) return v(e[2]) .. "with " .. e[3].Name end)
add(("parts %d objects %d, %.0f s"):format(#parts, #objs, os.clock() - t0))
return table.concat(out, "\n")
