-- Run in Edit, once per village. _G.OreWrite = false only checks.
-- 1) Sand, Leaf: closes the townspeople's Ground cells under the craft bench, ore buyer and moved lantern; every walk is worked out again first.
-- 2) Sell Ore: hasdaore returns its answer, so somebody without ore hears "No ore, no ryo."
local WRITE = _G.OreWrite
local places = { [108793610032865] = "Leaf", [98054327347819] = "Sand", [118521070278340] = "Mist" }
local place = assert(places[game.PlaceId], "not a village")
assert(not game:GetService("RunService"):IsRunning(), "stop playing first")
local SES, SSS, store, out = game:GetService("ScriptEditorService"), game.ServerScriptService, game.ServerStorage.KuraiCombatOld, { place }
local function norm(s) return (s:gsub("\r\n", "\n")) end
local function backup(name, src)
	local c = Instance.new("ModuleScript")
	c.Name, c.Parent = name, store
	SES:UpdateSourceAsync(c, function() return src end)
	assert(c.Source == src, "backup " .. name)
end
local function once(src, a, b)
	local i, j = src:find(a, 1, true)
	assert(i and not src:find(a, j + 1, true), "anchor not exactly once: " .. a)
	return src:sub(1, i - 1) .. b .. src:sub(j + 1)
end

-- { x from, x to, z from, z to }
local CELLS = {
	Sand = { { 2852, 2855, 23970, 23982 }, { 2882, 2882, 23964, 23970 }, { 2885, 2885, 23964, 23964 } },
	Leaf = { { 12, 12, 24189, 24189 }, { 15, 15, 24192, 24192 }, { 12, 15, 24195, 24201 }, { -15, -12, 24180, 24186 }, { 12, 12, 24186, 24186 } },
}
if CELLS[place] then
	local N, ground = SSS.KuraiNPC, SSS.KuraiNPCPeople.Ground
	local src = norm(ground.Source)
	local g = loadstring(src)()
	local before = table.clone(g)
	before.Lines = table.clone(g.Lines)
	local shut, was = 0, 0
	for _, r in CELLS[place] do
		for x = r[1], r[2], 3 do
			for z = r[3], r[4], 3 do
				local c, row = (x - g.X) / 3, (z - g.Z) / 3
				assert(c % 1 == 0 and row % 1 == 0, "not on the map grid")
				local line = g.Lines[row + 1]
				if line:sub(c + 1, c + 1) == "#" then was += 1 else shut += 1 end
				g.Lines[row + 1] = line:sub(1, c) .. "#" .. line:sub(c + 2)
			end
		end
	end
	local Streets, Build = require(N.Streets), require(N.Build)
	local Shared = game.ReplicatedStorage.KuraiNPC
	local def, Routine, Config = require(SSS.KuraiNPCPeople[place]), require(Shared.Routine), require(Shared.Config)
	local old, new = Build.Public(def, before, Streets, Routine, Config), Build.Public(def, g, Streets, Routine, Config)
	local moved, under, farthest = 0, 0, 0
	for i, p in new.Places do
		local q = old.Places[i]
		if not q or p.X ~= q.X or p.Z ~= q.Z or p.Y ~= q.Y then moved += 1 end
	end
	local rects = {}
	for _, m in workspace.KuraiRegions[place].CraftStands:GetChildren() do
		if m:IsA("Model") and m.Name ~= "Goods" then
			local cf, size = m:GetBoundingBox()
			table.insert(rects, { cf, size / 2 })
		end
	end
	for _, path in new.Paths do
		local hit = false
		for i = 1, #path - 5, 3 do
			local a, b = Vector3.new(path[i], 0, path[i + 2]), Vector3.new(path[i + 3], 0, path[i + 5])
			for s = 0, 1, 1 / math.max(1, math.ceil((b - a).Magnitude * 2)) do
				local p = a:Lerp(b, s)
				for _, r in rects do
					local l = r[1]:PointToObjectSpace(Vector3.new(p.X, r[1].Y, p.Z))
					if math.abs(l.X) < r[2].X + 1 and math.abs(l.Z) < r[2].Z + 1 then hit = true end
				end
			end
		end
		if hit then under += 1 end
	end
	table.insert(out, `ground: closed {shut}, already closed {was}; walks before {#old.Paths}, after {#new.Paths} (all found); spots moved {moved}; walks within 1 stud of a stand {under}`)
	local text = Streets.Write(g)
	assert(loadstring(text)().Rows == g.Rows)
	if WRITE and shut > 0 then
		backup("KuraiNPCGround_stands_2026-12-23", ground.Source)
		SES:UpdateSourceAsync(ground, function() return text end)
		assert(norm(ground.Source) == text)
		table.insert(out, "ground written")
	end
end

local done, kept = 0, {}
for i, s in workspace:GetDescendants() do
	if i % 20000 == 0 then task.wait() end
	if s.ClassName ~= "Script" or s.Parent.Name ~= "Sell Ore" then continue end
	local src = norm(s.Source)
	if src:find("KuraiOre 2026-12-23", 1, true) then table.insert(out, "had it: Sell Ore") continue end
	local new = once(src, "\t\thasore = true\n\tend\nend\n", "\t\thasore = true\n\tend\n\treturn hasore -- KuraiOre 2026-12-23\nend\n")
	new = once(new, "\tlocal hasore = nil\n\thasdaore(player)\n", "\tlocal hasore = hasdaore(player)\n")
	new = once(new, "\"Go get ore!\"", "\"No ore, no ryo.\"")
	assert(loadstring(new), "does not compile")
	done += 1
	if WRITE then
		if not kept[src] then kept[src] = true backup("SellOre_ore_2026-12-23", s.Source) end
		SES:UpdateSourceAsync(s, function() return new end)
		assert(norm(s.Source) == new)
	end
end
table.insert(out, (WRITE and "Sell Ore written: " or "Sell Ore to write: ") .. done)
return table.concat(out, "\n")
