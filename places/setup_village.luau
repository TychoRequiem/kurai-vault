-- KuraiPlaces 2026-12-22: turns a full copy of the game into one village's place. ROLE = "Leaf" or "Sand".
local ROLE = "__ROLE__"
local IDS = { Leaf = 108793610032865, Sand = 98054327347819 }
assert(IDS[ROLE] and game.PlaceId == IDS[ROLE], "wrong place open: " .. game.PlaceId)
local SS = game.ServerStorage
local out, removed, work = {}, 0, 0
local function kill(x)
	local d = #x:GetDescendants() + 1
	if d > 3000 then
		for _, c in x:GetChildren() do kill(c) end
		x:Destroy()
		removed += 1
	else
		x:Destroy()
		removed += d
		work += d
		if work > 5000 then work = 0 task.wait() end
	end
end
-- the other village and storage this place never uses
local regions = workspace.KuraiRegions
for _, n in (ROLE == "Leaf" and { "Sand" } or { "Leaf", "East" }) do
	if regions:FindFirstChild(n) then kill(regions[n]) end
end
for _, n in { "KuraiLicensed", "MoonAnimator2Saves", ROLE == "Leaf" and "KuraiSandKit" or "KuraiEastKit", ROLE == "Sand" and "KuraiLeafKit" or nil } do
	if n and SS:FindFirstChild(n) then kill(SS[n]) end
end
if workspace:FindFirstChild("KuraiOldFunctional") then kill(workspace.KuraiOldFunctional) end
table.insert(out, "removed " .. removed)
-- the other village's ground
local T = workspace.Terrain
local before = T:CountCells()
local x0, x1 = -2048, 1552
if ROLE == "Leaf" then x0, x1 = 1552, 4624 end
for x = x0, x1 - 1, 512 do
	for z = 22528, 26111, 512 do
		local w = math.min(512, x1 - x)
		T:FillBlock(CFrame.new(x + w / 2, 512, z + 256), Vector3.new(w, 2048, 512), Enum.Material.Air)
	end
	task.wait()
end
table.insert(out, ("terrain %d -> %d"):format(before, T:CountCells()))
game.ReplicatedStorage.KuraiFlags.PlaceRole.Value = ROLE
if ROLE == "Sand" then
	local marks = {}
	for _, m in regions.Sand.Markers:GetChildren() do
		if m.Name == "Spawn_Sand" then table.insert(marks, m) end
	end
	assert(#marks > 0, "no Sand spawn markers")
	for i, p in workspace.ClanSpawn:GetChildren() do
		local m = marks[(i - 1) % #marks + 1]
		local ring = math.floor((i - 1) / #marks)
		local a = ring * 2.4
		local pos = m.Position + Vector3.new(math.cos(a), 0, math.sin(a)) * math.min(ring, 12) * .35
		p.CFrame = CFrame.new(Vector3.new(pos.X, m.Position.Y, pos.Z)) * m.CFrame.Rotation
	end
	table.insert(out, "spawns moved " .. #workspace.ClanSpawn:GetChildren())
end
game:GetService("ChangeHistoryService"):ResetWaypoints()
table.insert(out, ("now world %d, storage %d, role %s"):format(#workspace:GetDescendants(), #SS:GetDescendants(), game.ReplicatedStorage.KuraiFlags.PlaceRole.Value))
return table.concat(out, "\n")
