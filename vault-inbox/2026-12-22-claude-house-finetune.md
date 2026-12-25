# Medieval house + knight, Blight: Survival look (Claude, 2026-12-22)
Place4, not saved or published. Pictures: `shots/house_blight_*.jpg`, `shots/knight_helm2.jpg`.
- House: rougher beams, boarded roof/walls, slipped slates, fallen stones, moss, soot, muted colours, dimmer inside light. 167 meshes, 617k triangles: must be reduced and uploaded as real meshes before it can show in Play.
- Sources: `medieval/house/` (outside.py, inside.py, kit.py, post.py `weather()`); shade with `shade_gentle.ps1` (ONE Blender at a time; never `bake.ps1`).
- Undo: Studio `ServerStorage.OldMap.HouseData_v1`, `ServerStorage.HouseStyle_v1`, `HouseLoader_v1`; disk `medieval/house/backup_v1`.
- Knight: new ridged slotted helm, metal about half as bright. `armour/r15/designs.py`, `make15.py -- knight`. Edit view only so far.