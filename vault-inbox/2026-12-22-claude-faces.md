# New faces (live in Studio since 2026-12-22)

**System:** `ServerStorage.Assets.Faces`, applied by `LoadFace` in `StarterCharacterScripts.AppearanceHandler` (L1180). A face is separate Front decals on the `Fake` head: brows (tinted by hair colour), eye whites + iris (tinted) + blink per side, mouths 1-4 (2-4 = talking), one mark from `Patterns`. There was no face list: everyone shared one brow, one mouth and one eye pair per gender. The only saved value is the number `FacialMarking` (1-250; 1-24 without 15 show a mark).
**Kept fixed:** iris circle centre (282,159.5) r25 in 420-unit space, so Sharingan, Byakugan and the other eyes still line up. Lids overlap the iris: `EyeWhites` needs ZIndex 2 (the swap sets it).
**Made:** 66 PNGs, 512 px, `faces/png`; code `faces/src` (`python build.py`). All uploaded to the group and Approved. Sheet: `faces/faces-2026-12-22.jpg`.
**Swap:** `faces/swap.luau` holds every path with old id -> new id. Modes: `check`, `ids`, `script`, `undo`.
- `ids` alone: one new face per gender plus all new marks. No code change, but both genders share brow M1.
- `script` as well: all 12 faces, chosen by `FacialMarking % 6`. No new save data; the same character always gets the same face. Scars, cloth and beards then also keep their own colour.
**Backup:** `ServerStorage["KuraiFacesReplaced_2026-12-22"]` (56 decals). Script copy is made by the `script` mode in `KuraiCombatOld`.
**Checked:** contact sheets on 6 skin tones and at small size; all old ids match the live ones, all new ids carry the right name, the 5 script anchors are unique and the patched source compiles. **In game (Claude):** both steps run; own character, all 12 faces, 6 marks, blink, one talking mouth, Sharingan, Byakugan and one Mangekyo look right (`faces/faces-in-game-2026-12-22.jpg`). Script copy: `KuraiCombatOld["AppearanceHandler_faces_2026-12-22"]`. **Not checked:** under hair, Eight Gates.
**Left as is:** Kaguya, Rinnegan, Ketsuryugan and Maruigan eye whites, Gills, CBSeal, sage mouths, old copy `StoredBodyTemplate.AppearanceHandler`.

**Next set (drawn, only the 6 samples uploaded, nothing wired in):** 20 male + 20 female families, each Young, Adult, Old; 21 scar overlays (7 places x fresh, stitched, healed); 16 marking overlays; 11 more Kid, Rogue and Boss faces. Sheet: `faces/families-2026-12-22.jpg` (same in 3 parts). Layers `faces/png-families`, `png-overlays`, `png-npc`; packed 1024 px sheets and cell list `faces/png-sheets` + `index.json`. Code `faces/src`: `families.py`, `overlays.py`, `npc_own.py`, `pack.py`.
**Waits for:** check of the samples on real heads; one Studio test of Decal `UVScale`/`UVOffset` (177 uploads with packed sheets, 533 without); the rule for age, scars and markings.
**Markings redrawn as war paint (owner disliked the first 16):** `faces/markings-v2-2026-12-22.jpg`, code `faces/src/warpaint.py`; Boss M3 and F1 have new paint. They must lie under eyes, mouth and brows. Old ones: `faces/markings-old-2026-12-22`.
