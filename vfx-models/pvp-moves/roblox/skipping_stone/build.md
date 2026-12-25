# 1 Skipping Stone (E)
**Numbers:** press 0; stone leaves the hand 0.20 s, 95 studs/s, reach 60; touches the ground every 9 studs, 0.28 to 1.03 studs high; hit area 1.5 wide, 0.9 high. Aim leads a runner (`H.lead`). You keep running until 0.30 s, free again 0.56 s. Damage 4, stun 0.50 s, 0.20 s up into the stance.
**Enemy:** feet taken away, catches itself on its hands, one foot under it, up. Never flat on the ground.
**Parts:** `pebble` 340 triangles, Slate, colour 178 172 162, 1.3 x the mesh size. One trail (0.48 wide, 0.16 s).
**Emitters (3):** puff 2 and chips 3 at each touch, dust 5 where the enemy comes down. Sheets already in the game.
**Tested:** hits still, sideways and away at 10, 20, 30. Who moves 0.25 s after the wind-up starts (stop, turn, dash, jump) is missed from 20. Who only reacts to the stone itself is still hit at 20, and gets away by jumping or stopping at 30.