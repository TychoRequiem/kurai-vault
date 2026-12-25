# R6 animation pipeline (plain Python + numpy + Pillow + ffmpeg, CPU only)

`anims/*.py` (keyframe data) → `rig.py` (controls to joints) → `export/*.rbxmx` → `render.py` (previews, read back from the .rbxmx).

## Edit
- Each animation is a list of `(time, {controls}, ease)`. Controls are explained at the top of `rig.py`: hips, torso, head, arm aim, foot position on the ground. Legs solve themselves.
- Low hips need wide feet, otherwise the thigh shows through the torso. The rig already lifts the hips when needed and keeps weapon tips off the floor (`TIPS` in `rig.py` = blade lengths).
- `python build.py strip Fist1 q,side 30` shows every frame in `check/Fist1.png`.
- `python build.py export` writes all files and prints foot slide, floor clipping, fastest joint and parts inside each other.
- `python build.py sheet` / `python build.py videos sprint` make the contact sheets and videos. `python test_r6.py` checks the joint maths.

## Import into Studio
1. Right-click `ServerStorage` → Insert from File → pick the `.rbxmx`. It becomes a KeyframeSequence.
2. Right-click the KeyframeSequence → Save to Roblox. The owner must be the same user or group as the game.
3. Put the new id in the matching Animation in `ReplicatedStorage.DefaultAnims` (or the weapon's own set). Keep the old id in an attribute `OldId` so you can go back.

| New | Replaces |
|---|---|
| Fist1-5 / Katana1-5 | Hit0-4 / Katana0-4 |
| Heavy / Sprint / Block / HitReact1 | Heavy0-4 (fists) / Run / Block / Stuns 1 |
| All others | see ANIMATION-LIST.md; old names were not matched one by one |
| Sign1-6 | `CastingService.Signs` (now one animation per key, so remove the frozen TimePosition) |

## Check in Studio
- **Lengths:** hits land at the old wind-up (.20 / .45). The files are longer than the old ones (Fist .67 against .27-.40, Katana .70 against .50) because they include the settle back to guard. The next swing covers it. To cut it, stop the track at the `ComboEnd` marker with a 0.1 s fade. Nothing may wait on `track.Length` or `track.Ended`.
- **Matching a game wind-up:** start the track at `marker time - game wind-up` (Chakra Fist .30: start Heavy at .15). Cleave .45: start Katana5 .25 s late.
- **Weapon hit times:** HeavyBlade lands at .26 and .60, the others at .20 and .45. The notes give 0.2 and 0.26 without saying which weapon. Check WeaponStats.
- **Katana grip:** the previews assume the blade leaves the fist at 90 degrees, forward when the arm hangs (stock RightGrip), and that the left Dual blade sits the same way. A different grip turns every cut.
- **Signs** have no legs, torso or head (weight 0). Check that walking and sprinting still show underneath.
- **Speeds:** `track:AdjustSpeed(WalkSpeed / 16)` for Walk and `/ 32` for Sprint, or feet will slide.
- **Sprint is Movement priority** (the old Run was Action), so punches and blocks override it.
- **Pairs** (GripFinisher + GripVictim, GrabThrow + GrabThrowVictim, Carry + Carried) were never previewed together. Place the two roots in Studio. GrabThrowVictim starts at the catch (.20 of GrabThrow).
- **Swim, Climb, WallRun** are built upright around the root. If the game also turns the root, the lean doubles.
- Clothing, hair and the real head are not in the previews: look for clipping on the block, signs 1 and 2, and Katana5.
