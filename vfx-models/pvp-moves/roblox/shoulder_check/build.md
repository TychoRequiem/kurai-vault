# 2 Shoulder Check (E)
**Numbers:** press 0; sink into the back leg, go at 0.20 s, straight at where the enemy will be, 80 studs/s, at most 16 studs. Hit area 4 wide, 5 high, 2.8 deep, 1 stud in front. Damage 6, hit stop 0.06 s.
**Hit:** pushed 10 studs, off the ground 0.22 s, then skids on the feet with one hand down (poses of `H.landing`); enemy free 0.83 s after the hit, caster free 0.56 s after it.
**Wall within the push:** flat against it at 52 studs/s, slides down and hangs there; stun 1.15 s after the wall, free at 1.39 s. The wall gives way a little and swings back.
**Block:** no damage, both slide back 3.2 studs; blocker free after 0.44 s, caster after 0.78 s. **Miss:** 3 studs on the heels, free 0.46 s later.
**Tested:** hits still 10, 16; sideways 8, 12, 16; away 6, 10. Misses still 20 and away 14 (out of reach). Reaction 0.25 s after the wind-up starts: from 12 studs sideways stop, turn and dash make it miss; a sidestep from standing helps from 14 studs, not from 12; block works from 12. Jumping does not help.
**Parts:** no meshes, no pictures of its own. 4 unseen hosts. **Emitters (6):** push-off 6, feet 28 a second for 0.2 s, body 3, wall 7 and chips 8, skid 3 plus 24 a second for 0.2 s. Sheets already in the game: rockDust 131419220865023, fleck 95510019226843.
**Key poses:** sink 0.09, coil 0.17, drive 0.23, smash on the hit, through 0.12 after it. Set with `free = true` in `H.key` (limbs against the ground). All in `studio/ShoulderCheck.luau`.
**Test wall:** the training ground's own `Prop 3` (`H.wall`).