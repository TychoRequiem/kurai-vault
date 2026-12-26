-- KuraiPass 2026-12-26 (owner: "make it so if they have the pass they dont need any roles").
-- A village let in rank 2 and up in the group and kicked everybody else, also somebody who had bought the pass.
-- Now one of these is enough: rank 2 and up, the pass, or the free list in ServerScriptService.KuraiAccess (where that module exists).
-- Run in Edit, in every place (main, Leaf, Sand, Mist): loadstring(<source>)()("check" or "run").
-- Undo: KuraiCombatOld.AppearanceHandler_pass_2026-12-26.
local A = game:GetService("StarterPlayer").StarterCharacterScripts.AppearanceHandler

local OLD = 'if player:GetRankInGroup(10611047) < 2 then\n	player:Kick("You do not have access to the game.")\nend'
local NEW = [==[
-- KuraiPass 2026-12-26: a role in the group, the pass or the free list; one of them is enough
task.spawn(function()
	if player:GetAttribute("KuraiMayPlay") then return end -- asked once per visit, not at every respawn
	local allowed, unsure = false, true
	for try = 1, 3 do
		local ok, rank = pcall(player.GetRankInGroup, player, 10611047)
		if ok then allowed, unsure = rank >= 2, false break end
		task.wait(try)
	end
	local settings = game:GetService("ServerScriptService"):FindFirstChild("KuraiAccess")
	settings = settings and require(settings) or {}
	for _, who in settings.Free or {} do
		allowed = allowed or who == player.UserId or type(who) == "string" and who:lower() == player.Name:lower()
	end
	if not allowed then
		local answer, owns = false, false
		for try = 1, 3 do
			answer, owns = pcall(function()
				return game:GetService("MarketplaceService"):UserOwnsGamePassAsync(player.UserId, settings.PassId or 2133218563)
			end)
			if answer then break end
			task.wait(try)
		end
		-- no answer from Roblox about the role or the pass: nobody is thrown out for that
		allowed = owns == true or not answer or unsure
	end
	if not player.Parent then return end
	if allowed then player:SetAttribute("KuraiMayPlay", true) else player:Kick("Kurai is in closed testing. You need a tester role or the testing pass.") end
end)]==]

return function(mode)
	local text = A.Source
	if text:find("KuraiPass", 1, true) then return "already done" end
	local a, b = text:find(OLD, 1, true)
	if not a or text:find(OLD, b + 1, true) then return "NOTHING WRITTEN: the old check was not found exactly once" end
	text = text:sub(1, a - 1) .. NEW .. text:sub(b + 1)
	local fine, problem = loadstring(text)
	if not fine then return "NOTHING WRITTEN: " .. tostring(problem) end
	if mode == "check" then return "fits" end
	local copy = A:Clone()
	copy.Name, copy.Enabled, copy.Parent = "AppearanceHandler_pass_2026-12-26", false, game:GetService("ServerStorage").KuraiCombatOld
	game:GetService("ScriptEditorService"):UpdateSourceAsync(A, function() return text end)
	return A.Source == text and "written" or "WRITTEN BUT NOT READ BACK THE SAME"
end
