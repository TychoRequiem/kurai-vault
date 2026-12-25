-- run in Edit. SOURCES = { Catalog = "...", Wardrobe = "..." } is put in front by make_install.py
assert(game.PlaceId == 18519811112)
local RS, SES = game:GetService("ReplicatedStorage"), game:GetService("ScriptEditorService")
local K = game:GetService("ServerStorage").KuraiClothing
for name, src in SOURCES do assert(loadstring(src), name .. " does not compile") end
for name, src in SOURCES do
	local m = K:FindFirstChild(name) or Instance.new("ModuleScript")
	m.Name = name
	m.Parent = K
	SES:UpdateSourceAsync(m, function() return src end)
end
-- Wear: the neck band may be its own accessory; Wear.For
local s = K.Wear.Source
local function swap(a, b)
	if string.find(s, b, 1, true) then return end
	local i, j = string.find(s, a, 1, true)
	assert(i and not string.find(s, a, j + 1, true), "anchor: " .. a)
	s = string.sub(s, 1, i - 1) .. b .. string.sub(s, j + 1)
end
swap([[(kind ~= "Headband" or src:GetAttribute("Band") == (band == "Neck" and "Forehead" or band))]],
	[[(kind ~= "Headband" or src:GetAttribute("Band") == (band == "Neck" and not ownNeck and "Forehead" or band))]])
swap([[local neck = kind == "Headband" and band == "Neck"]], [[local neck = kind == "Headband" and band == "Neck" and not ownNeck]])
swap("\tvillage = village or outfit:GetAttribute(\"Village\")\n", [[
	village = village or outfit:GetAttribute("Village")
	local ownNeck = false
	for _, src in outfit:GetChildren() do
		ownNeck = ownNeck or src:GetAttribute("Band") == "Neck"
	end
]])
swap("\nreturn Wear\n", [[

-- clothes for an NPC or a new character: an outfit folder, or nil = leave this person alone. Same seed, same clothes.
function Wear.For(village, title, seed)
	return require(ROOT.Wardrobe).For(village, title, seed)
end

return Wear
]])
assert(loadstring(s), "Wear does not compile")
SES:UpdateSourceAsync(K.Wear, function() return s end)

-- the folder the clothing screen looks for, with one accessory per part
local net = RS:FindFirstChild("KuraiWardrobeNet") or Instance.new("Folder")
net.Name = "KuraiWardrobeNet"
for _, name in { "List", "Wear", "SaveOutfit" } do
	if not net:FindFirstChild(name) then
		local r = Instance.new("RemoteFunction")
		r.Name, r.Parent = name, net
	end
end
if net:FindFirstChild("Kit") then net.Kit:Destroy() end
local kit = Instance.new("Folder")
kit.Name = "Kit"
local O = K.Outfits
local function take(name, outfit, part, limb, band)
	for _, a in O[outfit]:GetChildren() do
		if a:IsA("Accessory") and a:GetAttribute("Part") == part and (not limb or a:GetAttribute("Limb") == limb) and (not band or a:GetAttribute("Band") == band) then
			local c = a:Clone()
			c.Name = name
			c:SetAttribute("Optional", nil)
			c.Parent = kit
			return c
		end
	end
	error("no " .. part .. " in " .. outfit)
end
take("Vest", "fighter_leaf", "Vest") take("Belt", "fighter_leaf", "Belt") take("ThighPouch", "fighter_leaf", "ThighPouch")
take("BootsR", "fighter_leaf", "Boots", "Right Leg") take("BootsL", "fighter_leaf", "Boots", "Left Leg")
take("ArmGuardR", "fighter_leaf", "ArmGuard", "Right Arm") take("ArmGuardL", "fighter_leaf", "ArmGuard", "Left Arm")
take("HeadbandHead", "fighter_leaf", "Headband", nil, "Forehead")
take("HeadbandArmL", "fighter_leaf", "Headband", nil, "Left Shoulder") take("HeadbandArmR", "fighter_leaf", "Headband", nil, "Right Shoulder")
local neck = take("HeadbandNeck", "fighter_leaf", "Headband", nil, "Forehead")
local off = CFrame.new(0, -0.73, 0) * CFrame.Angles(0, math.pi, 0)
neck:SetAttribute("Band", "Neck") neck:SetAttribute("Offset", off)
for _, a in neck.Handle:GetChildren() do
	if a:IsA("Attachment") and not string.find(a.Name, "^Symbol") then a.CFrame = off:Inverse() * CFrame.new(0, 0.6, 0) end
end
take("Collar", "student", "Collar") take("ChestArmor", "guard", "ChestArmor")
take("Coat", "desert", "Coat") take("CoatTailR", "desert", "CoatTailR") take("CoatTailL", "desert", "CoatTailL")
take("Scarf", "desert", "Scarf") take("Sash", "desert", "Sash") take("Cloak", "wanderer", "Cloak")
take("ArmWrapR", "training", "ArmWrap", "Right Arm") take("ArmWrapL", "training", "ArmWrap", "Left Arm")
for _, id in { "Fox", "Cat", "Hawk", "Wolf", "Bear", "Hare" } do
	local m = K.Masks["Mask" .. id]:Clone()
	m.Parent = kit
end
kit.Parent = net
-- a server script may run from ReplicatedStorage; the logic itself stays in ServerStorage
local run = net:FindFirstChild("Run") or Instance.new("Script")
run.Name = "Run"
run.RunContext = Enum.RunContext.Server
run.Parent = net
SES:UpdateSourceAsync(run, function()
	return "-- KuraiClothing 2026-12-22: answers the clothing screen\nrequire(game:GetService(\"ServerStorage\"):WaitForChild(\"KuraiClothing\"):WaitForChild(\"Wardrobe\")).Start(script.Parent)\n"
end)
net.Parent = RS
return "installed, kit " .. #kit:GetChildren()