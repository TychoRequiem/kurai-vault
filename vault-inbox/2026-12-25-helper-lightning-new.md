# Thunderbolt, new look "Ink thunder": example finished, NOT installed (2026-12-25, 15:20)
**Look at:** `progress/jutsu/ink-thunder.mp4` (34 s: NOW left, NEW right; day, night, side; real speed twice, then 5x slower) and `progress/jutsu/ink-thunder-studio.jpg` (20 moments).
**Owner's words that count:** "more than 1.4, new vfx like scratch this style"; blue, no yellow; "i dont need a storm cloud just a lightning shock"; "less darkness in the lightning as well". The owner has not seen this version.
**New since version 6**
- Ground shock in three pulses: bright body within 7 studs, then roots to about 14 and thin arcs to about 20 studs (at radius 7; new mesh `root2`). The hit area itself is still 7: the outer arcs do no damage.
- Strokes of the after-image stay joined; the splash strokes are bright blue instead of deep blue.
- ZonitoVisuals pictures (listed in `vfx-textures/zonito/used.md`): Spec12 = long sparks and blue flakes; LightningNew6 = small arcs when the bolt breaks up, now along the bolt from top to bottom, twice; Quick Fog Burst = low grey dust ring, 2.6 studs up so the ground does not cut it.
**Files** (`jutsufx/ink/lightning-new/`): `thunder.part.luau` (change only this), `build.py` -> `InkLightning.luau` (29,460 characters, ready to install), `ids.json` (all ids), `tag.ps1 <n>` + `film.luau` + `shoot.ps1` + `tostrip.py` (looking without uploading), `duo.py` (NOW/NEW film; paths of the frames are at the top). Meshes: `vfx-models/elemental-3d/lightning-new/game_geo.py`.
**Uploaded to group 10611047:** 7 pictures, model 128401563638796 with 16 meshes. All are approved. The upload turned the meshes half round: `TURN` in the code puts that right (set by `build.py`). The version with uploaded ids was filmed by day in Edit: bolt and strokes line up.
**Install, after the owner's yes**
1. Check that `ReplicatedStorage.Kurai.InkLightning` still has 13,828 characters. If not, someone changed it: copy it to `jutsufx/ink/InkLightning.luau` and run `python build.py` again.
2. Back up to `ServerStorage.KuraiCombatOld.InkLightning_inkthunder_2026-12-25`.
3. Insert model 128401563638796; put its 16 MeshParts in `ReplicatedStorage.Kurai.InkParts`, each named `thunder_` + its name (`thunder_crack0c` ...), Anchored; delete the empty model. This way no mesh has to be made while playing.
4. Check that `loadstring` compiles `lightning-new/InkLightning.luau`, then write it with `ScriptEditorService:UpdateSourceAsync`. Afterwards copy it over `jutsufx/ink/InkLightning.luau`.
5. Play test: Thunderbolt three times (three shapes), plus the other lightning jutsu in this module. Upload package Kurai, then the villages. Never publish.
**Undo:** put the backup's source back and delete the `thunder_*` parts.
**Cost per cast:** 6 emitters (5 + dust), about 154 particles (was about 140 in version 6), 14 beams (18 on the very first cast), 1 lamp + 1 in the hand, no new loop. Triangles per layer, two layers each: bolt 1,016 to 1,064, roots 1,280 / 1,146 / 1,130.
**Weak:** the dust is thin by night; at real speed the sparks are gone quickly; from behind the caster an outer arc can pass over the caster; the hand charge is unchanged.
**Not checked:** a play test with a player, step 3, the uploaded ids by night or from the side, whether the pictures load in the villages, slopes, ceilings, buildings, frame rate, sound. Films are slow motion in Edit, sped up again.
