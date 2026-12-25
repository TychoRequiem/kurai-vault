-- Mist (and any place): calm wooden price plates in place of bright yellow / red. NOT applied, NOT run. Run in Edit, once per place.
-- Out of stock stays recognisable: the text says [OUT OF STOCK] and the plate turns dull red-brown.
-- EconomyManager is edited in one line; check first that no other agent has it open.
local SSS, SES = game:GetService("ServerScriptService"), game:GetService("ScriptEditorService")
local pi = SSS.PlayerInteraction
local eco, mine = pi.Economy.EconomyManager, pi.MineHandler
local old = "Color3.fromRGB(252, 38, 27)"
local src = eco.Source
local a, b = src:find(old, 1, true)
assert(a and not src:find(old, b + 1, true), "anchor not unique")
local new = src:sub(1, a - 1) .. "Color3.fromRGB(92, 44, 36)" .. src:sub(b + 1)
assert(loadstring(new), "does not compile")
local store = game.ServerStorage:FindFirstChild("KuraiCombatOld") or Instance.new("Folder")
store.Name = "KuraiCombatOld" store.Parent = game.ServerStorage
for _, s in { eco, mine } do
	local c = s:Clone() c.Name = s.Name .. "_plates_2026-12-23"
	if c:IsA("BaseScript") then c.Enabled = false end
	c.Parent = store
end
SES:UpdateSourceAsync(eco, function() return new end)
for _, s in { eco, mine } do
	local h = s.ShopTemplate.Head
	h.Color = Color3.fromRGB(122, 88, 58) h.Material = Enum.Material.WoodPlanks
end
return "plates patched"
