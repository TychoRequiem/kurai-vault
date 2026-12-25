-- PATCH (not applied): area name "Sand Village" for the zone part Workspace.Areas.KuraiMapFix_Zones["Sand Village"].
-- Without it the client shows no name in the village (the zone has no entry); with it the banner reads "Sand Village".
-- Run in Studio, Edit mode, in EVERY place that uses ReplicatedStorage.Location (it is a plain ModuleScript, no package link seen on 2026-12-23).
local SES = game:GetService("ScriptEditorService")
local s = game.ReplicatedStorage.Location
local src = s.Source
local anchor = '\t["Leafwood"] = {'
assert(select(2, src:gsub(anchor:gsub("%p", "%%%0"), "")) == 1, "anchor not unique")
assert(not src:find('"Sand Village"', 1, true), "already patched")
local store = game.ServerStorage:FindFirstChild("KuraiCombatOld") or Instance.new("Folder", game.ServerStorage)
store.Name = "KuraiCombatOld"
local b = s:Clone() b.Name = "Location_sandname_20261223" b.Parent = store
local at = src:find(anchor, 1, true)
local new = src:sub(1, at - 1) .. '\t["Sand Village"] = {"- Clay walls, hot wind and water worth more than gold -"},\n' .. src:sub(at)
assert(loadstring(new))
SES:UpdateSourceAsync(s, function() return new end)
return "Location patched"
