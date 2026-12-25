# Class skill concepts, round 1 (Helper E, 2026-12-24)

**Done:** one new skill per class, made from pieces that go into Roblox. Waiting for the owner's look at `progress/class-skills/round-1.jpg` before anything else is made. The older concepts (Binding Seal and so on) are not used and were left alone.

- **List and ideas:** `vfx-models/class-vfx/CLASS-SKILLS.md` (50 skills, three ideas per class, look per class).
- **Films:** `taijutsu-kenjutsu/tipping-stone`, `taijutsu-kenjutsu/hanging-cut`, `ninjutsu-medical/folded-return`, `ninjutsu-medical/lifeline-stitch`, `fuinjutsu-genjutsu/hanging-scroll`, `fuinjutsu-genjutsu/upturned-lake` (each `.mp4`, `-sheet.jpg`, `-peak.jpg`).
- **Roblox files:** `<class folder>/roblox/<skill>/`: glb, PNG sheets, `timeline.json`, `meshes.json`, `build.md`. How to set the parts up: `vfx-models/class-vfx/ROBLOX-SETUP.md`.

| Skill | Parts (most at once) | Emitters | Sheets | Triangles |
|---|---|---|---|---|
| Tipping Stone | 30 (22) | 3 | 7 | 4,628 |
| Hanging Cut | 30 (15) | 1 | 4 | 3,464 |
| Folded Return | 24 (13) | 2 | 4 | 2,946 |
| Lifeline Stitch | 35 (16) | 2 | 6 | 3,720 |
| Hanging Scroll | 25 (12) | 2 | 7 | 4,568 |
| Upturned Lake | 26 (14) | 4 | 6 | 5,064 |

## Tested
- All six glb files: brought back into an empty Blender scene (`check.py`): sizes, transforms, UVs, triangles, faces the right way out. No problems left.
- **Studio (main, Edit):** only Tipping Stone, one moment (0.67 s): `progress/class-skills/taijutsu-roblox-test.jpg`. Shapes, sheets and colours match; amber comes out yellower (EmissiveStrength 0.6 is a little high, try 0.35). Left out of that picture: the particles, two of the five thrown stones. `ApplyMesh` works in Edit.
- **Not tested:** movement in Roblox, particles, night light, frame time, and the other five skills in Studio.

## Making the next one
Folder `vfx-models/class-vfx/round1-src/`. Copy the skill script that looks most like it.
1. Textures: function in `rtex2.py`, run `tools\heavy.ps1 light <full path>\rtex2.py <skill>`. Add the skill to `SKILLS` in `rtex.py`, `rkit.py` and to `D` in `finish.py`, `luau_pose.py`.
2. `r.ps1 <skill> export` (meshes and timeline), then `r.ps1 <skill> render name=a pct=50 spp=8 "frames=5,10,15"` (seconds) and `sheet.py <skill> a out/x.jpg 3 440`. Look, change, repeat.
3. `r.ps1 <skill> render name=full pct=100 spp=24` (35 to 75 s for 75 to 90 frames), then `finish.py <skill> full <file name> <peak frame> <20 frames>`.
4. `check.py` (through `heavy.ps1 blender`), text in `buildmd.py`, run it. `overview.py` needs the full frames of all six (removed now, render again).

## Pitfalls
- A Decal on a mesh is projected and ignores UVs; TextureID ignores alpha. Only SurfaceAppearance works. Its ColorMap can't be changed by a game script, so every row of a sheet is its own mesh copy.
- Roblox can't mirror a mesh: no negative scale (the kit stops on it).
- Roblox turns a glb half round on import; `rkit.py` turns it back beforehand.
- Sheets show up about a second late the first time: preload.
- Rows of upright brush spikes look like grass; use long flat strokes.
- `r.ps1` waits while another Blender runs. `InsertService:LoadAsset` gave one HTTP 500; the second try worked.

## In Roblox now
- `ServerStorage.KuraiClassFx_Test` in main: the imported meshes of Tipping Stone. Nothing left in Workspace; camera, clock and ShowDevelopmentGui were put back.
- Uploaded to group 10611047: meshes 118885697074945 (in use), 118441050751452 and 94364313488855 (first tries, not used); sheets brush_fill 119645153821473, brush_edge 111769716889647, seam 121374631448491, pit 89278093118654, chips 87977825563308, stone 122512010356342. `glint` is not uploaded yet.

## Open
- Owner: yes or no per skill, and on the other 44 ideas.
- Hanging Scroll's red stamp is an invented mark but comes close to real writing; change it if that bothers.
- Upturned Lake and Hanging Scroll need a clone of the character (violet, or plain black), so no mesh for that.
