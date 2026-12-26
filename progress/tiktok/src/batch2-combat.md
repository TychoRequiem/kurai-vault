# Batch 2: combat clips (not filmed yet)

Owner, 26 December: "some combat clips in the next batch as well". This is the plan; the fight itself has not been scripted or tried. Filming waits until the main chat gives Leaf.

**Allowed:** the normal fight (CombatCore: fists, Katana, Black Rod, Executioner's Blade; hit string, finisher that throws back, block, parry, guard break, dash), Fireball, Thunderbolt, Earth Wall. **Not:** the sixteen PvP moves, class moves, old jutsu, executions, blood.

## How to film it
1. Everything of `vault-inbox/2026-12-26-helper-tiktok.md` (test settings, window size, `rig.luau`).
2. **The fight has to run on the film clock**, or it plays about three times too fast. Two ways; try the first for one swing before anything else:
   - Fighters are two R6 figures in approved outfits, anchored, moved by the shot's `each(t)`. Their animations are the game's own clips: load the track, `Play(0, 1, 0)`, and set `TimePosition` yourself every film frame. Hit sparks and trails: the game's own emitters, with `TimeScale` 1/5.83 and `Emit` at the hit.
   - Or the real CombatCore between two test characters, with the whole test filmed in real time while Studio is in front of the screen (then it draws 60 pictures a second). Needs the owner's yes, because it takes over the screen for some minutes.
3. **Outfits:** the 24 approved ones are in the wardrobe of MAIN. Check whether Leaf has them (`KuraiClothing`, `ServerStorage.KuraiKit`). If not: the village's own fighters (`fusae`, `chie`, `genta`, `morio`; `raizo`, `dosan`, `shiori` wear a headband with the leaf, not in close-up).
4. Sounds: the recordings in `sfx/*/real` may not leave Roblox. `cut.py` makes its own; add a clash (short noise, 2 to 6 kHz) and a thud.

## Shots
Places: street x 0, z 24180 to 24235 (ground 300.3); square x 0, z 24050 to 24105. Look `blue2` with glow 1 at night, `gold` at dusk, `dawn` in the morning.

| Video | Opening (first second) | Middle | End |
|---|---|---|---|
| 12 "One clean duel" (Katana, street, night) | two blades meet, low camera 7 studs away | string of three each way, camera follows sideways between the lanterns | finisher throws one back past the camera; "closed testing now" |
| 13 "One mistake" (parry, square, dusk) | swing comes in, `rate` .25 | parry: one push of the camera, then full speed again | guard broken, step back, silence; "Don't miss it." |
| 14 "No weapon needed" (fists, training field, morning) | first punch already on its way | four hits, each a short cut | finisher, wide shot; wave 0 deal |
| 15 "Fire against stone" (street, night) | Fireball flies towards us (`U_fire_front`) | Earth Wall rises, the ball bursts on it (`X["end"]` at the wall) | the other runs round the wall, hit; "closed testing now" |
| 16 "One against three" (square, night) | one stands, three walk in from the dark | dash, two fall, Thunderbolt on the third | one left under the root; "Bring your squad." and the deal |

Each shot 1.2 to 2.4 seconds, cuts on the beat of 0.6. Slow only on the parry and one finisher. Push on a hit: 1 stud forward in 3 frames, back in 9.
**About 14 takes, 45 seconds each.** First one swing as a test, look at it, then the rest.
