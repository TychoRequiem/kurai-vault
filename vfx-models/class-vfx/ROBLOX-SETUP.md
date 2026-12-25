# Class skill effects: setting up the parts in Roblox

Tested in Studio on 2026-12-24 with Tipping Stone (picture: `progress/class-skills/taijutsu-roblox-test.jpg`).

- **Import:** upload the `.glb` as Model and the PNGs as Image (Open Cloud, group 10611047; or the 3D Importer). Sizes come in as studs, 1 to 1. Roblox turns a glb half round; the files are already turned back, so positions in `timeline.json` fit as they are.
- **All parts:** Anchored, no collide, touch or query, CastShadow only for `solid`.
- **shell:** MeshPart, SmoothPlastic, Transparency at least 0.02 (soft edges), with a SurfaceAppearance: AlphaMode Transparency, ColorMap and EmissiveMask = the same sheet, EmissiveStrength 0.35 to 0.6. Fade with `MeshPart.Transparency`, colour with `SurfaceAppearance.Color` (both may change while playing).
- **Cells:** `brush_c0 .. c7` and so on are the same mesh with the UVs of another row of the sheet. Change with `part:ApplyMesh(template)` (tested: Size and SurfaceAppearance stay).
- **neon:** MeshPart, Material Neon, Color. **solid:** SmoothPlastic; with a sheet: SurfaceAppearance with ColorMap and Color.
- **What does not work:** a Decal on the mesh is projected from outside and ignores the UVs; `TextureID` (also on SpecialMesh) ignores the alpha.
- **ColorMap cannot be set by a game script.** Make the parts once in Studio with their SurfaceAppearance, keep them in ReplicatedStorage and clone them.
- **Preload** the templates (ContentProvider): without it a sheet appears about a second late and the bare mesh shows.
- **Play on the client.** One shared Heartbeat loop reads `timeline.json` while a cast runs; everything is removed at the end. The server only sends "cast, place, direction, time".
- `round1-src/luau_pose.py <skill> <frame> <asset ids json>` writes Luau that sets up one moment in Studio, to compare with the film.
