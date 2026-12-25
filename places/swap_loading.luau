-- After inserting packages 70835092931913 (as ServerStorage.KuraiLoading_new) and 99723969215587 (as ServerStorage.KuraiClient_new):
-- puts them in place, keeps a disabled copy of the old travel fade. Same script for the menu, Leaf and Sand.
local SS, CS = game.ServerStorage, game:GetService("CollectionService")
local out = {}
local function clean(x, name)
	x.Name = name
	for _, t in CS:GetTags(x) do if t:find("^Assistant:") then CS:RemoveTag(x, t) end end
	assert(x:FindFirstChildOfClass("PackageLink"), name .. " has no link")
end
local newL, newC = SS.KuraiLoading_new, SS.KuraiClient_new
local SPS = game.StarterPlayer.StarterPlayerScripts
local oldC = SPS.KuraiClient
for _, s in oldC:GetChildren() do
	if s:IsA("LuaSourceContainer") and s.Name ~= "KuraiTravelClient" then
		local n = newC:FindFirstChild(s.Name)
		assert(n and n.Source == s.Source and n.Enabled == s.Enabled, "KuraiClient differs: " .. s.Name)
	end
end
local fade = oldC:FindFirstChild("KuraiTravelClient")
if fade then
	local b = fade:Clone()
	b.Name, b.Disabled, b.Parent = "KuraiTravelClient_loading_2026-12-22", true, SS.KuraiCombatOld
end
clean(newC, "KuraiClient")
oldC:Destroy()
newC.Parent = SPS
local oldL = game.ReplicatedFirst:FindFirstChild("KuraiLoading")
if oldL then oldL:Destroy() end
clean(newL, "KuraiLoading")
newL.Parent = game.ReplicatedFirst
for _, p in { newL, newC } do table.insert(out, ("%s v%d, %d scripts"):format(p:GetFullName(), p:FindFirstChildOfClass("PackageLink").VersionNumber, #p:GetChildren() - 1)) end
table.insert(out, "old fade gone: " .. tostring(newC:FindFirstChild("KuraiTravelClient") == nil) .. ", role " .. game.ReplicatedStorage.KuraiFlags.PlaceRole.Value)
game:GetService("ChangeHistoryService"):ResetWaypoints()
return table.concat(out, "\n")
