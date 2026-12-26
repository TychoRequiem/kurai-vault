-- KuraiMissions 2026-12-26: the missions of the Leaf. One entry is one mission; nothing else has to change.
-- Rank:  Academy = inside the village. Genin = inside, and in the land right next to it (owner, 2026-12-26).
-- When:  { from hour, to hour }, left out = always. Offer = what you choose, Brief = what the giver says.
-- Steps are done in order; everything inside one step in any order.
--   { At = { Vector3 floor, ... }, Pick = how many of them (at random), Hold = seconds, Do = words at the key, Prop = what lies there,
--     Dark = the lamp there is out until it is done, Carry = what is on your back afterwards, Left = thought while some are left, Then = thought when all are done }
--     Range = how near you have to be, Anim = name in DefaultAnims }
--   { To = { person, ... }, Pick = how many, Any = one of them is enough, Say = what you say, Reply = { person = line } or one line, Left = as above ({names} = who is left) }
-- XP and Ryo are paid by the last person. Lines: short, no numbers, nothing like a game talking.
local v = Vector3.new

local Leaf = { Village = "Leaf" }

-- who hands out work: the clerk by day, the night watch by night
Leaf.Givers = { fusae = true, dosan = true }

Leaf.Missions = {
	{
		Id = "letters", Rank = "Academy", XP = 50, Ryo = 60, When = { 7, 16.5 },
		Offer = "Letters for the village.",
		Brief = "Three letters. They go to {names}. Into the hand, not under the door.",
		Steps = {
			{ To = { "kanbei", "orie", "mitsu", "sadao", "tokue", "ginpei", "shizue", "shokichi", "isamu", "rokuro", "kayo", "tamotsu", "umeko" }, Pick = 3,
				Say = "A letter for you.", Left = "Still to go: {names}.",
				Reply = {
					kanbei = "Hm. From my brother. He wants money.", orie = "From the silk merchant. At last.", mitsu = "Oh, the seeds are coming. Thank you.",
					sadao = "Good paper. Cheap ink. I can tell who sent this.", tokue = "Another bill. You could have lost it, you know.",
					ginpei = "Read it to me? No. No, I can manage.", shizue = "Somebody asks for a prayer. They always write, they never come.",
					shokichi = "From my daughter. Off you go. I want to read it slowly.", isamu = "An order. Two chairs. Good.",
					rokuro = "They want my radishes. Everybody wants my radishes.", kayo = "For me? Nobody writes to me. Give it here.",
					tamotsu = "Ah. An old friend. Not many of those left.", umeko = "Sit down a moment. No? Then thank you, child.",
				} },
		},
	},
	{
		Id = "goods", Rank = "Academy", XP = 55, Ryo = 70, When = { 8.5, 17 },
		Offer = "Goods lie at the canal.",
		Brief = "The boat was early and the porter was late. Two crates at the mooring, on the academy side. The smith gets one, the seamstress the other.",
		Steps = {
			{ At = { v(-70, 300.3, 23918) }, Hold = 1.2, Anim = "KKneelHeal", Do = "Shoulder the crate", Prop = "crate", Carry = "crate", Then = "Heavier than it looked. The smith is on the main street." },
			{ To = { "kanbei" }, Say = "Your crate.", Reply = "Iron. Put it there. Not there. There." },
			{ At = { v(-70, 300.3, 23918) }, Hold = 1.2, Anim = "KKneelHeal", Do = "Shoulder the other crate", Prop = "crate", Carry = "crate", Then = "This one is lighter. Cloth, for the seamstress." },
			{ To = { "orie" }, Say = "Your cloth from the boat.", Reply = "And it is dry! You carried it better than the porter does." },
		},
	},
	{
		Id = "cat", Rank = "Academy", XP = 45, Ryo = 50, When = { 8.5, 16.5 },
		Offer = "A lost cat.",
		Brief = "Don't laugh. Chika's cat is gone, and she has been here three times today. It likes quiet corners behind the houses. She plays by the west wall.",
		Steps = {
			{ At = { v(-180, 300, 23878), v(-186, 300, 23986), v(96, 300, 24070), v(-102, 300, 24088), v(48, 300, 24196), v(72, 300, 23992), v(42, 300, 23890), v(186, 300, 24196) },
				Pick = 1, Hold = 1.5, Anim = "KKneelHeal", Do = "Hold out your hand", Prop = "cat", Carry = "cat", Then = "It climbs onto your shoulder as if it was always yours. Chika will be glad." },
			{ To = { "chika" }, Say = "Is this one yours?", Reply = "Bean! Bad cat! Bad! No, good cat. Good cat." },
		},
	},
	{
		Id = "watch", Rank = "Academy", XP = 50, Ryo = 60, When = { 19, 4 },
		Offer = "Walk the watch.",
		Brief = "Gate, west lane, east lane, the academy court, the square by the hall. Stand still at each and listen. Then come and find me.",
		Steps = {
			{ At = { v(0, 300.4, 24262), v(-150, 300.3, 24024), v(150, 300.3, 24024), v(0, 300.3, 23890), v(-50, 300.3, 24040) },
				Hold = 4, Range = 14, Do = "Stand still and listen", Left = "Nothing here but crickets. On to the next.", Then = "The village sleeps. Dosan will want to hear it." },
			{ To = { "dosan" }, Say = "All quiet.", Reply = "Quiet is good. Quiet means we did it right." },
		},
	},
	{
		Id = "herbs", Rank = "Genin", XP = 85, Ryo = 130, When = { 7.5, 15 },
		Offer = "Herbs from the marsh.",
		Brief = "Mitsu is out of marshbell. It grows in the marsh west of the forest road, near the old watchtower. Five are enough.",
		Steps = {
			{ At = { v(-542, 301.7, 23492), v(-516, 301.7, 23206), v(-593, 302.7, 23440), v(-700, 298, 23400), v(-560, 300.8, 23330), v(-610, 308, 23300), v(-660, 298, 23440) },
				Pick = 5, Hold = 1.8, Anim = "KKneelHeal", Do = "Cut the marshbell", Prop = "herb", Left = "Root and all, she said. A few more.", Then = "That is enough. They should reach Mitsu before they wilt." },
			{ To = { "mitsu" }, Say = "Marshbell, still wet.", Reply = "And with the roots on. Somebody finally listened." },
		},
	},
	{
		Id = "lamps", Rank = "Genin", XP = 90, Ryo = 140, When = { 12, 24 },
		Offer = "The lamps on the east road.",
		Brief = "Five lamps on the east road have gone out, from the gate up to the teahouse. Take oil with you. Carts go off the road in the dark.",
		Steps = {
			{ At = { v(404, 302.8, 24243), v(452, 302.9, 24224), v(512, 303.8, 24217), v(560, 304.5, 24174), v(601, 305, 24139) },
				Hold = 2, Do = "Fill and light the lamp", Dark = true, Left = "The road goes on. So does the dark.", Then = "The road is lit all the way. Tell the hall, or the night watch." },
			{ To = { "fusae", "dosan" }, Any = true, Say = "The east road is lit.", Reply = "I saw it from here. One light after the other. Good work." },
		},
	},
	{
		Id = "offering", Rank = "Genin", XP = 90, Ryo = 140, When = { 6.5, 14.5 },
		Offer = "An offering for the mountain shrine.",
		Brief = "A barrel of rice wine, for the shrine on the mountain. Northwest road, then up the steps through the gates. Don't drink it. Afterwards, tell Shizue at the village shrine.",
		Steps = {
			{ At = { v(-40, 301.4, 24003) }, Hold = 1, Anim = "KKneelHeal", Do = "Take the barrel on your back", Prop = "barrel", Carry = "barrel", Then = "Northwest road. Then up, through the gates." },
			{ At = { v(-622, 363.5, 24664) }, Hold = 3, Anim = "Bow", Do = "Set down the offering and bow", Then = "The wind drops for a moment. Shizue, at the village shrine, should know." },
			{ To = { "shizue" }, Say = "The offering is at the shrine.", Reply = "Then the mountain has been greeted. Did the wind stop? It does that." },
		},
	},
}

return Leaf
