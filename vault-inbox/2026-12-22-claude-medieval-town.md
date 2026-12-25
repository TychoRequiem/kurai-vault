# Medieval town + open helmets (Claude, 2026-12-22)
Place4, not saved or published. Edit view only: meshes still have to be uploaded before they show in Play. Pictures: `shots/town_*.jpg`, `shots/cottage_*.jpg`, `shots/both_suits.jpg`.
- Town: `medieval/house/town.py` (10 buildings + walls, gate, tower, well, stalls, cart, graves...). `python town.py <name>` writes `bld/`, `shade_town.ps1 <names>` shades (ONE gentle Blender; never regenerate a piece while it is being shaded), `out/TownPlace.lua` `run({names})` places them in `workspace.Town`.
- Studio: `ServerStorage.TownLoader`, `StarterPlayerScripts.TownView` (hides far interiors and lights, not yet tried in Play).
- Undo: delete `workspace.Town` and `TownView`; old ground = `ServerStorage.TerrainBeforeTown` (PasteRegion at attribute Corner). `HouseStyle` only gained `hay` and `dirt`.
- Suits: both helmets open so the face shows, satin steel, sources `armour/r15/`.
