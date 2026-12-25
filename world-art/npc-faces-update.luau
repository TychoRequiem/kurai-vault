-- Townspeople 2026-12-23 (npc4): brings KuraiNPC Looks, Streets and the three plans of a place to the state tested in the Leaf.
-- Looks: headband on the arm goes over the sleeve. Streets: nobody walks through water. Plans: hair that leaves both eyes free.
-- Run in Edit in: main (done), Sand, Mist. Leaf already has it. Each script is only written when it is exactly the version of 2026-12-23 11:45.
-- Afterwards in Sand and Mist: bake Ground again (KuraiNPC.Streets.Bake with the Area of the village), because of the water.
local WRITE = true
local SES = game:GetService("ScriptEditorService")
local N = game:GetService("ServerScriptService").KuraiNPC
local OLD = game:GetService("ServerStorage").KuraiCombatOld
local function hash(s) local a = 5381 for i = 1, #s do a = bit32.band(a * 33 + s:byte(i), 0xffffffff) end return a end
local function swap(s, a, b)
	local i, j = s:find(a, 1, true)
	assert(i, "missing: " .. a:sub(1, 60)) assert(not s:find(a, j + 1, true), "twice: " .. a:sub(1, 60))
	return s:sub(1, i - 1) .. b .. s:sub(j + 1)
end
local function hair(src, map)
	for id, h in map do
		local a = assert(src:find('Id = "' .. id .. '"', 1, true), id)
		local b, c = src:find("Hair = %d+", a)
		local nx = src:find('Id = "', a + 5, true)
		assert(b and (not nx or b < nx), id)
		src = src:sub(1, b - 1) .. "Hair = " .. h .. src:sub(c + 1)
	end
	return src
end
local JOBS = {}
JOBS.Streets = { 1066975694, 1649927367, function(s)
	return swap(s, "			if hit and hit.Position.Y >= low and hit.Position.Y <= high then", "			-- npc3: nobody walks through a stream while there is a bridge\n			if hit and hit.Material == Enum.Material.Water then hit = nil end\n			if hit and hit.Position.Y >= low and hit.Position.Y <= high then")
end }
JOBS.Looks = { 4001134451, 3001932338, function(s)
	s = swap(s, "				local surface = plain.Dye and string.find(kind, \"^Sleeve\")", [[				-- npc3: a band around the arm goes over the sleeve, not under it
				local lift = 0
				if kind == "Headband" and string.find(limb, "Arm") then
					local wide = 0
					for _, other in outfit:GetChildren() do
						if other:IsA("Accessory") and other:GetAttribute("Limb") == limb and string.find(other:GetAttribute("Part") or other.Name, "^Sleeve") and not table.find(without, other:GetAttribute("Part") or other.Name) then
							wide = math.max(wide, other.Handle.Size.X * ratio.X, other.Handle.Size.Z * ratio.Z)
						end
					end
					if wide > 0 then part.Size = Vector3.new(math.max(part.Size.X, wide + 0.08), part.Size.Y, math.max(part.Size.Z, wide + 0.05)) lift = -0.03 end
				end
				local surface = plain.Dye and string.find(kind, "^Sleeve")]])
	return swap(s, "limb, off * CFrame.new(at.Position * (part.Size / item.Handle.Size)) * at.Rotation, model)", "limb, off * CFrame.new(at.Position * (part.Size / item.Handle.Size)) * at.Rotation * CFrame.new(0, 0, lift), model)")
end }
JOBS.SandPlan = { 2057117637, 39266385, function(s)
	return hair(s, { fumiyo = 36, nui = 30, kiyora = 7, osen = 11, ranko = 27, isako = 36, koma = 12, tetsuji = 4, haruma = 21, kosuke = 15, daikichi = 3 })
end }
JOBS.MistPlan = { 3624028070, 2275625755, function(s)
	return hair(s, { sawa = 7, kazue = 30, chise = 27, otaki = 36, matsue = 11, tomoe = 12, ruka = 11, itsuki = 17, nagisa = 36, kisuke = 16, ritsu = 30, wataru = 4, kaya = 27, isoko = 7, tane = 6, hayato = 27 })
end }
JOBS.LeafPlan = { 1476453753, 1953992973, function(s)
	s = swap(s, "bench_west = { -66, 24092.5, -40, 24092.5,", "bench_west = { -66, 24094.2, -40, 24094.2,")
	s = swap(s, "	-- the mission desk and the south classroom\n", "	-- the mission desk (npc4: on the low platform behind it, so the clerk shows from the chest up) and the south classroom\n	desk = { -50, 23986.6, -50, 24000, Y = 302.3, Room = \"hall\", Reach = 10 }, back = { -69, 23984, -60, 23984, Y = 301.05, Room = \"hall\", Inside = true },\n")
	s = swap(s, "	-- work outside\n", [[	-- npc3: customers in front of the counters and people who stop for a word in the main street
	buy_noodle = { -13.5, 24150, -20, 24150 }, buy_tea = { 13.5, 24142, 20, 24142 }, buy_smith = { 13.5, 24173, 20, 24173 }, buy_herb = { -13.5, 24205, -20, 24205 },
	chat_a = { -6.6, 24157.8, -3.2, 24159 }, chat_b = { -3.2, 24159, -6.6, 24157.8 },
	-- work outside
]])
	s = swap(s, "	-- mornings in the classroom, afternoons", "	yasu = { { 6.5, { \"market_w\", \"buy_smith\", \"hall_steps2\", \"street_low\", \"stall_e\", \"forge_step\" }, \"carry\", 9 }, { 12, \"tea_d\", \"tea\" }, { 13, { \"gate_in2\", \"buy_noodle\", \"market_e\", \"west_road2\", \"stall_w\" }, \"carry\", 9 }, { 19, \"home_h\", \"stand\" } },\n	kayo = { { 7, \"market_w\", \"stand\" }, { 8.5, \"chat_a\", \"talk\" }, { 11.5, \"beds_w\", \"garden\" }, { 14, \"wash_talk_a\", \"talk\" }, { 17.5, \"stall_e\", \"stand\" }, { 19, \"home_c\", \"stand\" } },\n	tatsuo = { { 6.8, \"forge_step\", \"carry\" }, { 8.5, \"chat_b\", \"talk\" }, { 11.5, \"noodles_seat2\", \"tea\" }, { 12.6, { \"far_west\", \"well\", \"west_road\" }, \"carry\", 12 }, { 16, \"wash_talk_b\", \"talk\" }, { 18.5, \"tea_b\", \"tea\" }, { 21.5, \"home_c\", \"stand\" } },\n	mame = { { 9, { \"street_mid\", \"plaza_n\", \"buy_noodle\", \"street_low\" }, \"play\", 5 }, { 12.2, { \"play_d\", \"play_a\", \"play_b\", \"play_c\" }, \"play\", 5 }, { 17.6, \"dumpling_edge\", \"stand\" }, { 19, \"home_h\", \"stand\" } },\n	-- mornings in the classroom, afternoons")
	s = swap(s, '{ 7.2, { "canal_look", "bridge_s", "hall_steps" }, "sweep", 22 }', '{ 7.2, { "street_low", "street_mid", "gate_in2" }, "sweep", 22 }')
	s = swap(s, '{ 13, { "gate_in2", "street_low", "market_w" }, "sweep", 22 }', '{ 13, { "canal_look", "bridge_s", "hall_steps" }, "sweep", 22 }')
	s = swap(s, '{ 11, { "stall_e", "market_w", "plaza_talk_b" }, "stand", 16 }', '{ 11, { "buy_smith", "stall_e", "buy_herb" }, "stand", 16 }')
	s = swap(s, '{ 8, { "market_w", "stall_w", "plaza_w", "hall_steps2", "market_e", "stall_e" }, "stand", 13 }', '{ 8, { "buy_tea", "market_w", "buy_noodle", "stall_w", "buy_herb", "market_e" }, "stand", 13 }')
	s = swap(s, '{ 10, "inn_a", "stand" }, { 13, "inn_b", "sweep" }', '{ 10, { "inn_a", "buy_tea", "market_e" }, "stand", 18 }, { 13, "inn_b", "sweep" }')
	local i = assert(s:find("LeafPlan.Hair = {", 1, true))
	local j = assert(s:find("\n}", i, true))
	return s:sub(1, i - 1) .. [[LeafPlan.Hair = {
	-- npc4: only styles that leave both eyes free (looked at from the front, 6 studs): women 6 7 11 12 27 30 36, men 3 4 15 16 17 18 19 20 21 31 34
	tokue = 6, orie = 30, mitsu = 36, hamako = 11, otsuya = 12, kayo = 27, umeko = 6, shizue = 7, chie = 7, fusae = 11, suzume = 11, ayane = 36,
	shiori = 30, nozomi = 12, nagi = 27, hisae = 30, wakana = 27, chika = 36,
	kanbei = 18, sadao = 20, heikichi = 31, genta = 15, tatsuo = 16, yasu = 21, tamotsu = 34, shokichi = 20, mame = 4, raizo = 19, dosan = 4, morio = 31,
	kenta = 3, sota = 21, masaki = 3, isamu = 16, rokuro = 18, ginpei = 0, toma = 17,]] .. s:sub(j)
end }
local out = {}
for name, job in JOBS do
	local m = N:FindFirstChild(name)
	if not m then table.insert(out, name .. ": not here") continue end
	local now = hash(m.Source)
	if now == job[2] then table.insert(out, name .. ": already new") continue end
	if now ~= job[1] then table.insert(out, name .. ": OTHER VERSION, not touched") continue end
	local src = job[3](m.Source)
	assert(loadstring(src), name)
	if hash(src) ~= job[2] then table.insert(out, `{name}: result differs from the Leaf ({#src}, {hash(src)}), not written`) continue end
	if WRITE then
		local old = m:Clone()
		old.Name = "KuraiNPC" .. name .. "_npc4_2026-12-23"
		old.Parent = OLD
		SES:UpdateSourceAsync(m, function() return src end)
		assert(m.Source == src, name)
	end
	table.insert(out, name .. ": new")
end
-- a village file that is its own copy of a plan (KuraiNPCPeople.Sand, .Mist) needs the same hair: report only
local people = game:GetService("ServerScriptService"):FindFirstChild("KuraiNPCPeople")
for _, m in people and people:GetChildren() or {} do
	for _, name in { "SandPlan", "MistPlan" } do
		if m:IsA("ModuleScript") and hash(m.Source) == JOBS[name][1] then table.insert(out, `KuraiNPCPeople.{m.Name} is the old {name}: copy the new source into it`) end
	end
end
return table.concat(out, "\n")
