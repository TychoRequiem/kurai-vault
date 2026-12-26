-- KuraiSchool 2026-12-26: hooks for the academy (School.luau). Run after patch_choice, once per place:
--   loadstring(<source>)()("check" or "run"). Writes nothing if one anchor does not fit. Undo: KuraiCombatOld.<Name>_school_2026-12-26.
local SSS, SS = game:GetService("ServerScriptService"), game:GetService("ServerStorage")
local Editor = game:GetService("ScriptEditorService")
local TAG = "_school_2026-12-26"

local EDITS = {
	-- a class and one move can be lent for a lesson; nothing of it is ever saved
	{ SSS.Kurai.ClassService, "ClassService", {
		{ 'function ClassService.getClassId(player) return str(readRaw(player, "Class")) end\n',
			'-- KuraiSchool 2026-12-26: lent = { Class, Action or Jutsu, Used() }, only in memory; the academy lets pupils try a move once\nlocal lent = {}\nPlayers.PlayerRemoving:Connect(function(p) lent[p] = nil end)\nfunction ClassService.lend(player, what)\n	if lent[player] == what then return end\n	lent[player] = what\n	-- the client looks its class up again\n	if player.Parent then player:SetAttribute("KuraiLent", what and (what.Action or what.Jutsu) or nil) end\nend\nfunction ClassService.lentTo(player) return lent[player] end\n-- somebody just cast this action or jutsu\nfunction ClassService.used(player, id)\n	local what = lent[player]\n	if what and what.Used and (what.Action == id or what.Jutsu == id) then task.spawn(what.Used) end\nend\nfunction ClassService.getClassId(player)\n	if lent[player] then return lent[player].Class end\n	return str(readRaw(player, "Class"))\nend\n' },
		{ 'function ClassService.getBuilds(player) return decode(readRaw(player, "Builds"), {}) end\n',
			'function ClassService.getBuilds(player)\n	if lent[player] then return lent[player].Action and { G = { action = lent[player].Action, mods = {} } } or {} end -- KuraiSchool\n	return decode(readRaw(player, "Builds"), {})\nend\n' },
		{ 'function ClassService.ownsPart(player, partId)\n', 'function ClassService.ownsPart(player, partId)\n	if lent[player] and lent[player].Action == partId then return true end -- KuraiSchool\n' },
		{ 'function ClassService.setBuild(player, slot, actionId, modIds, skipPlaceCheck)\n', 'function ClassService.setBuild(player, slot, actionId, modIds, skipPlaceCheck)\n	if lent[player] then return false, "in a lesson" end -- KuraiSchool: or the lent move would be saved\n' },
	} },
	{ SSS.Kurai.CastingService, "CastingService", {
		{ '	run(executor, ctx, "Jutsu")\n	return finish(player, true, said)\n', '	run(executor, ctx, "Jutsu")\n	ClassService.used(player, jutsu.Id) -- KuraiSchool\n	return finish(player, true, said)\n' },
		{ '	run(executor, ctx, execName)\n	return finish(player, true)\n', '	run(executor, ctx, execName)\n	ClassService.used(player, build.actionId) -- KuraiSchool\n	return finish(player, true)\n' },
	} },
	{ SSS.Kurai.JutsuService, "JutsuService", {
		{ '	local learned, studied = Service.state(player)\n	local possible = false\n', '	local learned, studied = Service.state(player)\n	local loan = ClassService.lentTo(player) -- KuraiSchool: one jutsu for one lesson\n	if loan and loan.Jutsu then learned[loan.Jutsu] = true end\n	local possible = false\n' },
	} },
	-- no promotion by itself any more: the teacher does it
	{ SSS.Kurai.ProgressionService, "ProgressionService", {
		{ '-- P (stand-in): until the graduation exam exists, the academy lets you go once its last level is full.\nlocal function graduate(player)\n	local title = value(player, "Title")\n	if not title or title.Value ~= "Academy Student" then return false end\n	title.Value = "Genin"\n	thought(player, "The academy has nothing left to teach you. From today they call you a genin.")\n	return true\nend\n',
			'-- KuraiSchool 2026-12-26: the next rank, given by a person in the game (KuraiMissions.School for genin, the exams later)\nfunction Progression.Promote(player, title)\n	local mine = value(player, "Title")\n	if not mine or not StatsService.enabled() then return false end\n	mine.Value = title\n	Progression.AddXP(player, 0.5) -- a full level moves on at once\n	return true\nend\n' },
		{ 'local now, have, gained, promoted = math.max(1, level.Value), xp.Value + math.floor(amount + 0.5), 0, false\n', 'local now, have, gained = math.max(1, level.Value), xp.Value + math.floor(amount + 0.5), 0\n' },
		{ '			if now >= 100 or not graduate(player) then\n				-- full: it waits here for the promotion\n				have = Progression.Need(now)\n				break\n			end\n			promoted = true\n', '			-- full: it waits here for the promotion\n			have = Progression.Need(now)\n			break\n' },
		{ '		if not promoted then thought(player, "You feel it in your hands. What was hard last week is not hard now.") end\n', '		thought(player, "You feel it in your hands. What was hard last week is not hard now.")\n' },
	} },
	{ SSS.KuraiNPC.Dialogue, "DialogueNPC", {
		{ '	if talk.Learn then\n		for i, offer in talk.Learn do add("learn", offer.Text, i) end\n', '	-- KuraiSchool 2026-12-26: ctx.School.Open() and Pick(key) -> { Line, Answers = { { Key, Text } }, Later, Served } or "teach"\n	if talk.Page then\n		for i, answer in talk.Page.Answers do add("page", answer.Text, i) end\n		if talk.Page.Later then add("later", "Not now.") end\n		return list\n	end\n	if talk.Learn then\n		for i, offer in talk.Learn do add("learn", offer.Text, i) end\n' },
		{ '		talk.Learn, talk.Jobs, talk.Served = nil, nil, true\n', '		talk.Learn, talk.Jobs, talk.Page, talk.Served = nil, nil, nil, true\n' },
		{ '	if ctx.Teach then\n		local offers, line = ctx.Teach()\n', '	if ctx.School and (choice.Kind == "page" or choice.Kind == "serve") then\n		local page\n		if choice.Kind == "page" then\n			page = ctx.School.Pick(talk.Page.Answers[choice.N].Key)\n		else\n			page = ctx.School.Open()\n		end\n		talk.Page = nil\n		if type(page) == "table" then\n			if page.Answers then talk.Page = page else talk.Served = page.Served end\n			return screen(ctx, talk, page.Line)\n		end\n	end\n	if ctx.Teach then\n		local offers, line = ctx.Teach()\n' },
	} },
	{ SSS.KuraiNPC.Service, "ServiceNPC", {
		{ 'local elsewhere = {}\nfunction Service.Hour()', '-- KuraiSchool 2026-12-26: the lessons of the academy (ServerScriptService.KuraiMissions.School)\nlocal school\nlocal function schoolService()\n	if school == nil then\n		local folder = game:GetService("ServerScriptService"):FindFirstChild("KuraiMissions")\n		local ok, r = pcall(function() return require(folder.School) end)\n		school = ok and r or false\n	end\n	return school and school.def and school or nil\nend\n\nlocal elsewhere = {}\nfunction Service.Hour()' },
		{ '	local lessons = person.Role == "Teacher" and not hidden and jutsuService()\n	return {\n', '	local lessons = person.Role == "Teacher" and not hidden and jutsuService()\n	local academy = lessons and Hooks.Standing(player, def.Name) ~= "rogue" and schoolService()\n	local inClass = not def.Places.class or ((at - Vector3.new(def.Places.class[1], at.Y, def.Places.class[2])) * FLAT).Magnitude < 60\n	return {\n		School = academy and { Open = function() return academy.Open(player, inClass) end, Pick = function(key) return academy.Pick(player, key) end } or nil,\n' },
	} },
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
		if text:find("KuraiSchool", 1, true) then table.insert(done, job[2]) continue end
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
		copy.Parent = SS.KuraiCombatOld
		Editor:UpdateSourceAsync(job[1], function() return job[2] end)
	end
	return "written: " .. #ready
end
