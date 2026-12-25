# Plan: ZonitoVisuals for better particles (25 December 2026)

**Owner:** "just added zonitovisuals into my roblox studio from my browser, you can use that for vfx textures as well. it might be good" and "have everything pause and prepare a handoff to implement the new plugin for improvement".

**What it is:** a paid Studio plugin (the owner has it) with a searchable library of particle textures and flipbooks, with previews. [Forum post](https://devforum.roblox.com/t/zonitovisuals-a-flipbook-previewer-particle-library-plugin/2998271) (its maker calls it out of date). Not used or seen by us yet: everything about the content below is still to be checked.

## Rules
- **Small supporting particles only:** sparks, dust, smoke, embers, splashes, flecks. The main shape of every jutsu and move stays our own (Fireball's ball and hit, the lightning bolt, waves, Earth Wall).
- **Origin:** the maker says the pictures are open source or approved by the artists; no licence for published games was found and one commenter doubts the origin of some. So keep a list `vfx-textures/zonito/used.md`: picture id, name, artist or credit shown in the plugin, where we use it. No clear origin = not used. Do not publish or resell the library.
- **Read again on the forum page, 25 December:** the maker does say the pictures are free to publish with. Still keep the list, and leave out any without a clear origin. Web access is needed for the built-in pictures (they come from an outside text file).
- **Style:** fits Fireball v10 and Kurai's painted look: no cartoon stars, no hard neon, no yellow in lightning. Tint through `Color`, so greyscale pictures are best.
- **Speed:** a better picture instead of more particles. Never more emitters or a higher rate than now; sheets of at most 1024 px.
- One example first, the owner looks, then the rest.

## Step by step
1. **Load it.** Only when no helper is in main: save, close and reopen main's Studio (placeId 18519811112). If the plugin is not in the Plugins tab: Plugins > Manage Plugins (the owner may have to press Install or Update there). It asks for web access (HTTP) or script access: **the owner clicks that**, no agent does.
2. **Look round (one helper, small):** search the library for spark, dust, smoke, ember, splash, debris, impact, wind, electricity. Pick at most 5 candidates per kind, note id, frames (2x2, 4x4, 8x8), greyscale or colour, credit. Test that each id loads in our own place: `ContentProvider:PreloadAsync` in main AND in Leaf (a picture can be blocked for our group). Contact sheet of the candidates next to what we have now: `progress/jutsu/zonito-candidates.jpg`. The main chat picks.
3. **One example: Fireball's sparks, smoke and dust** (approved look, so the difference is easy to judge). Old and new next to each other, same moments, by day and night. The ball and the hit stay exactly as they are. Show the owner.
4. **After the yes, all jutsu at once, through one place:** `ReplicatedStorage.Kurai.InkFX`, table `SHEET` (lines 142 to 149) and the functions `FX.dust` (162) and `FX.flecks` (185). Every new jutsu uses them:

| Names in SHEET | Kind | Used by |
|---|---|---|
| puffA, puffB, billow, curlA to C | dust and smoke | InkView (12 calls), InkGround, InkRock, InkThorns |
| fleck | sparks, crumbs | InkView, InkFire, InkWater, InkWind, InkRock, InkFlame |
| fpuffA/B, fcurlA/B | smoke and shreds of fire | InkFire, InkFlame |
| dustA, dustB | ground dust | InkGround, InkRock |
| zapA, zapB | small electric arcs | InkLightning (is being replaced) |
| wspray, wcrash, wpuffA/B, wcurlA/B | spray and foam | InkWater |

   Back up InkFX first (`KuraiCombatOld.InkFX_zonito_<date>`); swap one name at a time and look at every jutsu that uses it. A picture with another number of frames also needs its flipbook setting changed in `FX.dust`.
5. **Then in this order:** the new lightning (its sparks and flecks, note `2026-12-25-helper-lightning-new.md`), the 16 PvP moves (weakest particles listed in `2026-12-25-helper-pvp-group-e.md`), dash and substitution smoke (`KuraiCombatFX.KuraiRVfx`: pictures only, **never the way substitution works**), hits and swings in combat.
6. **Later, perhaps:** `JutsuFXFolder` (365 ready-made emitters, 67 textures) and `Assets` (221, 61 textures) belong to the older jutsu, which get a new look anyway: do not polish them.
7. Upload package Kurai, then Leaf, Sand and Mist. Never publish.

## Done means
Same number of particles or fewer, clearly better in a side-by-side picture, every picture in `used.md` with its origin, loads in main and in the villages, undo written down.
