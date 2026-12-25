# Big root arch on the Leaf square, remodelled (Helper L)

**In Leaf since v254 (saved, not published).** Picture: `progress/leaf/root-installed.jpg` (owner's picture left, same spot now right, two more views). Older renders: `root-foot-*.jpg`.

**What:** trunk, both feet and all roots are one closed skin. Roots lie on the ground, bend, split and taper; the bark runs from the trunk into every root and gets gradually finer towards the ground (16 to 12 studs per repeat, no border). It shifts only in the deep folds between two roots and along the top of the arch.
**Cause of the old fault:** the installed mesh was an older version whose trunk stopped as an open cone above the ground.

| | Old | New |
|---|---|---|
| Triangles, bark | 6,784 in 1 mesh | 9,823 in 5 meshes (1.45 x) |
| Invisible blocks | 103 `ElderCol` + 3 `GapCol` | 16 `ElderCol` (solid core inside the trunk) |

**In the place:** `Workspace.KuraiRegions.Leaf.Nature.FallenElder`: `elder_west`, `elder_arch`, `elder_east`, `elder_trees`, `elder_strands`, 2 x `cordtop`. Material Wood and SurfaceAppearance copied from the old `bark`; mesh collision like the old one (strands do not collide).
**Assets (group 10611047), models:** west 90201035276581, arch 112638588579549, east 116471588327297, trees 96119366395789, strands 100135123838580.
**Source:** `world-art/leaf/root2.py`, `world-art/leaf/root2/`. `collision.luau` there was not used: the mesh collision follows the skin better.

## Measured
- 95 spots on both feet: collision mostly within 0.6 studs of the skin, at most 1.0 outside. The narrowest folds are filled, so nobody sinks in.
- Character-size box on a 4-stud grid round both feet: no invisible wall. Under the arch (2-stud grid, 7 high): free.
- Nothing touches a root any more except kerb stones and paving. Not tested in play.

## Moved (old place in `LeafCheckPivot`)
- `Scenes.WellYard.well` 1.7 studs, `WellYard.jars` 3.9, eastern `Props.laundry` 2.6.
- One `Greenery.bush` 3.7 studs; it already had a `LeafCheckPivot`, so this move is in `BigRootPivot`.
- 8 invisible `Collision.PropCol` that had stayed behind at old bench and line places: now at the benches and posts.

## Undo
Everything replaced is in `ServerStorage["KuraiLeafCheck_2026-12-24"].BigRoot_old` with `OldPath`.
1. Delete the 7 new parts in `FallenElder` and the 16 `Collision.ElderCol` with attribute `BigRootNew`.
2. Put `bark` back in `Nature.FallenElder`; the contents of the folders `ElderCol` and `GapCol` back in `Collision`. (`rope`, `timber` and `paper` there are copies only: they were not changed.)
3. Moved things: `PivotTo(GetAttribute("BigRootPivot") or GetAttribute("LeafCheckPivot"))` for the names above only.
Or go back to v252.

## Weak points
- Under 5 studs the bark stays coarse. In the deepest folds, clearest at the east foot, it is stretched and you see the line where two roots meet.
- Two old lantern cords stopped 1 stud below the bark; closed with a short piece of cord, not looked at up close.

## Queue item 21 (last bark strands)
I took these to be the 8 hanging strands: remade, they now leave the bark in a bend. A lantern that hung half inside the trunk is free. Wooden boards: not touched.