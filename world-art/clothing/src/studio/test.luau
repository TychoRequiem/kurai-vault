-- run in Edit after the install. Fake players and data, nothing real is touched.
assert(game.PlaceId == 18519811112)
local K = game:GetService("ServerStorage").KuraiClothing
local tmp = Instance.new("Folder") -- fresh copies, so the module cache cannot hide an edit
for _, n in { "Catalog", "Wear", "Wardrobe" } do K[n]:Clone().Parent = tmp end
K.Outfits:Clone().Parent = tmp K.Symbols:Clone().Parent = tmp
local W, C = require(tmp.Wardrobe), require(tmp.Catalog)
local bad, n = {}, 0
local function ok(v, what) n += 1 if not v then table.insert(bad, what) end end
local kit = game.ReplicatedStorage.KuraiWardrobeNet.Kit
for _, p in C.Pieces do
	ok(#p.Name <= 14, "name too long " .. p.Id)
	for _, k in p.Kit do ok(kit:FindFirstChild(k), p.Id .. " misses " .. k) end
	ok(p.Slot ~= "top" or (p.Shirt or "") ~= "", "no shirt " .. p.Id) ok(p.Slot ~= "legs" or (p.Pants or "") ~= "", "no pants " .. p.Id)
end
local titles = { "Academy Student", "Genin", "Chunin", "Chuunin", "Special Jounin", "Jounin", "Jonin", "Anbu", "Medic", "Rogue", "Advisor", "Leafkage", "Something" }
local villages = { "Rogue", "Akatsuki", "Sound", "" }
for v in C.Villages do table.insert(villages, v) end
local looks, npc = 0, 0
for _, v in villages do
	for _, t in titles do
		local who = W.Who(v, t, "Leaf")
		local rogue, high = v == "Rogue" or t == "Rogue", (C.Ranks[t] or (t == "Leafkage" and 6) or 0) >= 2
		for _, p in C.Pieces do
			local yes = W.Allowed(p, who)
			local flak = false
			for _, k in p.Kit do flak = flak or C.FlakParts[k] end
			ok(not (yes and flak and not high), "flak for " .. t .. " " .. v .. " " .. p.Id)
			ok(not (yes and p.Need == "Rogue" and not rogue), "road piece for " .. t .. " " .. v)
			ok(not (yes and p.Village and p.Village ~= v), "other village " .. v .. " " .. p.Id)
			ok(not (yes and rogue and p.Village), "village piece for a rogue " .. p.Id)
		end
		for _, look in W.Looks(who) do
			looks += 1
			local clean, why = W.Check(look.Worn, who)
			ok((clean ~= nil) == look.Open, "look " .. look.Id .. " " .. v .. " " .. t .. " " .. tostring(why))
			for slot, x in look.Worn do
				local p = C.ById[x.Id] ok(p and p.Slot == slot, "look piece " .. look.Id .. slot)
				local col = false for _, c in p.Colours do col = col or c.Id == x.Colour end ok(col, "look colour " .. look.Id .. x.Colour)
			end
		end
		for seed = 1, 6 do
			local f = W.For(v, t, seed) or nil
			if f then
				npc += 1
				ok(not rogue and C.Villages[v] and C.Ranks[t] and t ~= "Anbu", "For gives " .. t .. " " .. v)
				ok(f == W.For(v, t, seed), "For not stable") ok(f:FindFirstChildOfClass("Shirt") and f:FindFirstChildOfClass("Pants"), "For no cloth")
				for _, a in f:GetChildren() do ok(not C.FlakParts[a:GetAttribute("Part")] or high, "For flak " .. t) end
			else
				ok(not (C.Villages[v] and C.Ranks[t]) or t == "Anbu" or t == "Advisor", "For empty " .. t .. " " .. v)
			end
		end
	end
end
-- bad input
local genin = W.Who("Leaf", "Genin")
local top = { Id = "shirt.leaf", Colour = "own" }
for i, x in { 5, "x", { top = 1 }, { top = {} }, { top = { Id = "flak.leaf" } }, { over = { Id = "flak.leaf" } }, { top = { Id = "shirt.sand" } }, { top = { Id = "shirt.leaf", Colour = "gold" } }, { hat = top }, { [1] = top }, { top = { Id = 1 / 0 } }, { over = { Id = "cloak_road" } }, { top = { Id = "shirt.leaf", Colour = 3 } } } do ok(W.Check(x, genin) == nil, "bad input " .. i) end
ok(W.Check({ top = top }, genin), "good input")
-- rogue in, rogue out, new village, promotion
local mine = { ["shirt.leaf"] = true, ["flak.leaf"] = true }
local rogue = W.Who("Rogue", "Rogue", "Leaf")
ok(W.Allowed(C.ById["flak.leaf"], rogue, mine), "new rogue keeps vest") ok(not W.Allowed(C.ById["guards.leaf"], rogue, mine), "rogue gets new village piece")
ok(not W.Allowed(C.ById["shirt.sand"], rogue, { ["shirt.sand"] = true }), "rogue other village")
local back = W.Clean({ top = { Id = "shirt_road", Colour = "own" }, legs = { Id = "legs_road", Colour = "own" }, over = { Id = "cloak_road", Colour = "own" } }, genin)
ok(back.top.Id == "shirt.leaf" and back.legs.Id == "legs.leaf" and not back.over, "back from rogue")
local moved = W.Clean({ top = { Id = "shirt.leaf", Colour = "dark" }, legs = { Id = "legs.leaf", Colour = "own" } }, W.Who("Sand", "Genin"))
ok(moved.top.Id == "shirt.sand" and moved.top.Colour == "dark", "moved village")
local up = W.Promote({ top = top, over = { Id = "collar", Colour = "own" } }, "Leaf", 1, 2) ok(up.over.Id == "flak.leaf" and up.top.Id == "shirt.leaf", "chunin")
up = W.Promote({ top = top }, "Leaf", 0, 1) ok(up.band and not up.over, "genin") up = W.Promote({ top = top }, "Leaf", 2, 4) ok(not up.over and not up.band, "jounin")
-- save and load
local worst = {} for _, p in C.Pieces do local w = worst[p.Slot] if not w or #p.Id > #w.Id then worst[p.Slot] = { Id = p.Id, Colour = "earth" } end end
local raw = W.Encode({ Id = "1766400000", Worn = worst, Saved = { [2] = worst, [3] = worst, [1] = worst } })
local r = W.Decode(raw, "1766400000") ok(r.Worn.top.Id == worst.top.Id and r.Saved[3], "decode") ok(not next(W.Decode(raw, "2").Worn), "other character") ok(not next(W.Decode("garbage{", "1").Worn), "garbage")
r = W.Decode(W.Encode({ Id = "1", Worn = {}, Saved = { [2] = worst } }), "1") ok(r.Saved[2] and not r.Saved[1] and not r.Saved[3], "gap in saved")
-- size of every look: parts and triangles of the clothes (18,000 with body, head and hair, which take 7,800), and nothing doubled
local TRIS = { ApronLeg=182,ApronTop=752,ArmGuard=619,ArmWrap=598,Belt=534,Boots=1000,ChestArmor=936,Cloak=1204,Coat=1256,CoatTail=480,Collar=372,HalfWrap=808,HeadTie=658,HighCoat=1156,Hood=504,LapelVest=1156,LeatherApron=752,LeatherLeg=182,LongLeg=690,OpenCoat=1100,PadSleeve=782,Panel=364,PlainSandal=319,RoadStrap=492,RobeSleeve=782,Sandal=789,Sash=674,Scarf=588,Shawl=696,ShinTape=949,ShortCoat=1152,ShortJacket=1198,Skirt=476,SkirtShort=476,Sleeve=520,SleeveLong=690,SleeveShort=690,ThighPouch=408,Trouser=449,TrouserShort=449,Headband=700,Vest=2280,Waistband=664,WideSash=758 }
local most, heavy, name1, name2 = 0, 0, "", ""
local function weigh(f, id)
	local parts, tris = 0, 0
	for _, a in f:GetChildren() do if a:IsA("Accessory") then
		local k = a:GetAttribute("Part") or a.Name
		parts += 1 tris += TRIS[k] or TRIS[(string.gsub(k, "[RL]$", ""))] or (string.find(k, "^Mask") and 1800) or 1000
		ok(a:GetAttribute("Offset") and a:GetAttribute("Limb"), "no place " .. id .. k)
	end end
	ok(parts <= 25, "parts " .. id) ok(tris <= 10200, "triangles " .. id .. tris)
	if parts > most then most, name1 = parts, id end if tris > heavy then heavy, name2 = tris, id end
end
for v in C.Villages do for _, l in C.Looks(v) do weigh(W.Build(l.Worn), v .. "." .. l.Id) end end
-- villagers: no headband, no flak, own clothes, always the same
K.Citizens:Clone().Parent = tmp
local Z = require(tmp.Citizens)
local folk, kinds = {}, {}
for _, id in { "tokue", "kanbei", "orie", "sadao", "mitsu", "tamotsu", "shizue", "mame" } do table.insert(folk, { id, "F", 30 }) end
for i = 1, 60 do table.insert(folk, { "p" .. i, i % 2 == 0 and "F" or "M", ({ 8, 20, 35, 50, 70 })[i % 5 + 1] }) end
table.insert(folk, { nil, nil, nil })
for _, x in folk do
	local f = Z.For(x[1], x[2], x[3]) local id = "citizen " .. tostring(x[1])
	ok(f and f == Z.For(x[1], x[2], x[3]), id .. " not kept") ok(f:FindFirstChildOfClass("Shirt") and f:FindFirstChildOfClass("Pants"), id .. " no cloth")
	for _, a in f:GetChildren() do local k = a:GetAttribute("Part") ok(k ~= "Headband" and not C.FlakParts[k or ""], id .. " wears " .. tostring(k)) end
	weigh(f, id) kinds[f] = true
end
-- the vest from the shop is the vest of the wardrobe
for _, m in game.ServerStorage.Assets.Flaks:GetChildren() do if m.Name ~= "Anbu" then
	local p, piece = m:FindFirstChild("MeshPart"), C.ById["flak." .. string.lower(m.Name)]
	ok(#m:GetChildren() == 2 and m:FindFirstChild("Torso") and p and p.MeshId == kit.Vest.Handle.MeshId, "shop flak " .. m.Name)
	ok(not piece or p:FindFirstChildOfClass("SurfaceAppearance").Color == piece.Colours[1].Tint, "shop flak colour " .. m.Name)
end end
local many = 0 for _ in kinds do many += 1 end
return ("%d checks, %d wrong; %d looks, %d npc outfits, longest save %d characters; most parts %d (%s), heaviest %d (%s), %d villager outfits, %d pieces\n"):format(n, #bad, looks, npc, #raw, most, name1, heavy, name2, many, #C.Pieces) .. table.concat(bad, "\n", 1, math.min(#bad, 25))
