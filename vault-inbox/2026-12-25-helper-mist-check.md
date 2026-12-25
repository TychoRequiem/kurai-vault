# Mist check, round 1: scan (item 50)

IN PROGRESS. Mist (118521070278340), edit mode, start v155, nothing changed yet. StarterGui.ShowDevelopmentGui is off for the pictures (must go back to on).

- Method: true triangles of all 721 meshes via `AssetService:CreateEditableMeshAsync` (kept in `shared.MM`), so the visible surface can be compared with the invisible collision blocks.
- Before: 281 bare parts of 45 kinds; floating 34 objects (first look: lilies on water, notice tags, boats = false alarm); sunken 0; doubled 0; same height exact 31 pairs (4 looked at, none flickers); 0 loose (unanchored) parts.
- Triangles visible in the village: 3.19M.
