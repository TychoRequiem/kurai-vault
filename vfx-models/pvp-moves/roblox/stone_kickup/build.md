# 8 Stone Kick-up (C)
**Numbers:** press 0; stomp and spot chosen 0.18 s (keeps running until then); block comes up 0.58 s; hit area 5.4 x 5.4 studs, growing to 7 high in 0.06 s, active 0.08 s; reach 32; free again 1.08 s. Damage 8, 12 studs up (the game's own launcher), falls about 9 studs towards the caster, down on their feet at 1.47 s (shared `H.landing`: upright in the last 0.36 s of the fall, crouch with one hand down, 0.35 s end lag, 0.20 s up into the stance). Hit stop 0.05 s.
**Spot:** where the enemy is at 0.18 s plus speed x 0.40 s, at most 32 studs away.
**Parts:** `ram` 456 and `side` 268 triangles, `plate0-2` 88 / 128 / 92, used nine times: 11 stones, 2 crack pictures (InkParts.Cracks), 3 unseen hosts. Material Slate, colour 204 182 154.
**Emitters (4):** foot dust 5, dust along the ridge 26 a second for 0.24 s, dust under the block 8, chips 9. Sheets that are already in the game: rockDust 131419220865023, fleck 95510019226843.
**Key poses:** lift 0.10, stomp 0.18, sink 0.27, deep 0.50, heave 0.59, hold 0.86, free 1.08. All values in `studio/StoneKickup.luau`.
**Meshes:** `mesh/*.mesh` + `about.json` (not uploaded), source `src/kickup_parts.py`.
