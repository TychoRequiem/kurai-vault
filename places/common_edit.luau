-- KuraiPlaces 2026-12-22: run once in every place (main, Leaf, Sand, later villages). Safe to run twice.
local SES = game:GetService("ScriptEditorService")
local SS, SSS = game.ServerStorage, game.ServerScriptService
local old = SS:FindFirstChild("KuraiCombatOld") or Instance.new("Folder")
old.Name = "KuraiCombatOld"
old.Parent = SS
local out = {}
local function edit(s, tag, pairsList)
	local src = s.Source
	if src:find(tag, 1, true) then table.insert(out, s.Name .. " already done") return end
	for _, p in pairsList do
		local a = src:find(p[1], 1, true)
		assert(a, s.Name .. ": anchor missing: " .. p[1])
		assert(not src:find(p[1], a + 1, true), s.Name .. ": anchor not unique: " .. p[1])
		src = src:sub(1, a - 1) .. p[2] .. src:sub(a + #p[1])
	end
	assert(loadstring(src), s.Name .. " does not compile")
	local bn = s.Name .. "_places_2026-12-22"
	if not old:FindFirstChild(bn) then
		local b = s:Clone()
		b.Name = bn
		b.Parent = old
	end
	SES:UpdateSourceAsync(s, function() return src end)
	assert(s.Source == src, s.Name .. " not written")
	table.insert(out, s.Name .. " edited")
end
edit(SSS.KuraiTravel.Travel, "KuraiPlaces", {
	{ 'Leaf = { Name = "Leaf Village",', 'Leaf = { Id = 108793610032865, Name = "Leaf Village",' },
	{ 'Sand = { Name = "Sand Village",', 'Sand = { Id = 98054327347819, Name = "Sand Village",' },
	{ "-- village it belongs to. Name must match the place's name on the Creator Dashboard.", "-- village it belongs to.\n-- KuraiPlaces 2026-12-22: Id is the place itself; Name is only looked up for a place without an Id." },
	{ "function Travel.PlaceId(key)\n", "function Travel.PlaceId(key)\n\tif Travel.Places[key].Id then return Travel.Places[key].Id end\n" },
})
-- same rule in every Kurai place as in the main one
edit(SSS.Services.WIPE, "KuraiPlaces", {
	{ "game.PlaceId == 18519811112 and 30 or 43200", "game.GameId == 6275285043 and 30 or 43200 -- KuraiPlaces 2026-12-22: was PlaceId 18519811112" },
})
return table.concat(out, ", ")
