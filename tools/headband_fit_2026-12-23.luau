-- Kurai 2026-12-23: the symbol of the village sits whole on the plate of every headband (it hung over the lower rim). Edit only, publishes nothing. May be run again.
-- Run after tools/symbols_install.luau. PLACE = the place you mean. WRITE = false only checks. Backups: KuraiCombatOld.<Name>_band_2026-12-23
local PLACE, WRITE = 0, false
assert(game.PlaceId == PLACE, "wrong place")
assert(not game:GetService("RunService"):IsRunning(), "stop playing first")
local SES, SS, RS, out = game:GetService("ScriptEditorService"), game.ServerStorage, game.ReplicatedStorage, {}
local P = {
	{ RS.KuraiSymbols.Symbols, "return at.CFrame, (size and size.Y or 0.17) * 1.75", "return at.CFrame, (size and size.Y or 0.17) * 1.3" },
	{ SS.KuraiClothing.Wear, "Symbols.square(village, size.Y * 1.75 * math.min", "Symbols.square(village, size.Y * 1.3 * math.min" },
}
for _, e in P do
	e[4] = e[1].Source:gsub("\r\n", "\n")
	if e[4]:find(e[3], 1, true) then e[5] = true continue end
	local a, b = e[4]:find(e[2], 1, true)
	assert(a and not e[4]:find(e[2], b + 1, true), e[1].Name .. " anchor")
	e[6] = e[4]:sub(1, a - 1) .. e[3] .. e[4]:sub(b + 1)
	assert(loadstring(e[6]))
end
-- measured on the meshes, seen straight from the front
local FIT = { Forehead = { 0.071, 0.23 }, Neck = { 0.071, 0.23 }, Durag = { 0.135, 0.22 }, Waist = { 0, 0.25 }, ["Left Shoulder"] = { 0, 0.25 }, ["Right Shoulder"] = { 0, 0.25 } }
local bands = {}
for name, v in FIT do bands[SS.Assets.Headbands[name].Handle] = v end
local lic = SS:FindFirstChild("KuraiLicensed") and SS.KuraiLicensed:FindFirstChild("Characters and items")
for _, m in { SS.Missions.Headband["Stolen Headband"], lic and lic:FindFirstChild("MissionHeadband") } do bands[m] = FIT.Forehead end
-- every other symbol on a band that already stands somewhere: only listed
for i, d in workspace:GetDescendants() do
	if i % 8000 == 0 then task.wait() end
	if d:IsA("BasePart") and d:GetAttribute("SymbolSide") then table.insert(out, "in the world: " .. d:GetFullName():sub(-80) .. " side " .. d:GetAttribute("SymbolSide")) end
end
if not WRITE then return "CHECK ONLY, fits\n" .. table.concat(out, "\n") end
local store = SS.KuraiCombatOld
for _, e in P do
	if e[5] then table.insert(out, "had it: " .. e[1].Name) continue end
	local name = e[1].Name .. "_band_2026-12-23"
	if not store:FindFirstChild(name) then
		local c = Instance.new("ModuleScript")
		c.Name, c.Parent = name, store
		SES:UpdateSourceAsync(c, function() return e[4] end)
	end
	SES:UpdateSourceAsync(e[1], function() return e[6] end)
	assert(e[1].Source == e[6], e[1].Name)
	table.insert(out, "changed: " .. e[1].Name)
end
local S0 = RS.KuraiSymbols.Symbols
local copy = S0:Clone() copy.Parent = S0.Parent
local S = require(copy) copy:Destroy()
for handle, v in bands do
	local at = handle:GetAttribute("SymbolAt")
	handle:SetAttribute("SymbolAt", CFrame.new(at.X, v[1], at.Z) * at.Rotation)
	handle:SetAttribute("SymbolSize", v[2])
	local old = handle:FindFirstChild("Symbol")
	if old then
		old:Destroy()
		S.plate(handle, "Home", false).Parent = handle
	end
	table.insert(out, "band: " .. handle.Parent.Name .. "." .. handle.Name)
end
return table.concat(out, "\n")
