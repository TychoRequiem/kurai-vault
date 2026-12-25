-- KuraiCloth3 2026-12-24: Orie and Shizue of the Leaf wear the new wrap top.
-- KuraiClothing 2026-12-23. Clothes of people who are not shinobi: robes, skirts, aprons, short coats, plain sandals. No headband, no pouches, no wraps.
-- Citizens.For(id, sex, age) gives an outfit folder (Shirt, Pants, Accessories). It is kept and shared: clone from it, never destroy it.
-- Same person, same clothes. Someone with a job of their own: one line in PEOPLE. Everybody else is put together from CUTS and DYES.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Citizens = {}
local SHIRT, PANTS = "rbxassetid://101284193682044", "rbxassetid://135614289945013"
local LONG = "rbxassetid://84474681524640" -- drawn trousers down to the ankle, for under a long coat
local function rgb(r, g, b) return Color3.new(r, g, b) end
local INDIGO, RUST, MOSS, OCHRE, PLUM, CREAM = rgb(.29, .34, .46), rgb(.55, .36, .29), rgb(.42, .45, .34), rgb(.67, .56, .38), rgb(.43, .34, .41), rgb(.87, .83, .74)
local EARTH, ASH, INK, SKY, CLAY, LEAF = rgb(.46, .39, .32), rgb(.60, .59, .56), rgb(.27, .27, .30), rgb(.48, .54, .60), rgb(.64, .51, .44), rgb(.36, .41, .37)
local WHITE = rgb(1, 1, 1)

-- Kit names without R/L stand for both sides. shirt, pants: colour of the drawn cloth underneath.
local PEOPLE = {
	tokue = { shirt = OCHRE, pants = EARTH, LapelVest = OCHRE, RobeSleeve = OCHRE, Skirt = EARTH, WideSash = CREAM, ApronLeg = CREAM, PlainSandal = INK }, -- provisions
	kanbei = { shirt = ASH, pants = INK, SleeveShort = ASH, LeatherApron = WHITE, LeatherLeg = WHITE, LongLeg = INK, HeadTie = CREAM, PlainSandal = INK }, -- smith
	orie = { shirt = CREAM, pants = INDIGO, WrapTop = CREAM, RobeSleeve = CREAM, Skirt = INDIGO, SideSash = CLAY, SashTail = CLAY, PlainSandal = RUST }, -- cloth
	sadao = { shirt = CREAM, pants = INK, ShortCoat = PLUM, RobeSleeve = PLUM, Skirt = INK, PlainSandal = INK }, -- seals
	mitsu = { shirt = MOSS, pants = MOSS, long = true, Coat = CREAM, CoatTail = CREAM, SleeveLong = CREAM, WideSash = MOSS, HeadTie = MOSS, PlainSandal = EARTH }, -- herbs
	tamotsu = { shirt = CLAY, pants = EARTH, LapelVest = SKY, SleeveShort = SKY, SkirtShort = SKY, WideSash = EARTH, HeadTie = CREAM, PlainSandal = INK }, -- sweeper
	shizue = { shirt = CREAM, pants = RUST, WrapTop = CREAM, RobeSleeve = CREAM, Skirt = RUST, SideSash = RUST, SashTail = RUST, PlainSandal = RUST }, -- shrine
	mame = { shirt = RUST, pants = INDIGO, LapelVest = RUST, SleeveShort = RUST, TrouserShort = INDIGO, WideSash = OCHRE, PlainSandal = EARTH }, -- child
	-- npc2 2026-12-23: the rest of the Leaf, so no two people who stand together look alike
	heikichi = { shirt = CREAM, pants = EARTH, SleeveShort = CREAM, ApronTop = INDIGO, ApronLeg = INDIGO, LongLeg = EARTH, HeadTie = INDIGO, PlainSandal = INK }, -- noodle cart
	otsuya = { shirt = CLAY, pants = PLUM, SleeveShort = CLAY, ApronTop = CREAM, ApronLeg = CREAM, Skirt = PLUM, PlainSandal = RUST }, -- dumplings
	genta = { shirt = INK, pants = EARTH, LapelVest = INK, SleeveShort = INK, LongLeg = EARTH, WideSash = RUST, HeadTie = RUST, PlainSandal = INK }, -- grill
	hamako = { shirt = RUST, pants = INK, LapelVest = RUST, SleeveShort = RUST, Skirt = INK, WideSash = OCHRE, ApronLeg = CREAM, HeadTie = OCHRE, PlainSandal = INK }, -- noodle bar
	yasu = { shirt = MOSS, pants = EARTH, LapelVest = MOSS, SleeveShort = MOSS, LongLeg = EARTH, WideSash = INK, PlainSandal = EARTH }, -- porter
	tatsuo = { shirt = CREAM, pants = INDIGO, ShortCoat = INDIGO, SleeveLong = INDIGO, LongLeg = INDIGO, PlainSandal = INK }, -- roofs
	kayo = { shirt = SKY, pants = INDIGO, LapelVest = SKY, RobeSleeve = SKY, Skirt = INDIGO, WideSash = RUST, PlainSandal = EARTH },
	umeko = { shirt = PLUM, pants = PLUM, LapelVest = PLUM, RobeSleeve = PLUM, Skirt = PLUM, Shawl = CREAM, WideSash = OCHRE, PlainSandal = INK },
	shokichi = { shirt = CREAM, pants = EARTH, ShortCoat = MOSS, RobeSleeve = MOSS, LongLeg = EARTH, PlainSandal = INK },
	nagi = { shirt = OCHRE, pants = MOSS, LapelVest = OCHRE, SleeveShort = OCHRE, Skirt = MOSS, WideSash = CREAM, HeadTie = CREAM, PlainSandal = EARTH }, -- washing
	isamu = { shirt = EARTH, pants = MOSS, SleeveShort = EARTH, LeatherApron = WHITE, LeatherLeg = WHITE, LongLeg = MOSS, PlainSandal = INK }, -- joiner
	hisae = { shirt = CREAM, pants = PLUM, ShortCoat = CLAY, RobeSleeve = CLAY, Skirt = PLUM, PlainSandal = RUST },
	rokuro = { shirt = LEAF, pants = EARTH, LapelVest = LEAF, SleeveShort = LEAF, SkirtShort = LEAF, LongLeg = EARTH, WideSash = CREAM, HeadTie = CREAM, PlainSandal = EARTH }, -- gardens
	wakana = { shirt = CREAM, pants = SKY, LapelVest = CREAM, SleeveLong = CREAM, Skirt = SKY, WideSash = PLUM, PlainSandal = INK }, -- inn
	ginpei = { shirt = ASH, pants = INK, LapelVest = ASH, SleeveLong = ASH, LongLeg = INK, Shawl = MOSS, WideSash = INK, PlainSandal = INK },
	chika = { shirt = OCHRE, pants = OCHRE, LapelVest = OCHRE, SleeveShort = OCHRE, SkirtShort = OCHRE, WideSash = RUST, PlainSandal = INK },
	toma = { shirt = CREAM, pants = EARTH, ShortCoat = SKY, SleeveShort = SKY, TrouserShort = EARTH, PlainSandal = INK },
}

-- A = main colour, B = second colour, C = sash or tie, D = sandals
local CUTS = {
	M = {
		{ shirt = CREAM, pants = "B", ShortCoat = "A", SleeveLong = "A", LongLeg = "B", PlainSandal = "D" },
		{ shirt = "A", pants = "B", LapelVest = "A", SleeveShort = "A", SkirtShort = "A", WideSash = "C", PlainSandal = "D" },
		{ shirt = "A", pants = "B", LapelVest = "A", RobeSleeve = "A", LongLeg = "B", WideSash = "C", PlainSandal = "D" },
		{ shirt = "A", pants = "B", SleeveShort = "A", ApronTop = "C", ApronLeg = "C", LongLeg = "B", HeadTie = "C", PlainSandal = "D" },
		{ shirt = "A", pants = "B", LapelVest = "A", RobeSleeve = "A", Skirt = "A", WideSash = "C", PlainSandal = "D" },
	},
	F = {
		{ shirt = "A", pants = "A", LapelVest = "A", RobeSleeve = "A", Skirt = "A", WideSash = "C", PlainSandal = "D" },
		{ shirt = "A", pants = "B", LapelVest = "A", SleeveLong = "A", Skirt = "B", WideSash = "C", PlainSandal = "D" },
		{ shirt = "A", pants = "B", SleeveShort = "A", ApronTop = "C", ApronLeg = "C", Skirt = "B", PlainSandal = "D" },
		{ shirt = "A", pants = "B", ShortCoat = "A", RobeSleeve = "A", Skirt = "B", PlainSandal = "D" },
		{ shirt = "A", pants = "B", LapelVest = "A", SleeveShort = "A", SkirtShort = "A", LongLeg = "B", WideSash = "C", PlainSandal = "D" },
	},
	Old = {
		{ shirt = "A", pants = "B", LapelVest = "A", RobeSleeve = "A", Skirt = "A", Shawl = "C", WideSash = "B", PlainSandal = "D" },
		{ shirt = "A", pants = "B", ShortCoat = "A", RobeSleeve = "A", Skirt = "B", PlainSandal = "D" },
		{ shirt = "A", pants = "B", LapelVest = "A", SleeveLong = "A", LongLeg = "B", WideSash = "C", PlainSandal = "D" },
	},
	Child = {
		{ shirt = "A", pants = "B", LapelVest = "A", SleeveShort = "A", TrouserShort = "B", WideSash = "C", PlainSandal = "D" },
		{ shirt = "A", pants = "A", LapelVest = "A", SleeveShort = "A", SkirtShort = "A", WideSash = "C", PlainSandal = "D" },
		{ shirt = CREAM, pants = "B", ShortCoat = "A", SleeveShort = "A", TrouserShort = "B", PlainSandal = "D" },
	},
}
local DYES = {
	{ A = INDIGO, B = INK, C = CREAM, D = INK }, { A = RUST, B = EARTH, C = CREAM, D = INK }, { A = MOSS, B = EARTH, C = OCHRE, D = EARTH }, { A = OCHRE, B = INDIGO, C = RUST, D = INK },
	{ A = PLUM, B = INK, C = CLAY, D = RUST }, { A = CREAM, B = MOSS, C = INDIGO, D = EARTH }, { A = SKY, B = INK, C = CREAM, D = INK }, { A = CLAY, B = PLUM, C = CREAM, D = EARTH },
	{ A = LEAF, B = INK, C = CLAY, D = INK }, { A = EARTH, B = INDIGO, C = CREAM, D = INK },
}

local function plain(c) return rgb(math.min(c.R * 1.05, 1), math.min(c.G * 1.05, 1), math.min(c.B * 1.05, 1)) end

function Citizens.Build(def, dye)
	local kit, folder = ReplicatedStorage.KuraiWardrobeNet.Kit, Instance.new("Folder")
	local function colour(v) return type(v) == "string" and dye[v] or v end
	for class, spec in { Shirt = { "ShirtTemplate", SHIRT, def.shirt }, Pants = { "PantsTemplate", (def.long or def.Skirt) and LONG or PANTS, def.pants } } do -- npc2: under a skirt too, or bare leg shows in the split
		local cloth = Instance.new(class)
		cloth[spec[1]], cloth.Color3, cloth.Parent = spec[2], plain(colour(spec[3])), folder
	end
	for name, v in def do
		if name == "shirt" or name == "pants" or name == "long" then continue end
		for _, side in { "", "R", "L" } do
			local src = kit:FindFirstChild(name .. side)
			if not src then continue end
			local acc = src:Clone()
			acc.Handle:FindFirstChildOfClass("SurfaceAppearance").Color = colour(v)
			if name == "ApronLeg" and def.Skirt then -- in front of a skirt
				acc:SetAttribute("Offset", CFrame.new(0, 0, -0.06) * acc:GetAttribute("Offset"))
			end
			acc.Parent = folder
		end
	end
	return folder
end

local built = {}
function Citizens.For(id, sex, age)
	id, age = string.lower(tostring(id or "")), age or 30
	if built[id] then return built[id] end
	local n = 0
	for _, b in { string.byte(id, 1, -1) } do n = (n * 31 + b) % 100003 end
	local list = age < 14 and CUTS.Child or age > 60 and CUTS.Old or CUTS[sex] or CUTS.M
	local folder = Citizens.Build(PEOPLE[id] or list[n % #list + 1], DYES[n // #list % #DYES + 1])
	folder.Name = "citizen_" .. id
	built[id] = folder
	return folder
end

Citizens.People, Citizens.Cuts, Citizens.Dyes = PEOPLE, CUTS, DYES
return Citizens

