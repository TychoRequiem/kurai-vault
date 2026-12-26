-- KuraiJutsuBook 2026-12-23: every elemental jutsu that can be learned, with its own handsigns. Used by server and client.
-- A jutsu is a fixed set of nature, form and modifiers from ClassData.Jutsu, so the numbers and effects live there.
-- Signs: the keys 1-6 in order. The last sign belongs to the nature (1 Fire, 2 Wind, 3 Lightning, 4 Earth, 5 Water).
-- No combination may be the start of another one: Book.check() tests that.
-- Saved inside OwnedParts as "jutsu:<id>" (learned) and "study:<id>:<times practised>".
local Book = { List = {}, ById = {}, ByNature = {}, Natures = { "Fire", "Wind", "Lightning", "Earth", "Water" } }

Book.Ranks = {
	E = { Order = 1, Practice = 2, Tier = "Academy" },
	D = { Order = 2, Practice = 3, Tier = "Academy" },
	C = { Order = 3, Practice = 4, Tier = "Genin" },
	B = { Order = 4, Practice = 6, Tier = "Chunin" },
	A = { Order = 5, Practice = 8, Tier = "Jonin" },
}
Book.Tiers = { Academy = 1, Genin = 2, Chunin = 3, Jonin = 4, Top = 5 }
-- KuraiInkJutsu 2026-12-24: no longer taught, because another one took its place. Whoever knows it keeps it.
Book.Retired = { Fire_Breath = "Fire_Tongue" }

-- key, name, rank, signs, form code, modifier codes, description. The order is the order a teacher teaches them.
-- The three last ones of every nature belong to a Ninjutsu subclass (form 66).
local ROWS = {
	Fire = {
		{ "Ember", "Fireball", "E", "321", "1", {}, "A breath held for a moment, then a rolling ball of fire." },
		{ "Breath", "Furnace Breath", "D", "461", "2", {}, "A steady stream of flame from deep in the lungs." },
		{ "Tongue", "Tongue of Flame", "D", "231", "1", {}, "One short breath of fire, close enough to feel." },
		{ "Screen", "Flame Screen", "D", "541", "5", {}, "A wall of fire between you and them." },
		{ "Bonfire", "Bonfire Sphere", "C", "2151", "1", { "1" }, "A great ball of fire. Slow, heavy and hard to miss with." },
		{ "Sparks", "Scattering Sparks", "C", "2341", "1", { "3" }, "Three smaller fires that spread as they fly." },
		{ "Tide", "Cinder Tide", "C", "5351", "3", {}, "Fire that rolls over the ground in front of you." },
		{ "Mantle", "Burning Mantle", "B", "62151", "63", {}, "Fire worn like a coat. Whoever comes close pays for it." },
		{ "Rain", "Rain of Cinders", "B", "56231", "64", { "61" }, "Fire falls from above and keeps burning where it lands." },
		{ "Dragon", "Kiln Dragon", "A", "156151", "66", {}, "A dragon of flame that hunts one enemy.", "Elementalist" },
		{ "Twins", "Blazing Twins", "A", "152461", "66", {}, "Burning copies of yourself that throw themselves at the enemy.", "BattleNinja" },
		{ "Seals", "Seal of Five Fires", "A", "543451", "66", {}, "A ring of seals that opens fire on whoever stands in it.", "Professor" },
	},
	Wind = {
		{ "Gust", "Cutting Gust", "E", "432", "1", {}, "One stroke of packed air that cuts through whoever stands in it." },
		{ "Coil", "Coiled Wind", "D", "132", "1", {}, "Air wound into a hollow ball. It comes undone where it lands." },
		{ "Gale", "Long Gale", "D", "362", "2", {}, "A stream of wind that reaches further than the others." },
		{ "Veil", "Wind Veil", "D", "512", "5", {}, "Air packed so tight that it stops what is thrown at it." },
		{ "Sickle", "Passing Sickle", "C", "1542", "4", { "63" }, "A blade of wind that goes through one and on to the next." },
		{ "Swirl", "Seeking Swirl", "C", "6152", "1", { "4" }, "A small whirl that bends towards its target." },
		{ "Sweep", "Field Sweep", "C", "6362", "3", {}, "One broad stroke that empties the ground in front of you." },
		{ "Eye", "Eye of the Storm", "B", "56432", "61", {}, "A dome of turning air. Inside it is quiet." },
		{ "Blades", "Hundred Blades", "B", "64632", "64", {}, "Blades of wind that drop on a wide area." },
		{ "Dragon", "Gale Dragon", "A", "143252", "66", {}, "A dragon of wind that hunts one enemy.", "Elementalist" },
		{ "Twins", "Whirlwind Twins", "A", "141232", "66", {}, "Copies of yourself, carried at the enemy by the wind.", "BattleNinja" },
		{ "Seals", "Seal of Five Winds", "A", "532452", "66", {}, "A ring of seals that cuts whoever stands in it.", "Professor" },
	},
	Lightning = {
		{ "Spark", "Thunderbolt", "E", "643", "1", {}, "It gathers in the raised hand, and then it strikes from above." },
		{ "Pearl", "Storm Pearl", "D", "513", "1", {}, "A knot of lightning, thrown by hand." },
		{ "Needle", "Thunder Needle", "D", "123", "4", {}, "A thin spear of lightning." },
		{ "Wire", "Live Wire", "D", "453", "2", {}, "A line of current that holds on to what it touches." },
		{ "Lance", "Storm Lance", "C", "3263", "4", { "5" }, "Gather it in the hand first, then let the spear go." },
		{ "Snare", "Sleeping Thunder", "C", "4653", "65", {}, "Lightning left in the ground, waiting for a foot." },
		{ "Fork", "Forked Bolt", "C", "4143", "1", { "3" }, "One bolt from the hand that splits towards whoever stands close together." },
		{ "Skin", "Thunder Skin", "B", "64123", "63", {}, "A charge over the whole body. Touching you hurts." },
		{ "Sky", "Breaking Sky", "B", "12423", "64", { "2" }, "Lightning that comes down on a wide area, fast." },
		{ "Dragon", "Storm Dragon", "A", "152513", "66", {}, "A dragon of lightning that hunts one enemy.", "Elementalist" },
		{ "Twins", "Thunder Twins", "A", "353413", "66", {}, "Copies of yourself that strike like lightning.", "BattleNinja" },
		{ "Seals", "Seal of Five Storms", "A", "312163", "66", {}, "A ring of seals that strikes whoever stands in it.", "Professor" },
	},
	Earth = {
		{ "Stone", "Thrown Stone", "E", "624", "1", {}, "A stone pulled from the ground and thrown." },
		{ "Rampart", "Earth Wall", "D", "254", "5", {}, "A wall of earth. The strongest of its kind." },
		{ "Thorns", "Rising Thorns", "D", "214", "1", {}, "Stone that breaks out of the soil, one point after the other." },
		{ "Spike", "Stone Spike", "D", "164", "4", {}, "A spear of rock, slow and heavy." },
		{ "Boulder", "Rolling Boulder", "C", "2324", "1", { "1" }, "More rock than anyone wants to stop." },
		{ "Pit", "Hungry Ground", "C", "4624", "65", {}, "Ground that waits, then bites." },
		{ "Tremor", "Walking Tremor", "C", "3614", "3", {}, "The ground itself moves at them." },
		{ "Shell", "Stone Shell", "B", "13434", "61", {}, "A dome of rock over your head." },
		{ "Hide", "Granite Hide", "B", "26534", "63", {}, "Skin like stone." },
		{ "Dragon", "Mountain Dragon", "A", "212424", "66", {}, "A dragon of rock that hunts one enemy.", "Elementalist" },
		{ "Twins", "Clay Twins", "A", "146364", "66", {}, "Copies of clay that throw themselves at the enemy.", "BattleNinja" },
		{ "Seals", "Seal of Five Stones", "A", "161464", "66", {}, "A ring of seals that throws stone at whoever stands in it.", "Professor" },
	},
	Water = {
		{ "Drop", "Water Ball", "E", "245", "1", {}, "A ball of heavy water that bursts over whoever it meets." },
		{ "Spring", "Wellspring", "D", "415", "1", {}, "Water that breaks out of the ground under their feet." },
		{ "Jet", "River Jet", "D", "635", "2", {}, "A stream of water that pushes them back." },
		{ "Curtain", "Falling Curtain", "D", "425", "5", {}, "Water that falls and does not stop falling." },
		{ "Tide", "Rising Tide", "C", "2135", "3", { "1" }, "A wave that takes the whole street with it." },
		{ "Double", "Water Double", "C", "3545", "62", {}, "A copy of yourself, made of water." },
		{ "Running", "Running Rain", "C", "3465", "1", { "3" }, "Three shots of water, close together." },
		{ "Bell", "Still Water Bell", "B", "51425", "61", {}, "A dome of water that swallows what hits it." },
		{ "Downpour", "Black Downpour", "B", "15135", "64", { "1" }, "Rain with weight, over a wide area." },
		{ "Dragon", "River Dragon", "A", "352425", "66", {}, "A dragon of water that hunts one enemy.", "Elementalist" },
		{ "Twins", "Twin Currents", "A", "162415", "66", {}, "Copies of water that throw themselves at the enemy.", "BattleNinja" },
		{ "Seals", "Seal of Five Rivers", "A", "263125", "66", {}, "A ring of seals that opens water on whoever stands in it.", "Professor" },
	},
}

-- KuraiClanJutsu 2026-12-25 (SmexyWaffles): jutsu that run in the blood. Same rows as above, with the nature in front. Only that clan can learn them, in this order, whatever its class and natures are.
-- Their names are our own, except Lightning Cloak (NI2's name, SmexyWaffles 2026-12-26; its id stays Blood). Old tools they replace: vault-inbox/2026-12-25-waffles-clan-jutsu.md
local CLANS = {
	Rai = {
		{ "Lightning", "Tread", "Thunder Tread", "D", "253", "3", {}, "One stamp, and the ground carries it to everyone near. Only the Rai can do this." },
		{ "Lightning", "Blood", "Lightning Cloak", "C", "5223", "63", {}, "The storm in the blood of the Rai wakes up. Faster, harder, and it hits back harder too." },
		{ "Lightning", "Ram", "Storm Ram", "B", "44163", "4", {}, "The Rai do not run at an enemy. They are here, and then they are behind him." },
	},
}

-- KuraiInkJutsu 2026-12-23: the jutsu made new, with their own move and numbers (ServerScriptService.Kurai.Abilities.Jutsu.InkJutsu).
-- wind = the moment between the last sign and the move. Sizes in studs. Chakra and recovery still come from the form code.
local MOVES = {
	Earth_Rampart = { "Rampart", { wind = 0.5, range = 34, width = 18, height = 12.5, thick = 5.5, radius = 9, damage = 8, hp = 150, duration = 10 } },
	Water_Drop = { "Fireball", { wind = 0.4, speed = 48, range = 100, size = 4.2, damage = 15, splash = 5.5 } },
	Water_Spring = { "Strike", { wind = 0.6, range = 50, radius = 4.5, damage = 18 } },
	Water_Tide = { "Wave", { wind = 0.4, speed = 34, range = 48, width = 16, height = 9, damage = 22, knockback = 55 } },
	Water_Jet = { "Blade", { wind = 0.4, speed = 70, range = 32, size = 2.2, damage = 14, knockback = 45, anim = "ReleasePush" } },
	Fire_Ember = { "Fireball", { wind = 0.34, speed = 58, range = 100, size = 4.2, damage = 16, splash = 5.5 } }, -- KuraiFireFaster 2026-12-24 (owner: "a little bit faster"): was 0.4 and 48
	Fire_Sparks = { "Volley", { wind = 0.4, speed = 48, range = 70, size = 2.1, damage = 5.5, fan = 7, gap = 0.15 } },
	Fire_Tongue = { "Fireball", { wind = 0.4, speed = 30, range = 17, size = 4, damage = 15, pierce = true, knockback = 15 } },
	Earth_Stone = { "Blade", { wind = 0.45, speed = 56, range = 80, size = 3.6, damage = 15, knockback = 25 } },
	Earth_Spike = { "Blade", { wind = 0.6, speed = 44, range = 80, size = 3, damage = 18, knockback = 30, anim = "ReleaseRaise" } },
	Earth_Thorns = { "Wave", { wind = 0.45, speed = 45, range = 22, width = 6, height = 5.2, damage = 15, knockback = 15, anim = "ReleaseGroundSlam", short = 2 } },
	Lightning_Pearl = { "Blade", { wind = 0.35, speed = 70, range = 80, size = 2.6, damage = 14 } },
	Lightning_Needle = { "Blade", { wind = 0.3, speed = 160, range = 70, size = 1.2, damage = 14 } },
	Lightning_Spark = { "Strike", { wind = 0.6, range = 60, radius = 7, damage = 18 } },
	Lightning_Fork = { "Fork", { wind = 0.4, speed = 240, range = 40, size = 1.6, fan = 24, near = 18, damage = 14 } },
	-- KuraiOldThree 2026-12-25: numbers of the old forms: 8 x 1.5, 18 x 1.8 after 1.2 s, 9 strikes of 8 and at most 3 each
	Lightning_Wire = { "Wire", { wind = 0.2, ticks = 8, gap = 0.09, speed = 300, range = 45, fan = 16, size = 1.6, damage = 1.5, knockback = 6 } },
	Lightning_Lance = { "Lance", { wind = 1.2, speed = 238, range = 140, size = 1.2, damage = 32.4, pierce = true, knockback = 14 } },
	Lightning_Sky = { "Sky", { wind = 0.3, range = 90, radius = 16, drops = 9, over = 1.4, warn = 0.3, splash = 4.5, damage = 8, most = 3 } },
	-- KuraiOldForms 2026-12-25 (SmexyWaffles): the older jutsu. Numbers of the old forms; Skin really hurts now (before, nothing read its 6)
	Lightning_Snare = { "Trap", { wind = 0.4, range = 40, arm = 0.6, trigger = 5, splash = 7, damage = 22, duration = 30 } },
	Lightning_Skin = { "Mantle", { wind = 0.35, duration = 10, reach = 5, every = 2, damage = 6, knockback = 8, stun = 0.2 } },
	Lightning_Dragon = { "Dragon", { wind = 0.7, speed = 84, range = 160, size = 4.5, homing = 3, damage = 40, splash = 6, knockback = 35 } },
	Lightning_Twins = { "Twins", { wind = 0.4, count = 3, speed = 53, duration = 6, every = 0.9, reach = 4.5, acquire = 45, blows = 2, damage = 12, knockback = 12 } },
	Lightning_Seals = { "Seals", { wind = 0.35, range = 45, count = 3, ring = 9, delay = 1, speed = 126, reach = 40, size = 2.4, damage = 16, splash = 3 } },
	Fire_Breath = { "Stream", { wind = 0.35, ticks = 8, gap = 0.09, speed = 95, range = 45, size = 1.6, damage = 1.5, knockback = 6 } },
	Fire_Screen = { "Screen", { wind = 0.4, range = 45, width = 24, height = 15, thick = 6, hp = 100, duration = 10 } },
	Fire_Bonfire = { "Fireball", { wind = 0.6, speed = 46, range = 120, size = 6.4, damage = 19.6, splash = 7 } },
	Fire_Tide = { "Wave", { wind = 0.4, speed = 55, range = 60, width = 14, height = 5, damage = 20, knockback = 30, short = 3 } },
	Fire_Mantle = { "Mantle", { wind = 0.35, duration = 10, reach = 5, every = 2, damage = 3, knockback = 4, stun = 0.1 } },
	Fire_Rain = { "Rain", { wind = 0.4, range = 90, radius = 16, drops = 9, over = 1.4, warn = 0.5, splash = 5.6, damage = 6.4, most = 3, stay = 4, burn = 1.5 } },
	Fire_Dragon = { "Dragon", { wind = 0.7, speed = 60, range = 160, size = 4.5, homing = 3, damage = 40, splash = 7.5, knockback = 35 } },
	Fire_Twins = { "Twins", { wind = 0.4, count = 3, speed = 38, duration = 6, every = 0.9, reach = 4.5, acquire = 45, blows = 2, damage = 12, knockback = 12 } },
	Fire_Seals = { "Seals", { wind = 0.35, range = 45, count = 3, ring = 9, delay = 1, speed = 90, reach = 40, size = 2.4, damage = 16, splash = 3.75 } },
	Wind_Veil = { "Screen", { wind = 0.4, range = 45, width = 24, height = 15, thick = 6, hp = 100, duration = 10 } },
	Wind_Swirl = { "Dragon", { wind = 0.35, speed = 85, range = 168, size = 2.4, homing = 4.5, damage = 12.6, splash = 3.5, knockback = 22, anim = "ReleaseThrow" } },
	Wind_Sweep = { "Wave", { wind = 0.4, speed = 55, range = 84, width = 14, height = 5, damage = 20, knockback = 30, short = 3 } },
	Wind_Eye = { "Dome", { wind = 0.35, radius = 9, hp = 140, duration = 8 } },
	Wind_Blades = { "Rain", { wind = 0.4, range = 90, radius = 16, drops = 9, over = 1.4, warn = 0.4, splash = 4.5, damage = 8, most = 3 } },
	Wind_Dragon = { "Dragon", { wind = 0.7, speed = 60, range = 224, size = 4.5, homing = 3, damage = 40, splash = 6, knockback = 35 } },
	Wind_Twins = { "Twins", { wind = 0.4, count = 3, speed = 38, duration = 6, every = 0.9, reach = 4.5, acquire = 45, blows = 2, damage = 12, knockback = 12 } },
	Wind_Seals = { "Seals", { wind = 0.35, range = 45, count = 3, ring = 9, delay = 1, speed = 90, reach = 56, size = 2.4, damage = 16, splash = 3 } },
	Earth_Boulder = { "Roll", { wind = 0.6, speed = 46, range = 90, size = 6.4, damage = 19.6, splash = 5.6, knockback = 35 } },
	Earth_Pit = { "Trap", { wind = 0.4, range = 40, arm = 0.6, trigger = 5, splash = 7, damage = 22, duration = 30 } },
	Earth_Tremor = { "Wave", { wind = 0.45, speed = 44, range = 60, width = 14, height = 5, damage = 20, knockback = 30, anim = "ReleaseGroundSlam", short = 3 } },
	Earth_Shell = { "Dome", { wind = 0.35, radius = 9, hp = 210, duration = 8 } },
	Earth_Hide = { "Mantle", { wind = 0.35, duration = 10, guard = 0.7 } },
	Earth_Dragon = { "Dragon", { wind = 0.75, speed = 48, range = 160, size = 4.5, homing = 3, damage = 40, splash = 6, knockback = 35 } },
	Earth_Twins = { "Twins", { wind = 0.4, count = 3, speed = 30, duration = 6, every = 0.9, reach = 4.5, acquire = 45, blows = 2, damage = 12, knockback = 12 } },
	Earth_Seals = { "Seals", { wind = 0.35, range = 45, count = 3, ring = 9, delay = 1, speed = 72, reach = 40, size = 2.4, damage = 16, splash = 3 } },
	Water_Curtain = { "Screen", { wind = 0.4, range = 45, width = 24, height = 15, thick = 6, hp = 100, duration = 10 } },
	Water_Double = { "Twins", { wind = 0.4, count = 1, speed = 38, duration = 6, every = 0.9, reach = 4.5, acquire = 45, blows = 4, damage = 10, knockback = 12 } },
	Water_Running = { "Volley", { wind = 0.4, speed = 85, range = 120, size = 2.4, damage = 7, splash = 3.5, fan = 7, gap = 0.12 } },
	Water_Bell = { "Dome", { wind = 0.35, radius = 9, hp = 140, duration = 8 } },
	Water_Downpour = { "Rain", { wind = 0.4, range = 90, radius = 25.6, drops = 9, over = 1.4, warn = 0.45, splash = 4.5, damage = 11.2, most = 3 } },
	Water_Dragon = { "Dragon", { wind = 0.7, speed = 60, range = 160, size = 4.5, homing = 3, damage = 40, splash = 6, knockback = 35 } },
	Water_Twins = { "Twins", { wind = 0.4, count = 3, speed = 38, duration = 6, every = 0.9, reach = 4.5, acquire = 45, blows = 2, damage = 12, knockback = 12 } },
	Water_Seals = { "Seals", { wind = 0.35, range = 45, count = 3, ring = 9, delay = 1, speed = 90, reach = 40, size = 2.4, damage = 16, splash = 3 } },
	-- KuraiClanJutsu 2026-12-25: cost and cool = chakra and seconds to recover, instead of those of the form
	Rai_Tread = { "Tread", { wind = 0.35, radius = 12, damage = 15, knockback = 10, stun = 0.9, cost = 25, cool = 12 } },
	Rai_Blood = { "Mantle", { wind = 0.45, duration = 15, guard = 0.9, speed = 5, tai = 1.1, cost = 45, cool = 30 } },
	Rai_Ram = { "Ram", { wind = 0.45, range = 40, width = 5, damage = 35, knockback = 60, stun = 1.2, cost = 45, cool = 22 } },
	Wind_Gust = { "Blade", { wind = 0.3, speed = 120, range = 64, size = 10, damage = 13, pierce = true, knockback = 30 } },
	Wind_Gale = { "Blade", { wind = 0.4, speed = 95, range = 75, size = 9, damage = 12, pierce = true, knockback = 45, anim = "ReleasePush" } },
	Wind_Coil = { "Fireball", { wind = 0.4, speed = 95, range = 90, size = 3.8, damage = 18, splash = 5.5 } },
	Wind_Sickle = { "Blade", { wind = 0.4, speed = 80, range = 70, size = 14, damage = 16, pierce = true, knockback = 14 } },
}

for _, nature in Book.Natures do
	Book.ByNature[nature] = {}
	for _, r in ROWS[nature] do
		local jutsu = { Id = nature .. "_" .. r[1], Nature = nature, Name = r[2], Rank = r[3], Signs = r[4], Form = r[5], Mods = r[6], Desc = r[7], Sub = r[8] }
		local own = MOVES[jutsu.Id]
		if own then jutsu.Move, jutsu.Values = own[1], own[2] end
		table.insert(Book.List, jutsu)
		table.insert(Book.ByNature[nature], jutsu)
		Book.ById[jutsu.Id] = jutsu
	end
end

-- KuraiClanJutsu 2026-12-25: they stand under their nature in the book of whoever knows them
Book.ByClan = {}
for clan, rows in CLANS do
	Book.ByClan[clan] = {}
	for _, r in rows do
		local jutsu = { Id = clan .. "_" .. r[2], Clan = clan, Nature = r[1], Name = r[3], Rank = r[4], Signs = r[5], Form = r[6], Mods = r[7], Desc = r[8] }
		local own = MOVES[jutsu.Id]
		if own then jutsu.Move, jutsu.Values = own[1], own[2] end
		table.insert(Book.List, jutsu)
		table.insert(Book.ByNature[jutsu.Nature], jutsu)
		table.insert(Book.ByClan[clan], jutsu)
		Book.ById[jutsu.Id] = jutsu
	end
end

-- what is saved -> learned { [id] = true }, studied { [id] = times practised }
function Book.read(owned)
	local learned, studied = {}, {}
	for _, item in owned or {} do
		if type(item) ~= "string" then continue end
		local id = item:match("^jutsu:([%w_]+)$")
		if id and Book.ById[id] then learned[id] = true end
		local sid, n = item:match("^study:([%w_]+):(%d+)$")
		if sid and Book.ById[sid] then studied[sid] = tonumber(n) end
	end
	return learned, studied
end

-- the pieces the executor works with: nature, form, part of the subclass (or nil), modifiers
function Book.resolve(jutsu, ClassData)
	local J = ClassData.Jutsu
	local nature
	for _, n in J.Natures do if n.id == jutsu.Nature then nature = n end end
	local form = J.Forms[jutsu.Form]
	local part = form and form.bySubclass and ClassData.Parts[form.bySubclass[jutsu.Sub]] or nil
	local mods = {}
	for _, code in jutsu.Mods do table.insert(mods, J.Modifiers[code]) end
	return nature, form, part, mods
end

-- chakra and seconds to recover, before the caster's own stats
function Book.numbers(jutsu, ClassData)
	if jutsu.Values and jutsu.Values.cost then return jutsu.Values.cost, jutsu.Values.cool end -- KuraiClanJutsu
	local _, form, part, mods = Book.resolve(jutsu, ClassData)
	local cost = part and (part.chakra or 0) > 0 and part.chakra or form.base.chakra or 0
	local wait = math.max(form.cooldown or 0, part and part.cooldown or 0)
	for _, m in mods do
		cost *= m.mult and m.mult.chakra or 1
		wait += m.cooldownAdd or 0
	end
	return cost, wait
end

-- times to practise before it is learned; the Ninjutsu class needs half
function Book.practice(jutsu, classId)
	local n = Book.Ranks[jutsu.Rank].Practice
	return classId == "Ninjutsu" and math.ceil(n / 2) or n
end

-- "321" -> "3  2  1"
function Book.spaced(signs, gap)
	return table.concat(string.split(signs, ""), gap or "  ")
end

-- for tests: a list of everything that is wrong
function Book.check(ClassData)
	local bad = {}
	for i, a in Book.List do
		if not a.Signs:match("^[1-6]+$") then table.insert(bad, a.Id .. " signs") end
		local nature, form, part, mods = Book.resolve(a, ClassData)
		if not nature or not form or #mods ~= #a.Mods or a.Sub and not part then table.insert(bad, a.Id .. " pieces") end
		for j, b in Book.List do
			if i ~= j and b.Signs:sub(1, #a.Signs) == a.Signs then table.insert(bad, a.Id .. " starts " .. b.Id) end
		end
	end
	return bad
end

return Book
