-- Kurai: what is outside the packages, from main to a village (2026-12-24; same way as village_move.luau). Edit only. Publishes nothing.
-- NOT RUN IN A VILLAGE YET. The packages have to be up to date first: KuraiWardrobe and KuraiInk belong to the new KuraiCreator (package PlayerInteraction).
-- 1. MAIN: run. Makes ServerStorage.KuraiMove. Copy it.  2. VILLAGE: paste into ServerStorage, WRITE = false (lists), then true. Old copies go to
-- KuraiCombatOld with TAG.  3. Delete KuraiMove in both places. Not touched: KuraiFlags, KuraiNPCPeople (people and Ground of the village), PlaceRole.
local WRITE = false
local TAG = "_move_2026-12-24"
local MAIN = 18519811112
local VILLAGES = { [108793610032865] = "Leaf", [98054327347819] = "Sand", [118521070278340] = "Mist" }
local PLAYER = "StarterPlayer.StarterPlayerScripts"
local ITEMS = {
	{ "ReplicatedStorage", "KuraiInk" }, { "ReplicatedStorage", "KuraiNPC" }, { "ServerScriptService", "KuraiNPC" }, { PLAYER, "KuraiNPCClient" },
	{ PLAYER, "PlayerScriptsLoader" }, { "StarterGui", "KuraiWardrobe" }, { "ServerStorage", "KuraiClothing" }, { "ReplicatedStorage", "KuraiWardrobeNet" },
}
local SS, out = game:GetService("ServerStorage"), {}
local function at(path)
	local x = game
	for word in path:gmatch("[^.]+") do x = assert(x:FindFirstChild(word), path .. " is missing") end
	return x
end
local function one(parent, name)
	local hit
	for _, x in parent:GetChildren() do
		if x.Name == name then assert(not hit, name .. " is there twice") hit = x end
	end
	assert(not (hit and hit:FindFirstChildOfClass("PackageLink")), name .. " is a package here")
	return hit
end
local function print_of(root)
	local h, n, names = 7, 0, {}
	for _, d in root:GetDescendants() do if d:IsA("LuaSourceContainer") then table.insert(names, d.Name .. "|" .. d.Source) end n += 1 end
	if root:IsA("LuaSourceContainer") then table.insert(names, root.Name .. "|" .. root.Source) end
	table.sort(names)
	for _, s in names do for i = 1, #s do h = (h * 31 + s:byte(i)) % 2147483647 end end
	return `{n} objects, scripts {#names} #{h}`
end
if game.PlaceId == MAIN then
	assert(not SS:FindFirstChild("KuraiMove"), "KuraiMove is already there")
	local move = Instance.new("Folder")
	move.Name = "KuraiMove"
	for _, it in ITEMS do
		local x = assert(one(at(it[1]), it[2]), it[2] .. " is missing in main")
		local box = Instance.new("Folder")
		box.Name = it[1] .. "|" .. it[2]
		x:Clone().Parent = box
		box.Parent = move
		assert(print_of(x) == print_of(box:GetChildren()[1]), it[2] .. " was not copied whole")
		table.insert(out, `{it[1]}.{it[2]}: {print_of(x)}`)
	end
	move.Parent = SS
	return table.concat(out, "\n")
end
local village = assert(VILLAGES[game.PlaceId], "wrong place")
local move = assert(SS:FindFirstChild("KuraiMove"), "paste KuraiMove into ServerStorage first")
local store = SS:FindFirstChild("KuraiCombatOld")
if WRITE and not store then store = Instance.new("Folder") store.Name = "KuraiCombatOld" store.Parent = SS end
for _, it in ITEMS do
	local parent = at(it[1])
	local new = assert(move:FindFirstChild(it[1] .. "|" .. it[2]), it[2] .. " is not in KuraiMove"):GetChildren()[1]
	local have = one(parent, it[2])
	table.insert(out, `{it[1]}.{it[2]} here {have and print_of(have) or "missing"} | new {print_of(new)}`)
	if WRITE then
		if have then
			have.Name = it[2] .. TAG
			have.Parent = store
			for _, s in have:GetDescendants() do if s:IsA("BaseScript") then s.Enabled = false end end
			if have:IsA("BaseScript") then have.Enabled = false end
		end
		new:Clone().Parent = parent
	end
end
return `{village} {WRITE and "written" or "only listed"}\n` .. table.concat(out, "\n")
