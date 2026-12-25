-- Swaps the kunai and shuriken looks (main place). Run once in Edit AFTER their clips are recorded. DRY = true only tests on copies.
local DRY = true
assert(game.PlaceId == 18519811112)
local S, L = game.ServerStorage, game.ReplicatedStorage.KuraiItemLooks
local out = {}
local function skin(p, look)
	for _, c in p:GetChildren() do if c:IsA("SurfaceAppearance") then c:Destroy() end end
	look:FindFirstChildOfClass("SurfaceAppearance"):Clone().Parent = p
end
local function mesh(p, look, color)
	local size, cf = p.Size, p.CFrame
	p:ApplyMesh(look) p.Size = size p.CFrame = cf p.TextureID = ""
	p.Material = Enum.Material.SmoothPlastic p.Color = color or look.Color
	skin(p, look)
	return p
end
local function part(old, look, size)
	local n = look:Clone() n.Name = old.Name n.Size = size or old.Size
	for _, k in {"Anchored", "CanCollide", "CanTouch", "CanQuery", "Massless", "CollisionGroup", "Transparency", "CastShadow", "CustomPhysicalProperties"} do n[k] = old[k] end
	n.CFrame = old.CFrame
	for _, d in old.Parent:GetDescendants() do if d:IsA("JointInstance") then if d.Part0 == old then d.Part0 = n end if d.Part1 == old then d.Part1 = n end end end
	for _, c in old:GetChildren() do if not (c:IsA("Decal") or c:IsA("DataModelMesh") or c:IsA("TouchTransmitter")) then c.Parent = n end end
	n.Parent = old.Parent old:Destroy()
	return n
end
local tmp
local function pick(p)
	if not DRY then return p end
	tmp = tmp or Instance.new("Folder") local c = p:Clone() c.Parent = tmp return c
end
local function run(p, fn)
	local q = pick(p) local size, n = q.Size, #q:GetChildren()
	q = fn(q) out[#out + 1] = ("%s size %s kids %d>%d"):format(p:GetFullName():gsub("ServerStorage%.", ""), tostring((q.Size - size).Magnitude < 1e-3), n, #q:GetChildren())
	return q
end
local A, J, T, X = S.Assets, S.JutsuTools, S.Tools, S.Jutsus
local M = X.SkillTree.Misc
-- what players hold and throw: tip +z, grip cloth takes the part colour
for village, hex in {Leaf = "6a2a24", Sand = "806a42", Mist = "35455f", Cloud = "a39e92", Stone = "5e4a3a", Sound = "4d4159", Whirlpool = "37595a"} do
	run(A.VillageKunais[village], function(p) return mesh(p, L.KunaiVillage, Color3.fromHex(hex)) end)
end
-- plain kunai: tip -z
for _, p in {A.Kunai, A.ScrollKunai, A.Throw.Kunai, J.Kunai.Equip.OldKunai, J["Flaming Kunai"].Equip.OldKunai, T.StaticTools.Weapons.Kunai.Equip.OldKunai,
	X["Kunai Strike"].Kunai, X.Specs.Akatsuki.Hidan["Self Stab"].Kunai, M["Kunai Illusions"].Genjutsu.Kunai, M["Weapon Scroll"].Kunai, M["Weapon Scroll M2"].Kunai} do
	run(p, function(q) return mesh(q, L.Kunai) end)
end
-- tagged kunai: cord from the ring to the paper seal
run(A.Throw.ExplosiveKunai, function(k)
	mesh(k, L.Kunai)
	part(k.PaperBomb, L.KunaiTag)
	local c = part(k.Part, L.TagCord, L.TagCord.Size)
	for _, w in c:GetChildren() do if w:IsA("Weld") then w:Destroy() end end
	c.Massless = true c.CanCollide = false c.CFrame = k.CFrame * CFrame.new(0, 0, 1.03)
	local w = Instance.new("Weld") w.Part0 = k w.Part1 = c w.C0 = CFrame.new(0, 0, 1.03) w.Parent = c
	return k
end)
-- shuriken
run(A.Throw.Shuriken, function(p) return part(p, L.Shuriken) end)
for _, p in {A.Throw.SteelShuriken, A.Shuriken} do run(p, function(q) return mesh(q, L.Shuriken) end) end
if tmp then
	local k = tmp:FindFirstChild("ExplosiveKunai")
	for _, w in k:GetDescendants() do if w:IsA("Weld") then out[#out + 1] = "weld " .. tostring(w.Part0) .. ">" .. tostring(w.Part1) end end
	tmp:Destroy()
end
return (DRY and "DRY " or "DONE ") .. #out .. "\n" .. table.concat(out, "\n")
