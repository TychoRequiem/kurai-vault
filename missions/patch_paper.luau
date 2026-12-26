-- KuraiPaper 2026-12-26 (owner: "i want players to get their chakra papers naturally in the academy").
-- The teacher hands every pupil the first chakra paper, in the classroom. The shop only sells the second one (from chunin, as before).
-- Run after patch_growth, once per place: loadstring(<source>)()("check" or "run"). Undo: KuraiCombatOld.<Name>_paper_2026-12-26.
local SSS, SS = game:GetService("ServerScriptService"), game:GetService("ServerStorage")
local Editor = game:GetService("ScriptEditorService")
local TAG = "_paper_2026-12-26"

local THOUGHT = {
	'		local effect = paperEffects[element] -- KuraiFix 2026-12-22: no element yet = the paper just stays blank\n',
	'		local effect = paperEffects[element] -- KuraiFix 2026-12-22: no element yet = the paper just stays blank\n		-- KuraiPaper 2026-12-26: what it tells you\n		local words = { Fire = "It burns before you even squeeze. Fire.", Water = "It goes soft and damp in your hand. Water.", Wind = "Split, clean down the middle. Wind.",\n			Earth = "It turns to dirt and falls apart. Earth.", Lightning = "It cracks and creases by itself. Lightning." }\n		task.delay(1.4, function()\n			local remotes = game.ReplicatedStorage:FindFirstChild("Kurai") and game.ReplicatedStorage.Kurai:FindFirstChild("Remotes")\n			if remotes and words[element] and plr.Parent then remotes.Learned:FireClient(plr, "paper", { line = words[element] }) end\n		end)\n',
}

local EDITS = {
	{ SSS.Kurai.JutsuService, "JutsuService", {
		{ 'function Service.teach(player)\n	local offers, busy, later = Service.offers(player)\n	if #offers > 0 then',
			'-- KuraiPaper 2026-12-26: the first lesson of every pupil. school = this talk happens in the classroom\nlocal function paper(player, school)\n	local bag, character = player:FindFirstChildOfClass("Backpack"), player.Character\n	if bag and bag:FindFirstChild("Chakra Paper") or character and character:FindFirstChild("Chakra Paper") then\n		return "You have the paper. Hold it and put some chakra in. It won\'t bite. It might burn."\n	end\n	if not school then return "That starts in the classroom, like everything. Find me there, in the morning or in the evening." end\n	local source = game:GetService("ServerStorage").Tools:FindFirstChild("Chakra Paper")\n	if not bag or not source then return "Not now." end\n	source:Clone().Parent = bag\n	return "Every pupil starts with this. Chakra paper. Hold it, put a little chakra in, and don\'t blink. Then come and tell me what it did."\nend\n\nfunction Service.teach(player, school)\n	if #Service.natures(player) == 0 then return {}, paper(player, school ~= false) end\n	local offers, busy, later = Service.offers(player)\n	if #offers > 0 then\n		local learned, studied = Service.state(player)\n		local fresh = next(learned) == nil and next(studied) == nil and Service.natures(player)[1]' },
		{ '		return list, "I can show you the signs. Practising them is your work. What will it be?"', '		return list, fresh and (fresh .. ", then. The first signs I give you. The ones after that you earn.") or "I can show you the signs. Practising them is your work. What will it be?"' },
	} },
	{ SSS.KuraiNPC.Service, "NPCService", {
		{ 'lessons.teach(player) end', 'lessons.teach(player, not def.Places.class or ((at - Vector3.new(def.Places.class[1], at.Y, def.Places.class[2])) * FLAT).Magnitude < 60) end -- KuraiPaper: is this the classroom\n		' },
	} },
	{ SSS.PlayerInteraction.Economy.EconomyManager, "EconomyManager", {
		{ 'if itemModule.Name == "Chakra Paper" and low and stats.Element1Known.Value == true then return "The paper has already shown your nature." end',
			'if itemModule.Name == "Chakra Paper" and stats.Element1Known.Value == false then return "The academy hands out the first one. Ask the teacher." end -- KuraiPaper 2026-12-26\n									if itemModule.Name == "Chakra Paper" and low and stats.Element1Known.Value == true then return "The paper has already shown your nature." end' },
	} },
	{ SS.Tools["Chakra Paper"].Script, "ChakraPaperTool", { THOUGHT } },
	{ SS.JutsuTools["Chakra Paper"].Script, "ChakraPaperJutsuTool", { THOUGHT } },
}

local function count(text, part)
	local n, from = 0, 1
	while true do
		local a, b = text:find(part, from, true)
		if not a then return n end
		n, from = n + 1, b + 1
	end
end

return function(mode)
	local ready, bad, done = {}, {}, {}
	for _, job in EDITS do
		local text = job[1].Source
		if text:find("KuraiPaper", 1, true) then table.insert(done, job[2]) continue end
		for i, edit in job[3] do
			local n = count(text, edit[1])
			if n ~= 1 then table.insert(bad, ("%s: anchor %d found %d times"):format(job[2], i, n)) continue end
			local a, b = text:find(edit[1], 1, true)
			text = text:sub(1, a - 1) .. edit[2] .. text:sub(b + 1)
		end
		local fine, problem = loadstring(text)
		if not fine then table.insert(bad, job[2] .. ": " .. tostring(problem)) end
		table.insert(ready, { job[1], text, job[2] })
	end
	if #bad > 0 then return "NOTHING WRITTEN\n" .. table.concat(bad, "\n") end
	if mode == "check" then return ("all anchors fit: %d, already done: %s"):format(#ready, table.concat(done, ", ")) end
	for _, job in ready do
		local copy = job[1]:Clone()
		copy.Name = job[3] .. TAG
		if copy:IsA("BaseScript") then copy.Enabled = false end
		copy.Parent = SS.KuraiCombatOld
		Editor:UpdateSourceAsync(job[1], function() return job[2] end)
	end
	return "written: " .. #ready
end
