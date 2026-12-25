-- speed_2026-12-23 (round 2, measures 4 + 6 only). Leaf and Sand, Edit. Run once per Studio session, then call:
--   _G.KuraiSpeed("snap") | ("dry"|"apply"|"undo", "Leaf.Dressing" or nil) | ("check")
-- SHADOW: CastShadow off on parts under 2 studs and kerbs. COLLISION: Box on meshes with CanCollide, CanQuery and CanTouch all off.
-- Undo list: ServerStorage["KuraiSpeedUndo_2026-12-23"], one folder per "Property=old value" with ObjectValues. Nothing is left on the parts.
local ROOT = assert(({ [108793610032865] = "KuraiRegions", [98054327347819] = "KuraiRegions" })[game.PlaceId], "not Leaf or Sand")
local root = workspace[ROOT]
local CS = game:GetService("CollectionService")
local SS = game:GetService("ServerStorage")
local LIST = "KuraiSpeedUndo_2026-12-23"
local SMALL = 2

local bad = {}
for _, w in { "antenna", "ore", "mine", "training", "board", "shop", "door", "gate", "spawn", "mission", "seat", "marker", "collision", "col", "litter", "bank", "hearth", "campfire", "npc", "click", "interactive", "plot", "parkour" } do bad[w] = true end
local function badName(name)
	for w in name:gsub("(%l)(%u)", "%1 %2"):lower():gmatch("%a+") do
		if bad[w] or bad[(w:gsub("s$", ""))] then return true end
	end
	return false
end
local n = 0
local function step()
	n += 1
	if n % 1500 == 0 then task.wait() end
end

local function guard()
	local live, memo = {}, {}
	for _, d in root:GetDescendants() do
		step()
		if d:IsA("ClickDetector") or d:IsA("ProximityPrompt") or d:IsA("TouchTransmitter") or d:IsA("LuaSourceContainer") or d:IsA("Humanoid") or d:IsA("DragDetector") or d:IsA("Seat") or d:IsA("JointInstance") then
			local m = d:FindFirstAncestorWhichIsA("Model")
			if m and m ~= root and m:IsDescendantOf(root) then live[m] = true end
			if d.Parent ~= root then live[d.Parent] = true end
		end
	end
	local function g(i)
		if i == root then return false end
		if memo[i] == nil then
			memo[i] = live[i] == true or badName(i.Name) or CS:HasTag(i, "KuraiSway") or CS:HasTag(i, "KuraiBird") or g(i.Parent)
		end
		return memo[i]
	end
	return g
end

local function area(only)
	local a = root
	if only then
		for w in only:gmatch("[^%.]+") do a = assert(a:FindFirstChild(w), "no " .. w) end
	end
	return a
end

local function wants(d, guarded) -- the wanted changes for one part
	if not d:IsA("BasePart") or not d.Anchored or guarded(d) then return false, false end
	local s = d.Size
	local sh = d.Transparency < 1 and d.CastShadow and (math.max(s.X, s.Y, s.Z) < SMALL or (d.Name == "Kerb" and math.min(s.X, s.Y, s.Z) < 1.5))
	local co = d.ClassName == "MeshPart" and not d.CanCollide and not d.CanQuery and not d.CanTouch and d.CollisionFidelity ~= Enum.CollisionFidelity.Box
	return sh, co
end

local function put(prop, old, part)
	local list = SS:FindFirstChild(LIST) or Instance.new("Folder")
	list.Name = LIST
	list.Parent = SS
	local key = prop .. "=" .. old
	local f = list:FindFirstChild(key) or Instance.new("Folder")
	f.Name = key
	f.Parent = list
	local v = Instance.new("ObjectValue")
	v.Name = part.Name
	v.Value = part
	v.Parent = f
end

local PROPS = { "CFrame", "Size", "Transparency", "CanCollide", "CanQuery", "CanTouch", "Anchored", "Color", "Material", "CastShadow", "CollisionFidelity", "RenderFidelity", "MeshId" }
local snap

local function rays()
	local out = {}
	for i, p in snap.points do
		if i % 50 == 0 then task.wait() end
		for _, dir in { Vector3.new(0, -40, 0), Vector3.new(45, 0, 0), Vector3.new(0, 0, 45) } do
			local h = workspace:Raycast(p, dir)
			table.insert(out, h and { h.Instance, h.Position } or false)
		end
	end
	return out
end

local M = {}
function M.snap()
	snap = { parts = {}, count = 0, points = {} }
	local cand = {}
	for _, d in workspace:GetDescendants() do
		step()
		if d:IsA("BasePart") and not d:IsA("Terrain") then
			local t = {}
			for i, p in PROPS do
				if i <= 10 or d:IsA("MeshPart") then t[i] = d[p] end
			end
			snap.parts[d] = t
			snap.count += 1
			if d:IsDescendantOf(root) then
				local l = d:GetFullName():lower()
				if l:find("path") or l:find("ground") or l:find("street") or l:find("stair") or l:find("step") then table.insert(cand, d) end
			end
		end
	end
	local special = 0
	for _, d in root:GetDescendants() do
		if d:IsA("BasePart") and (d.Name:find("^Shop_") or d.Name:find("^Spawn") or d.Name:find("^NPC_") or d.Name:find("^Exit") or d.Name:lower():find("stair") or d.Name:lower():find("step")) and special < 120 then
			special += 1
			table.insert(snap.points, d.Position + Vector3.new(0.13, 5, 0.17))
		end
	end
	local every = math.max(1, #cand // (300 - special))
	for i = 1, #cand, every do
		if #snap.points >= 300 then break end
		table.insert(snap.points, cand[i].Position + Vector3.new(0.13, 5, 0.17))
	end
	snap.rays = rays()
	return ("snap parts %d, points %d (special %d), rays %d"):format(snap.count, #snap.points, special, #snap.rays)
end

function M.check()
	assert(snap, "no snap")
	local diff, count, new, attr, seen = {}, 0, 0, 0, {}
	for _, d in workspace:GetDescendants() do
		step()
		if d:IsA("BasePart") and not d:IsA("Terrain") then
			count += 1
			local t = snap.parts[d]
			if not t then
				new += 1
			else
				seen[d] = true
				for i, p in PROPS do
					if t[i] ~= nil and d[p] ~= t[i] then diff[p] = (diff[p] or 0) + 1 end
				end
			end
			for k in d:GetAttributes() do
				if k:sub(1, 4) == "spd_" then attr += 1 end
			end
		end
	end
	local gone = 0
	for d in snap.parts do
		if not seen[d] then gone += 1 end
	end
	local r, moved, hits = rays(), 0, 0
	for i, a in snap.rays do
		local b = r[i]
		if a then hits += 1 end
		if (a and true) ~= (b and true) or (a and (a[1] ~= b[1] or (a[2] - b[2]).Magnitude > 0.001)) then moved += 1 end
	end
	local o = { ("check parts %d -> %d, new %d, gone %d, spd attributes %d, rays %d hits %d different %d"):format(snap.count, count, new, gone, attr, #r, hits, moved) }
	for p, c in diff do table.insert(o, "  differs " .. p .. " " .. c) end
	return table.concat(o, "\n")
end

local function run(only, write)
	assert(not game:GetService("RunService"):IsRunning(), "stop the playtest first")
	assert(not write or snap, "snap first")
	local guarded, sh, co, fails = guard(), 0, 0, 0
	local where = {}
	for _, d in area(only):GetDescendants() do
		step()
		local a, b = wants(d, guarded)
		if a then
			sh += 1
			if write then
				put("CastShadow", "true", d)
				d.CastShadow = false
			end
		end
		if b then
			co += 1
			if write then
				local old = d.CollisionFidelity.Name
				local ok = pcall(function() d.CollisionFidelity = Enum.CollisionFidelity.Box end)
				if ok and d.CollisionFidelity == Enum.CollisionFidelity.Box then put("CollisionFidelity", old, d) else fails += 1 end
			end
		end
		if a or b then
			local key = d.Parent.Name
			where[key] = (where[key] or 0) + 1
		end
	end
	return ("%s %s: SHADOW %d COLLISION %d failed %d"):format(write and "apply" or "dry", only or "all", sh, co, fails)
end
function M.dry(only) return run(only, false) end
function M.apply(only) return run(only, true) end

function M.undo(only)
	local list, a, done, lost = assert(SS:FindFirstChild(LIST), "no list"), area(only), 0, 0
	for _, f in list:GetChildren() do
		local prop, old = f.Name:match("^(%w+)=(%w+)$")
		for _, v in f:GetChildren() do
			step()
			local p = v.Value
			if not p then
				lost += 1
			elseif p:IsDescendantOf(a) then
				p[prop] = prop == "CastShadow" and old == "true" or prop ~= "CastShadow" and (Enum :: any)[prop][old]
				v:Destroy()
				done += 1
			end
		end
		if #f:GetChildren() == 0 then f:Destroy() end
	end
	if #list:GetChildren() == 0 then list:Destroy() end
	return ("undo %s: %d back, %d without a part"):format(only or "all", done, lost)
end

_G.KuraiSpeed = function(mode, only) return M[mode](only) end
return "ready"
