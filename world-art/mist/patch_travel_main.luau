-- Mist in KuraiTravel (prepared 2026-12-23 by the Mist agent, NOT applied). Run in Edit, MAIN place, once with DRY = true, then false.
-- Changes one script: ServerScriptService.KuraiTravel.Travel. It is a package: Leaf, Sand and Mist need the new version afterwards.
-- Undo: copy ServerStorage.KuraiCombatOld.Travel_mist_2026-12-23.Source back.
local DRY = true
local HOME_FOR_MIST = false -- true = Mist villagers start and respawn in Mist; false = everyone still starts in Leaf (owner's rule today)

assert(game.PlaceId == 18519811112, "wrong place: main only")
assert(not game:GetService("RunService"):IsRunning(), "stop the playtest first")
local SES = game:GetService("ScriptEditorService")
local travel = game.ServerScriptService.KuraiTravel.Travel
local src = travel.Source
assert(not src:find("118521070278340", 1, true), "Mist is already in this script")

local function swap(text, anchor, new)
	local a, b = text:find(anchor, 1, true)
	assert(a, "anchor missing: " .. anchor:sub(1, 60))
	assert(not text:find(anchor, b + 1, true), "anchor not unique: " .. anchor:sub(1, 60))
	return text:sub(1, a - 1) .. new .. text:sub(b + 1)
end

local sand = [[	Sand = { Id = 98054327347819, Name = "Sand Village", Min = Vector3.new(1700, 280, 23100), Max = Vector3.new(4000, 5000, 24900) },]]
local out = swap(src, sand, sand .. "\n" .. [[	Mist = { Id = 118521070278340, Name = "Mist Village", Min = Vector3.new(4900, 280, 23300), Max = Vector3.new(7100, 5000, 24900) }, -- KuraiMist 2026-12-23]])
out = swap(out, [[-- "Menu", "Leaf", "Sand", or "All"]], [[-- "Menu", "Leaf", "Sand", "Mist", or "All"]])
if HOME_FOR_MIST then
	out = swap(out, "Travel.HomeByVillage = {}", [[Travel.HomeByVillage = { Mist = "Mist" } -- KuraiMist 2026-12-23]])
end

local ok, err = loadstring(out)
assert(ok, err)
-- the three village boxes may not touch, a saved position must belong to one village
local boxes = {}
for key, x0, x1 in out:gmatch("(%a+) = { Id = %d+, Name = \"[%a ]+\", Min = Vector3%.new%((%-?%d+), %d+, %d+%), Max = Vector3%.new%((%-?%d+),") do
	table.insert(boxes, { key, tonumber(x0), tonumber(x1) })
end
assert(#boxes == 3, "expected 3 villages, found " .. #boxes)
table.sort(boxes, function(p, q) return p[2] < q[2] end)
for i = 2, #boxes do assert(boxes[i][2] > boxes[i - 1][3], boxes[i][1] .. " overlaps " .. boxes[i - 1][1]) end

if DRY then
	return ("DRY RUN ok: %d -> %d characters, home for Mist %s, nothing written"):format(#src, #out, tostring(HOME_FOR_MIST))
end

local old = game.ServerStorage:FindFirstChild("KuraiCombatOld") or error("KuraiCombatOld missing")
assert(not old:FindFirstChild("Travel_mist_2026-12-23"), "backup exists: patch already ran once")
local backup = travel:Clone()
backup.Name = "Travel_mist_2026-12-23"
for _, link in backup:GetDescendants() do if link:IsA("PackageLink") then link:Destroy() end end
backup.Parent = old
SES:UpdateSourceAsync(travel, function() return out end)
assert(travel.Source == out, "source not written")
return "applied, backup in KuraiCombatOld.Travel_mist_2026-12-23"

--[[ AFTER THIS PATCH, by hand
1. New package version of KuraiTravel; update it in Leaf (108793610032865), Sand (98054327347819) and Mist (118521070278340).
2. Mist: ReplicatedStorage.KuraiFlags.PlaceRole = "Mist" (now "All"). Before that gates do nothing there, because TravelServer stops at "All".
3. Leaf needs:
   - workspace.KuraiArrivals."Mist": Part 4x1x4, anchored, invisible, no collision, about 25 studs INSIDE the gate, 3 studs above the road, front (-Z) towards the village.
   - workspace.KuraiTravelGates."<road>Mist": Part about 6 x 30 x road width + 20, anchored, invisible, CanCollide false, CanTouch true, attributes To = "Mist", From = "Leaf".
4. Sand needs the same: arrival part "Mist", gate with To = "Mist", From = "Sand".
5. Already in Mist: arrivals "Leaf" (5992, 311, 24640) and "Sand" (5997, 311, 24643), gate MistGorge (5936, 318, 24701) with To = "Leaf", From = "Mist".
   Mist has one road out, so it leads to Leaf only. Going from Mist straight to Sand needs a second gate (owner's choice).
6. Arrival and gate must be over 20 studs apart, otherwise a player is sent straight back after the 8 second cooldown.
7. The Mist, Leaf and Sand places must be published before anyone can travel (owner). ]]
