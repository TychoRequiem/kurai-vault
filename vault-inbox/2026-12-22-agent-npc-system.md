---
tags: [npc, agent, kurai]
---
# NPC system, first version (2026-12-22)

![[npc-system-2026-12-22.jpg]]

23 people for the Leaf: 5 shopkeepers, 3 guards, teacher, mission clerk, 3 cooks, 7 townspeople, 3 children. They live by the game clock, start as strangers and remember each player. **Off by default** (`ReplicatedStorage.KuraiFlags.NPCSystem`), not play-tested, not seen standing in the Leaf yet: the picture is a test stage in the main place.

## In the Leaf (2026-12-23): v188, flag ON
![[npc-in-leaf-2026-12-23.jpg]]

**v188 = publish version** with `KuraiFlags.NPCSystem` on. **v187 = fallback**: the same people, flag off (without the 28 new sword clips, those are in v188). Clip: `world-art/leaf/npc-in-leaf-2026-12-23.mp4`. All faces from the front: `world-art/leaf/npc-heads-2026-12-23.jpg`.
- **Faces (tag `npc4`):** 37 Leaf, 32 Sand and 33 Mist people looked at from the front at 6 studs; other catalogue hair wherever eyes were covered. Elders with closed eyes are meant that way.
- **Mission clerk:** stands on a low wooden platform behind the desk (`KuraiRegions.Leaf.Scenes.MissionOffice.ClerkDais`, model 101422845019894, source `world-art/leaf/office_dais.py`), place `desk` in `LeafPlan`.
- **Changed scripts, tags `npc3` and `npc4`:** `KuraiNPC.LeafPlan`, `Streets` (nobody walks through water), `Looks` (arm headband over the sleeve), `SandPlan`, `MistPlan`; `KuraiNPCPeople.Ground` baked again in the Leaf. Backups in the Leaf `KuraiNPC*_npc3_2026-12-23`. **Main v1010 has all five**, backups `KuraiNPC*_npc4_2026-12-23`; Main has no platform, its flag is off.
- **Sand and Mist:** done, see below.
- **Playtests passed (3 runs, about 9 minutes):** walking, seats, talk, name learned, arm headband, evening walk home at 19:20, drawn katana next to a person, three katana swings, shop and mission board against talk (no hint while a shop is open; opening either closes the talk). No script error from the people, no failed animation, player record unchanged.
- **Cost:** people 0.9-1.2 ms a frame with 20 in view (Edit; single peaks 5-12 ms). Server 0.23 ms before, 0.22 after. Whole client frame not measured cleanly.
- **Not tested:** a real fight or being hit during a talk, remembering after a rejoin, two players.
- **Seen, not from the people:** `Bank is not a valid member of ... Villages.Leaf` once at the start (`MiscHandler` probably reads before the economy is ready); a sound (6670282148) this group may not use.
## In the Sand and the Mist (2026-12-23), flag ON
![[npc-in-sand-2026-12-23.jpg]] ![[npc-in-mist-2026-12-23.jpg]]

- **Sand v146** (32 people, with the talk distance fix and the speed work; read back by Claude; fallback v142, flag off). **Mist v126** (33 people; fallback v123, flag off). Do not publish Sand v145: saved while speed work was going on, `ShowDevelopmentGui` false.
- **Talk distance:** `Reach` 9.5 at ten Mist counters (in v126); `Reach` 10 at Sand shops 1, 4, 5, 8, 9 (in v146, not in v144; not played in the Sand).
- **Platforms behind counters** (model 101422845019894): `KuraiRegions.Sand.KeeperDais` (9), `KuraiMist.KeeperDais` (8). Keepers show from the chest up.
- **Baking `Ground` again in the Mist:** put temporary 6-stud blocks on the platforms and on loose goods (baskets, pots, sacks, crates, coils, tree rings) first, or people walk over them.
- **Playtests:** Sand 3 minutes, Mist 4 minutes: walking, seats, talk, shop and board against talk, headbands, katana, evening. No script errors from the people, player record unchanged. Mist: the walk home was only confirmed by positions, not in a picture.
- **Cost:** 0.7-0.8 ms per step with 15-18 people (Edit), single peaks 22-34 ms. Whole client frame not measured.
- **Seen, not from the people:** the Mist plates Shurikens, Onigiri and Dango have no shop script while playing, so a click does nothing.
- **Undo:** put `KuraiNPC*_npc5_2026-12-23` back (SandPlan or MistPlan, and Ground), delete `KeeperDais`.
## Round 2 (2026-12-23), saved as Main 940
![[npc-people-round2-2026-12-23.jpg]]

37 people: the 23 from before, Sota, Ayane and 12 new ones (2 patrol chunin, 1 genin, noodle bar keeper, 6 townspeople, 2 children). Flag still off, no playtest, nothing written in the Leaf.

- **Clothes:** every citizen has an own outfit in `ServerStorage.KuraiClothing.Citizens` (17 added). Shinobi use `Wear.For`, flak only from chunin. Faces and hair per person in `LeafPlan.Looks`; cords and headbands are fitted to the hair. Shinobi no longer cross their arms.
- **Places:** `KuraiNPC.LeafPlan` puts keepers behind the real counters (the old spots were in the street), the teacher in the south classroom, people at the real front doors. `Via` in a place = the way in from the street.
- **One key, one thing:** E goes to the person only while the hint or talk is up; no hint while a shop or board screen is open, just after a hit, or with a throwable in hand. A screen that opens closes the talk.
- **Limits** (`Config`): `MaxShown` 20 people in view, nearest first; `MaxClose` 8 at full frame rate; small pieces off past 70 studs. A limb that has not moved is not sent to the engine.
- **Cost, Studio Edit:** 20 in view 1.3 ms a frame (max 2.5), without the limits 3.0 (max 14.5). Server: all 37 positions 0.04 ms, once per 2.5 s. 121 kB once per client.
- **Checked against the Leaf (read only):** 0 wrong spots, all 249 walks exist, 8 of 2670 pieces brush a crate, cart or planter. Two people at one stop now stand apart. The training fields use a ground map from earlier the same day.
- **Backups:** `ServerStorage.KuraiCombatOld`, `*_npc2_2026-12-23` (10: LeafPlan, Looks, Build, Streets, Config, Pose, Crowd, View, Client, KuraiCitizens).

### Into the Leaf
`world-art/leaf/npc-into-leaf.luau`, not run; steps are in its header. It copies, checks every spot and walk again, joins `LeafPlan` to the village file and bakes `Ground`. First needed there: new versions of the packages Assets (faces) and PlayerInteraction (KuraiCreator, KuraiCounters), and patches 1 and 2 below. All three patches are already in Main.

### Playtest (Leaf, after the move, `NPCSystem` on)
| Step | Expected |
|---|---|
| Join, walk gate to square at 9:00 | People fade in without a hitch, never more than 20, nobody inside a wall or another person |
| Press E at a passer-by, then answer with 1-4 | Talk opens, the person turns to you; name unknown until they give it |
| Stand at a counter between keeper and goods, press E | One thing opens, never talk and shop together |
| Open the shop or mission board, press E | No talk hint, no talk |
| Open a talk, then a board | The talk closes |
| Get hit, press E within 8 s | Combat E works, no talk |
| Noodle bar, smith, weaver, herb house | Keeper stands behind the counter, facing you |
| Mission hall and south classroom, 9:00 | Clerk behind the desk, Morio at the blackboard |
| Workbench (-123, 24046) and washing lines (196, 23988), 8:00 | Hammering, hanging washing |
| Wait until 19:00-21:00 | People walk home and fade at the door, Wakana holds a lantern |
| Leave and rejoin after a talk | The person still knows you |
| Micro profiler on the full square | About 1-2 ms for the people |
## Review round (2026-12-23), saved as Main 906
![[npc-people-2026-12-23.jpg]]

- **Clothes:** shinobi and pupils get their outfit from `KuraiClothing.Wear.For` (flak only from Chunin). Citizens are put together from pieces anyone may wear (`Looks`, function `citizen`): shirt, sash, collar and trousers differ per person, always the same for the same person. `guard` is never used, `wanderer` only for rogues.
- **Headband:** measured against all six hair styles, plate stands in front (table `BAND` in `Looks`). An outfit without the wanted arm band falls back to the band it has.
- **Fixed:** gliding through walls after a long talk (people now hurry along their own route), a jump when they set off again, disguised players being recognised, talks that went on during a fight, one missing face stopping the whole village, no rest when nobody is near.
- **Height:** the ground map now stores floors above 306.6 (`Streets`, own `Unit` per map). The Training Fields need that. Old maps still load.
- **New act:** `train`, blows at a post or dummy.
- **Backups** in `ServerStorage.KuraiCombatOld`: `KuraiNPC*_review_2026-12-22` (9 scripts), then `KuraiNPCLooks_outfits`, `Crowd_hurry`, `Pose_train`, `Streets_height`, all `_2026-12-23`.

### Checked this round (Edit, made-up players, own copy of the save folder)
- All 34 server checks pass: distance, floor above, indoors, wrong and odd answers, 40 requests at once (6 served), fight, death, leaving, disguise, save not loaded, no village, new character, broken save, trust cannot be farmed.
- After a 60 s talk: at most 12 studs/s, back on schedule after about 75 s.
- Cost: server nothing per frame; one check every 2.5 s, 0.02 ms with 20 ordinary players and 4 people in the test village (3 ms once when 20 famous players arrive together). Opening a talk 0.03 ms. Client 0.34 ms per frame with 10 people close by in the new outfits, 0.001 ms with nobody near.
## Where
| What | Place |
|---|---|
| Server: `Main`, `Service`, `Dialogue`, `Voices`, `Memory`, `Looks`, `Hooks`, `Build`, `Streets`, event `NameSpoken` | Main, `ServerScriptService.KuraiNPC` |
| Shared: `Config` (all numbers), `Routine`, remotes `Talk`, `Say` | Main, `ReplicatedStorage.KuraiNPC` |
| Client: drawing (`Crowd`, `Pose`), talking (`View`, uses `KuraiInk.Dialogue`) | Main, `StarterPlayerScripts.KuraiNPCClient` |
| The people: `Leaf` (names, looks, days, lines), `Ground` (baked map) | **Leaf only**, `ServerScriptService.KuraiNPCPeople` |

First version saved as Main 852 and Leaf 40; the new looks below came after that.

## Looks, second round (owner: "why are the npcs dressed up like medieval guards")
- **One table decides all clothes:** `Leaf.Clothes` in `KuraiNPCPeople.Leaf`. `Titles` (title -> outfit), `People` (citizen -> outfit), `StandIn` (`training`, dyed per person, until a citizen's outfit exists), `Rogue` (`wanderer`, only for people with `Rogue = true`; nobody in the Leaf).
- Shinobi have a `Title` with the words of `Stats.Title`: gate, night watch and mission desk Chunin, teacher Special Jounin (`fighter_leaf`, headband, thigh pouch); Suzume and Kenta Academy Student (`student`, no headband, no flak).
- `KuraiClothing.Wear.For(village, title, seed)` goes before `Titles` as soon as it exists. It may return the outfit or its name; nothing or an error = own table.
- Own citizen outfits are still picked up by name if they come: `shopkeeper`, `cook`, `elder`, `villager_a`, `villager_b`, `child`.
- Spear removed. New standing poses: arms crossed, hands behind the back, thumb on the belt, hands folded. Greys darker, women have long hair, palest skin no longer used.
- PC only: talk key E, answers by number key or mouse; touch and gamepad code removed from `KuraiNPCClient`.
- Backups: `ServerStorage.KuraiCombatOld`, `KuraiNPC<Name>_looks_2026-12-22` (Main: Looks, Voices, Service, Pose, Crowd, Client, View; Leaf: PeopleLeaf).
- Checked in Edit: all scripts compile, 16 acts without broken positions or jumps, outfit choice in 9 cases. Pictures in the main place, front, side and back.

## To switch it on in the Leaf
Done up to the flag, see *In the Leaf* above. Set `NPCSystem` to true in the Leaf.

## Add a person
Copy one entry in `KuraiNPCPeople.Leaf`, `People`, and change it. The header of that file explains every field. A day needs at least one fixed stop (not only a round). Places are x, z and what to look at. Another village = the same two modules in that place.

After streets or buildings change, run in Edit:
```lua
local S, P = require(game.ServerScriptService.KuraiNPC.Streets), game.ServerScriptService.KuraiNPCPeople
P.Ground.Source = S.Write(S.Bake(table.unpack(require(P.Leaf).Area)))
```

## Patches (in Main; 1 and 2 are in the Leaf too)
**1. `DataStore.Handler`, saving.** After the line `["KnownIds"] = "KC_KnownIds", ...`:
```lua
	["NpcMemory"] = "KC_NpcMemory", -- KuraiNPC 2026-12-22
```
After the `addValue({ ... key = keys["KnownIds"], })` block:
```lua
	-- KuraiNPC 2026-12-22: who this character has met
	addValue({
		valueType = "StringValue",
		valueName = "NpcMemory",
		defaultValue = "{}",
		key = keys["NpcMemory"],
	})
```
**2. `Kurai.IntroService`, a name said aloud is learned by those who saw it.** Before the `-- TESTING (gated by ...` line:
```lua
-- KuraiNPC 2026-12-22: somebody in the street said a well-known name out loud
task.spawn(function()
	local npc = game:GetService("ServerScriptService"):WaitForChild("KuraiNPC", 60)
	local spoken = npc and npc:WaitForChild("NameSpoken", 60)
	if not spoken then return end
	spoken.Event:Connect(function(listeners, famous)
		local st = state[famous]
		if not st or not st.id then return end
		for _, p in listeners do learn(p, st.id) end
	end)
end)

```
**3. `Economy.EconomyManager`, prices.** Directly before `local taxAmount = cost * (villageShopTax.Value/100)`:
```lua
								-- KuraiNPC 2026-12-22: the keeper of this counter knows you
								local fine, factor = pcall(function() return require(game.ServerScriptService.KuraiNPC.Hooks).PriceFactor(player, shopClone.Head.Position) end)
								local cost = math.floor(cost * (fine and factor or 1))
```
The price shown on the item stays the normal one; the discount comes off when buying.

## How it works
- **Knowing:** introducing yourself = known (10), +2 for the first talk of a village day, +4 per new story. Familiar at 30, trusted at 70. Each level opens stories, rumours, advice and lower prices (2, 6, 12%). A new character after permadeath starts among strangers.
- **Visitors:** first words differ for a local, someone from another village and someone without one.
- **Fame:** from Notoriety 100 a person nearby who can see the player says the name. The reputation system can replace `Hooks.Fame`.
- **Cost:** positions are calculated, not sent. Server: one check every 2.5 s. Client: see the review round.

## Checked (in Edit, made-up players, no playtest)
- Conversation, refusal, scores, saving format, permadeath reset, prices, line of sight, long lines: 46 checks pass.
- Server refuses: too far, too fast, wrong number, text, indoors, in combat, dead, unknown person.
- All 124 Leaf walks tested with sphere casts: no walls crossed, only seats, carts and a few props grazed at the ends. Afterwards the porter got three new stops; those walks follow the same measured map but were not cast again. Whole day for all 23: no jumps. 22 people outside at noon, 4 at 22:00, 1 at 3:00.
- Luau checker on all 15 scripts: 0 errors, 1 harmless warning.

## Not checked
- **Nothing in a running game:** no real join, talk key, network or real frame rate.
- **Not seen in the Leaf.** Captures there are paused for the owner. Views wanted: gate (0, 306, 24293), market (2, 307, 24152), noodle cart, tea tables, academy fence, and all ten front doors, whose spots come from measurements only.
- Before the last changes to clothes, `Hooks.ShopOpen` and the talking window the full tests ran; after them only compile checks and the pictures.

## Known gaps
- The new Leaf has no shop goods, mission board or training board. Keepers and clerk say so in character, and switch over by themselves once goods or a board stand near them.
- Someone you talk to stops only on your screen; others see them walk on.
- The tea house has a keeper but no goods for sale yet.
- Most women share one bun: the game has only six hair styles.
- People cannot be hit or hurt.

## Questions for the owner (default in use)
1. May people be attacked or killed? Default: no.
2. May a player without a village talk to everyone? Default: yes, but guards and the clerk are cold.
3. How long should trust take? Default: roughly 20 to 25 village days of visits (a village day is 25 minutes).
