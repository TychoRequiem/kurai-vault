-- KuraiChoice 2026-12-26 (owner: "i like the multiple choice"): the teacher shows several jutsu to choose from instead of one.
-- One element known: three. Two: two of each. More (Professor): one of each. The first one of an element stays fixed.
-- Run after patch_paper: loadstring(<source>)()("check" or "run"). Undo: KuraiCombatOld.JutsuService_choice_2026-12-26.
local J = game:GetService("ServerScriptService").Kurai.JutsuService

local EDITS = {
	{ '	local offers, busy, later = {}, {}, false\n', '	local offers, busy, later = {}, {}, false\n	-- KuraiChoice 2026-12-26: how many of each element\n	local known = #Service.natures(player)\n	local most = known > 2 and 1 or known == 2 and 2 or 3\n' },
	{ '		if open then table.insert(busy, open) continue end\n', '		if open then table.insert(busy, open) continue end\n		local shown, basis = 0, false\n		for _, jutsu in Book.ByNature[nature] do basis = basis or learned[jutsu.Id] ~= nil and learned[jutsu.Id] ~= false end\n' },
	{ '			if ok then table.insert(offers, jutsu) break end\n', '			if ok then\n				table.insert(offers, jutsu)\n				shown += 1\n				if not basis or shown >= most then break end\n			end\n' },
	{ '. " .. jutsu.Name .. "." }) end', '. " .. jutsu.Name .. "." .. (Service.canPay(player, jutsu) and "" or " Not earned yet.") }) end' },
}

return function(mode)
	local text, bad = J.Source, {}
	if text:find("KuraiChoice", 1, true) then return "already done" end
	for i, edit in EDITS do
		local a, b = text:find(edit[1], 1, true)
		if not a or text:find(edit[1], b + 1, true) then table.insert(bad, "anchor " .. i .. (a and " twice" or " missing")) continue end
		text = text:sub(1, a - 1) .. edit[2] .. text:sub(b + 1)
	end
	local fine, problem = loadstring(text)
	if not fine then table.insert(bad, tostring(problem)) end
	if #bad > 0 then return "NOTHING WRITTEN\n" .. table.concat(bad, "\n") end
	if mode == "check" then return "all anchors fit" end
	local copy = J:Clone()
	copy.Name, copy.Parent = "JutsuService_choice_2026-12-26", game:GetService("ServerStorage").KuraiCombatOld
	game:GetService("ScriptEditorService"):UpdateSourceAsync(J, function() return text end)
	return "written"
end
