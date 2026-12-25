# 14 Clone Technique (B)
**Numbers:** only while running. Press 0; at 0.10 s a small puff and the run goes on as a clone: your own figure, same clip, same step, 41 studs/s straight on, 1 s. You: brake to 30 % for 0.06 s (only if the enemy is in front), cut away 55 degrees, full speed at 0.26 s. No damage. The clone goes up in smoke on a blow, a thrown thing, when it runs into someone, or after 1 s; it stands 0.06 s until the smoke covers it.
**No hidden stun:** their punch lasts 0.62 s as always. The smoke hides you for about 0.4 s (0.35 used in the test).
**Tells:** no shadow, no footsteps, and the small puff itself.
**Tested:** see MOVES.md, 14. Your answer starts at the earliest 0.25 s after their punch starts (your reaction time).
**Meshes:** none. **Emitters (4):** step dust 1 per step, small puff 3, big puff 4 + 5 low ones that roll out. Picture 16867522149 (ZonitoVisuals), no upload needed.
**For the game:** leave out `H.filmClock`; clone the figure once at the start of the fight, not at the press; the server moves only one point for the clone; test that the picture loads in the villages.