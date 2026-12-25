-- KuraiAcc43 2026-12-25: what was added to main for the accessories of Leaf 43 and 45. Undo = take these lines out and delete the Kit parts.
-- ===== ServerStorage.KuraiClothing.Catalog
-- DYE:	natural = ..., army = ..., wine = rgb(.23, .10, .15), umber = rgb(.19, .145, .115),
-- after the whistle of 42:
gear("a_arms", { laced = { "Iron Shoulders", { "LamedPauldronR", "LamedPauldronL" }, "hide", Turn = 20, Fixed = { LamedPauldronR = rgb(1, 1, 1), LamedPauldronL = rgb(1, 1, 1) } } })
gear("a_hip", { scrollholder = { "Scroll Holder", { "ScrollHolder" }, "umber hide tar tan oxblood", Turn = 180 }, bamboo = { "Bamboo Belt", { "TubeBelt" }, "umber tar hide tan olive" } })
gear("a_eyes", { horn = { "Horn Glasses", { "HornGlasses" }, "fog khaki coal indigo madder" }, slitguard = { "Slit Guard", { "SlitGuard" }, "indigo coal madder moss slate" } })
gear("a_neck", { woolshawl = { "Wool Shawl", { "WoolShawl" }, "wine moss indigo walnut linen coal" } })
gear("a_face", { halfmask = { "Leather Half Mask", { "BreathMask" }, "umber tar hide oxblood tan" } })
gear("a_hands", { reel = { "Reel Bracer", { "ReelBracerL" }, "umber tar hide tan oxblood", Turn = -60 } })
-- before "-- KuraiCloth42: every closed or open garment"
for _, list in Catalog.Hides do
	local function too(old, new) if table.find(list, old) and not table.find(list, new) then table.insert(list, new) end end
	too("HalfMask", "BreathMask") too("DarkGlasses", "HornGlasses") too("DarkGlasses", "SlitGuard") too("NeckWarmer", "WoolShawl")
end
for part, new in { CapeArmL = { "LamedPauldronL" }, HalfCape = { "WoolShawl" }, NightCape = { "WoolShawl", "LamedPauldronR", "LamedPauldronL" }, WoolShawl = { "Collar", "ShoulderCape", "LeafMantle" }, ReelBracerL = { "BracerL", "PlateGuardL", "ArmGuardL", "NightGloveL" }, ScrollHolder = { "BraidBelt" }, TubeBelt = { "BraidBelt" } } do
	local list = Catalog.Hides[part] or {}
	for _, name in new do table.insert(list, name) end
	Catalog.Hides[part] = list
end
-- Kit attributes: ScrollHolder, TubeBelt ThinOn "Hip", ThinScale .94, 1, .89; WoolShawl ThinScale .96, 1, .80, ThinShift 0, -.07, 0
-- WINE = "#4a2338" and waistwrap own=#4a2338 (both were #5c2c38)
-- ===== StarterPlayerScripts.KuraiClothFar
-- SMALL: LamedPauldron, HornGlasses, SlitGuard, BreathMask, ReelBracer, TubeBelt, ScrollHolder    LARGE: WoolShawl
