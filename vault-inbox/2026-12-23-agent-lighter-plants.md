# Lighter plants in Leaf (models-2 agent, 2026-12-23)
Sheet: `world-art/leaf/lighter-plants-2026-12-23.jpg` (old | new). Source: `world-art/leaf/light/` (`bamboo_light.py`, `tree_light2.py`, `tree_light2.json`).

**Bamboo, in Leaf v189:** a 5,184 -> 1,755 (64x), b 3,456 -> 1,170 (34x), c 6,336 -> 2,145 (61x). Together 835,776 -> 282,945 triangles. No collision before or after.
Undo: `ServerStorage["KuraiLightMeshes_2026-12-23"]` (old cane per type, instructions in attribute Undo).

**Trees: nothing changed in Leaf.** Lighter versions of all seven are built; jumper and giant_b are uploaded and were tested as temporary copies (removed).
- Lighter wood on the same parts changes the collision: jumper, 3,307 ray hits, 481 on only one of the two trees, 824 more than 0.3 stud apart. Control (old mesh applied the same way): 0 and 0.
- Old parts as invisible colliders do not work without script changes: `TreeJumpAim` and `Input` skip Transparency 1, `WalkingStuff` too; `KuraiNPC.Hooks` (sight) and the camera (Poppercam) look at transparency as well.
- Wood would save 1,435,489 triangles over all trees, leaves alone 107,974 (leaves have no collision).
- Vertex colours: check them in the uploaded mesh (EditableMesh GetColors); the first tree upload had lost them and turned white.
- A visible mesh with CollisionFidelity Box is lit differently in the shade; use Default.