D=r'C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\round2a-src'+'\\'
s=open(D+'buildmd.py',encoding='utf-8').read(); a=s.index("T=dict("); b=s.index("def ");
s=s[:a]+'''T=dict(
bell_body=("taijutsu-kenjutsu","Bell Body (Taijutsu)","You stand still and take the blow; your body answers as a bronze bell, a breath later.",
 "Caster: 0.26 arms crossed before the face, 0.56 takes the blow, holds still, 1.20 opens the arms, 2.50 stands. Attacker: 0.50 punches, 0.90 stuck, 1.18 thrown back, 1.64 sits.",
 "`bell_front` and `bell_back` are two halves so that the near side is drawn after the person inside: turn the effect so that `front` faces the camera of the player who watches. The time between blow (0.50) and tone (1.10) can be stretched. A PointLight in the film (orange, at the blow and both tones) is not in the files. Emitters `dust_1`, `dust_2`, `dust_3` are one emitter that fires three times; 3 has a lower speed."),
)
'''+s[b:]
s=s.replace("{len(J['emitters'])} emitters","{len({e['name'].split('_')[0] for e in J['emitters']})} emitters"); open(D+'buildmd.py','w',encoding='utf-8').write(s)
s=open(D+'check.py',encoding='utf-8').read(); s=s.replace('glob.glob(ROOT+"/*/roblox/*/*.glb")','[g for g in glob.glob(ROOT+"/*/roblox/*/*.glb") if any("/"+k+".glb" in g.replace(chr(92),"/") for k in ("bell_body","stair_of_air","leaning_blade","scabbard_home","trade_bolt","breath_out","hanging_cut_b"))]'); open(D+'check.py','w',encoding='utf-8').write(s)
f=r'C:\Users\matvo\Documents\Claude Game\vault-inbox\_inbox-index.md'; s=open(f,encoding='utf-8').read(); s=s.rstrip('\n')+'\n- [[2026-12-24-helper-class-concepts-2a]]: round 2a of the class skills (Taijutsu, Kenjutsu, Ninjutsu); Bell Body done first, five prepared; how to go on\n'; open(f,'w',encoding='utf-8').write(s)
