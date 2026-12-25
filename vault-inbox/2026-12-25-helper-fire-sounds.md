# Fireball: real recordings (2026-12-25)

**In main's scripts (v1220 saved), not in a package, not in Leaf, not published: waits for the owner's yes.** Film: `progress/jutsu/fireball-v12-real-sound.mp4` (v11 = before the change).

**v12, owner: "make the explosion a little less loud and a little lower pitch".** Hit: volume 1.0 -> 0.7, speed 1 -> 0.88, start 1.72, full 0.70 s, silent at 1.43 s. The rest as in v11. Measured: 2.5-2.9 dB softer (3.0 as the ear weighs it); middle of the energy 158 -> 136 Hz (ear: 1204 -> 1058 Hz).
All from the Roblox Creator Store, creator **ProSoundEffects** (Roblox's sound-effect partner), free. All load in Studio, also as a normal `Sound`.
Chosen on description, loudness over time and pitch range, measured in Studio.

| Moment | Asset id | Title | Length | Settings | Why |
|---|---|---|---|---|---|
| **in** (pick) | 9114445674 | Fire Whoosh 15, "compressed kerosene and air torch, flamethrower starts" | 1.60 | start 0.33, speed 1, vol 2.2, fade out 0.98-1.08 | silence cut off; swells in 0.14 s, holds until it leaves |
| in 2 | 9114446277 | Fire Whoosh 6, same torch | 1.50 | start 0.20, vol 1.0 | harder puff, brighter, over in 0.25 s |
| in 3 | 9114441655 | Fire Whoosh 2, same torch, "flare ups" | 1.42 | start 0.13, vol 2.2 | softest, longest hold |
| **go** (pick) | 9114442751 | Fire Whoosh 2, same torch, "short punchy bursts" | 1.15 | start 0.26, speed 1, vol 1.1, fade out 0.71-0.81 | full in 0.03 s, push at 60-500 Hz, short: the roar takes over |
| go 2 | 9114442824 | Fire Whoosh 3, same torch | 1.80 | start 0.60, vol 1.0 | same push, held twice as long |
| go 3 | 9117985042 | Pyro Fire Ball Burst 4, "long whooshes of flame, gas hiss" | 2.50 | start 0.24, vol 2 | deepest thump plus 1.3 s of flame; dull on small speakers |
| **fly** (pick) | 9112825494 | Macho Destructo Fire 1, "huge fiery rumble, crackling, booming, loop" | 36.0 | looped, random start 1-30, speed 1, vol 1.2, fade in 0.15, out 0.22 | steadiest loop; its ends join at the same level |
| fly 2 | 9112825609 | Macho Destructo Fire 2 | 53.2 | same, vol 1.5 | deeper, less even |
| fly 3 | 9114439212 | Fire Whoosh 1, "searing burst, hissing, airy" | 9.0 | not looped, start 1.70, vol 0.6 | much brighter, more hiss |
| **hit** (pick) | 9114429501 | Fire Burst 10, "rumbling, wave of flame, searing, hissing, crashing" | 6.44 | start 1.72, speed 0.88, vol 0.7, full 0.70 s, then to 0 in 0.73 s | bright crack first, then deep body; gone with the picture |
| hit 2 | 9114554766 | Gas Fire Explosion 4, "huge roaring bursts" | 4.24 | start 0, vol 0.9 (v11 level), same fade | full after 0.04 s; more low end, distorted on purpose |
| hit 3 | 9114430090 | Fire Burst 3, "wave of flame, air release, crashing" | 5.35 | start 1.50, vol 1.1 (v11 level), same fade | swells slower (0.1 s), deepest |

**How real:** the torch sounds (in, go) are described as recordings of a real kerosene and air torch. For fly and hit the text only describes the fire; they may be mixed or processed by the studio that made them.

**Built in (tag KuraiFireReal):** `ReplicatedStorage.Kurai.InkFX`: `FX.sound(pos, name, volume, speed, from, hold, fade)`, the last three optional, old callers unchanged. `InkFire`: the four ids and settings; "in" always at speed 1; the ids went out of InkFX.
Small balls: speed 1.3, go 0.6, fly 0.65; hit 0.39 at speed 1.14, end of range 0.18 (the owner's change carried over). As everywhere, `FX.sound` varies the pitch by up to 5 % per cast (not the roar).
The flame tongue (InkFlame) uses the same "in" sound, so it changed too.
**Undo:** `ServerStorage.KuraiCombatOld.InkFX_firereal_2026-12-25` and `InkFire_firereal_2026-12-25` (put back both). Same as `jutsufx/ink/*_firereal_2026-12-25.luau.bak`.
**Tested in the editor, no playtest:** charge, flight, hit, small ball and end of range run without errors; every Sound had the right start, volume and speed, faded, and was gone afterwards. Not heard in game: `Sound`s do not play in the editor. Sounds are not preloaded (nor were the old ones), so the very first cast may be late.

**Checks:** Studio's own output recorded on this PC (only that program, nothing installed) and compared with the measured course: the same. All four sounds found in full in each of the three shots of the finished film; the hit falls on the burst in the picture. Volumes are set for the film, not yet heard at a distance in game.
For previews only, never upload: the recordings in `sfx/fireball/real/` (all twelve). Script: `sfx/fireball/clip_real.py`.
**Studio:** test folder removed.
