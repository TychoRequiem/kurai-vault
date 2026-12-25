# Katana: air cuts, draw cut, spin slash as real slices (main, 2026-12-23)
Clip, old left / new right, three cameras: `animations-r6\katana-air-2026-12-23.mp4` (71 s).
Handle fixed in the fist in every frame (90 deg, roll 0), edge first at the hit, start and end in the held pose. Same length, priority and markers as before.

| DefaultAnims | old id | new id | edge at hit old > new |
|---|---|---|---|
| KatanaAir0 down to the left | 18522310264 | 117940362470750 | .69 > 1.00 |
| KatanaAir1 flat backhand | 98807567642896 | 116405593128240 | .64 > .92 |
| KatanaAir2 flat forehand | 109363146500784 | 84321621485281 | .56 > 1.00 |
| KatanaAir3 rising backhand | 120943084853646 | 109193329707255 | .49 > .87 |
| KatanaAir4 long cut down | 88706114199843 | 104644300246553 | .56 > 1.00 |
| KDrawCut | 127870349850719 | 103964334419143 | handle rolled 157 deg > 0 |
| KSpinSlash | 106541461565150 | 135720965496320 | .58 > .98 |

- Back: attribute `OldIdSlices` on each Animation. No scripts changed.
- Leaf, Sand, Mist: only these 7 ids in `ReplicatedStorage.DefaultAnims` (package 124542628095984). Not changed there.
- Source: `anims\slices_air.py`, `check\air-build.luau`, `check\air-set.luau`, `runcut\sidebyside_air.py`.
- Who plays them: air cuts only the old swords (Uchiha Sword, Masamune, ...), not the plain Katana. Draw cut and spin = Kenjutsu.
- Open: White Zetsu has its own old air ids in ServerScriptService.
- Played in main (saving off, restored after): the five air cuts through the real Uchiha Sword code, in order, handle 0 deg. Draw cut and spin with the game's own play functions and timing, handle 0 deg; not cast as a jutsu, no opponent hit.
- `SwiftSlash`: done, see below.

## The other sword clips (main, 2026-12-23)
Clip from behind, old left / new right: `animations-r6\katana-rest-2026-12-23.mp4` (12.5 s); side and front of the new ones: same name `.jpg`. Checked in Edit with the uploaded ids, no playtest.

| DefaultAnims | old id | new id | was wrong |
|---|---|---|---|
| SwiftSlash | 18522310381 | 140023619608617 | handle 26 deg, blade in torso and left arm |
| SwordGrip (execution) | 18522310118 | 85861653649442 | handle 116 deg, stab 2.8 studs into the floor; now one long cut |
| HeavyBlade0 | 130399868909738 | 129036727470127 | handle 115-176 deg, blade in arm and head |
| HeavyBlade1 | 73144137670240 | 106949316811273 | same |
| HeavyBlade2 | 71679534741933 | 89639827977597 | same |
| HeavyBlade3 | 70806535936762 | 93610381330556 | same |
| HeavyBlade4 | 115058084701790 | 112539913736232 | same |
| HeavyBladeHeavy | 115862802460357 | 78458564545589 | same |
| SameCounter (big blade parry) | 75577043451281 | 114780831556255 | same |
| HimRelease0 (Kiba, Hiramekarei, Xi) | 18522310253 | 96180763871768 | handle 42 deg, blade in torso |
| HimRelease1 | 18522395920 | 85185401550342 | same |
| HimRelease2 | 18522396022 | 82867787214460 | same |
| HimRelease3 | 18522395906 | 95951698738500 | same |
| HimRelease4 | 18522305242 | 116792581287948 | same |
| Longsword0-4 | 18522386005, 18522310030, 18522305175, 18522386068, 18522370047 | the five HimRelease ids | handle 46-97 deg, blade in torso and head |
| BigSwordRun | 98637336728366 | 129576209953557 (= SwordRun) | handle 180 deg, tip in the floor |
| KibaBladesRun | 72276991327614 | 81495363887210 | handle 180 deg, both hands |

- Back: attribute `OldIdSlices`. No scripts changed. Leaf, Sand, Mist: these 21 values in `ReplicatedStorage.DefaultAnims` as well, nothing else.
- Fine as they were: KatanaIdle, KatanaBlock, KatanaBlockee, KatanaCounter, KatanaHeavy, SwordRun/In/Out, walk, jump, fall, dashes, Land, Slide, sheath and unsheath, Recoil, Block, Blockbreak, Push, stun 1-3 and Fling, BigSwordIdle, YoneIdle, SameRun.
- Left alone on purpose: EquipKusanagi (sword out of the mouth), ReleaseDurendal and Durendal0-2 (a hammer), Nuibari0-4 (needle thrusts), stun "1000Y" (special pose), Sheat (slight clipping, no script plays it).
- Not measured: Yoru (no tool in JutsuTools). `Dance of the Sun Halo` has its own copy of the old SwiftSlash.
- Big blade stopping a run: blade passes the torso for a few frames (.38) in the fade; not fixed.
- Source: `anims\slices_rest.py`, `check\rest-build.luau`, `check\rest-set.luau`, `runcut\restclip.py`.

### Air combo for the plain Katana (not changed, owner decides)
- `CombatCore.Moves` line 185 sends only `"Fist"` to `AirGate.fistAir`; Katana needs the same line before `CombatCore.track`, and `AirGate.fistAir` (lines 61-81) a version that calls the Uchiha Sword `Light` (lines 74-79 name OldFist).
- `AirGate.allowed` line 43 and `isTai` line 30: only the Taijutsu class may air combo, for the old swords as well. For sword users add Kenjutsu there.
- Damage now: Katana 6 per hit. Uchiha Sword air: 8 per hit (line 400, stun .8), air counter 8.5 (line 143, stun 1). Suggestion: 6 per air hit, so the air string is no stronger than the ground one.
