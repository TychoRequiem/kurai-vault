-- Kurai clothing: saves the wardrobe. Run in Edit (execute_luau or command bar), outside a playtest. READY, NOT APPLIED.
-- Adds one key and one value to ServerScriptService.DataStore.Handler, next to NpcMemory. Undo: put the backup's source back.
local APPLY = false -- true = change the script; false = only test
local SES = game:GetService("ScriptEditorService")
assert(game.PlaceId == 18519811112 and not game:GetService("RunService"):IsRunning())
local h = game.ServerScriptService.DataStore.Handler
local s = h.Source
assert(not s:find("KC_Wardrobe", 1, true), "already applied")
local function after(anchor, add)
	local i, j = s:find(anchor, 1, true)
	assert(i and not s:find(anchor, j + 1, true), "anchor not unique")
	s = s:sub(1, j) .. add .. s:sub(j + 1)
end
after('["NpcMemory"] = "KC_NpcMemory", -- KuraiNPC 2026-12-22\n', '\t["Wardrobe"] = "KC_Wardrobe", -- KuraiClothing 2026-12-23\n')
after('key = keys["NpcMemory"],\n\t})\n', '\t-- KuraiClothing 2026-12-23: worn and saved clothes\n\taddValue({\n\t\tvalueType = "StringValue",\n\t\tvalueName = "Wardrobe",\n\t\tdefaultValue = "{}",\n\t\tkey = keys["Wardrobe"],\n\t})\n')
assert(loadstring(s), "does not compile")
assert(#s - #h.Source == 232, "unexpected length " .. #s - #h.Source)
if APPLY then
	local old = game.ServerStorage.KuraiCombatOld
	assert(not old:FindFirstChild("Handler_wardrobe_20261223"), "backup exists")
	local b = h:Clone()
	b.Name, b.Disabled, b.Parent = "Handler_wardrobe_20261223", true, old
	SES:UpdateSourceAsync(h, function() return s end)
	assert(h.Source == s, "not written")
end
return APPLY and "applied" or "test ok, nothing changed"