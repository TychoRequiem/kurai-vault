"""python buildmd.py -> build.md for every round 1 skill, from meshes.json + timeline.json + the texts below"""
import json,os,re
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
T=dict(
bell_body=("taijutsu-kenjutsu","Bell Body (Taijutsu)","You stand still and take the blow; your body answers as a bronze bell, a breath later.",
 "Caster: 0.26 arms crossed before the face, 0.56 takes the blow, holds still, 1.20 opens the arms, 2.50 stands. Attacker: 0.50 punches, 0.90 stuck, 1.18 thrown back, 1.64 sits.",
 "`bell_front` and `bell_back` are two halves so that the near side is drawn after the person inside: turn the effect so that `front` faces the camera of the player who watches. The time between blow (0.50) and tone (1.10) can be stretched. A PointLight in the film (orange, at the blow and both tones) is not in the files. Emitters `dust_1`, `dust_2`, `dust_3` are one emitter that fires three times; 3 has a lower speed."),
)
hexs=lambda c:"#%02x%02x%02x"%tuple(int(round(min(1,x)*255)) for x in c)
def short(L,k=4):
    o=[]
    for x in L:
        if not o or o[-1]!=x: o.append(x)
    if len(o)>k: o=[o[round(i*(len(o)-1)/(k-1))] for i in range(k)]
    return " > ".join(o)
for sk,(fo,title,idea,pose,notes) in T.items():
    d=f"{ROOT}/{fo}/roblox/{sk}"; J=json.load(open(d+"/timeline.json")); M=json.load(open(d+"/meshes.json")); fps=J["fps"]; n=int(J["length"]*fps)
    live=[sum(1 for p in J["pieces"] if p["frame0"]<=f<p["frame0"]+len(p["keys"]) and p["keys"][f-p["frame0"]][13]<.99) for f in range(n)]; tex=sorted({p["tex"] for p in J["pieces"] if p["tex"]}|{e["tex"] for e in J["emitters"]})
    for f in os.listdir(d):
        if f.endswith(".png"): assert f[:-4] in tex,(sk,"unused sheet",f)
    group={}
    for k,m in M.items(): b=re.sub(r"_c\d+$","",k); g=group.setdefault(b,[0,m]); g[0]+=1
    L=[f"# {title}","",idea,"",f"Length {J['length']} s. **{len(J['pieces'])} parts in total, at most {max(live)} visible at once, {len({e['name'].split('_')[0] for e in J['emitters']})} emitters ({sum(e['count'] for e in J['emitters'])} particles), {len(tex)} sheets, {sum(m['tris'] for m in M.values())} triangles in the file.** Debris after {J['length']+.2:.1f} s.","",
     f"- **Import:** `{sk}.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.",
     "- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.","",f"**Poses (s):** {pose}","",f"**Mind:** {notes}","",
     "| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |","|---|---|---|---|---|---|---|---|"]
    for p in J["pieces"]:
        K=p["keys"]; s=lambda k:"%.1f x %.1f x %.1f"%tuple(k[7:10]); big=max(K,key=lambda k:k[7]*k[9]+k[7]*k[8]+k[8]*k[9]); ce=[k[14] for k in K]
        L.append(f"| {p['name']} | {p['mesh']}{'' if ce[0]<0 else ' c%d..c%d'%(min(ce),max(ce))} | {p['kind']} | {p['tex'] or '-'} | {p['frame0']/fps:.2f}, {(p['frame0']+len(K))/fps:.2f} | {short([s(K[0]),s(big),s(K[-1])])} | {short([hexs(k[10:13]) for k in K])} | {short(['%.2f'%k[13] for k in K],3)} |")
    if J["emitters"]:
        L+=["","| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |","|---|---|---|---|---|---|---|---|---|"]
        for e in J["emitters"]: L.append(f"| {e['name']} | {e['tex']} {e['grid'][0]}x{e['grid'][1]} | {e['time']:.2f}, {e['count']} | {e['lifetime'][0]} to {e['lifetime'][1]} | {e['speed'][0]} to {e['speed'][1]} | {' > '.join(str(x[1]) for x in e['size'])} | {e['acceleration']}, {e['drag']} | {' > '.join(hexs(c[1:]) for c in e['color'])} | spread {e['spread']}, box {e['box']}, {e['orientation']}, RotSpeed {e['rotspeed']} |")
    L+=["","| Sheet | Pixels |","|---|---|"]+[f"| {t} | {Image.open(d+'/'+t+'.png').width} |" for t in tex]+["","| Mesh | Copies (cells) | Triangles each | Size at scale 1 |","|---|---|---|---|"]+[f"| {b} | {c} | {m['tris']} | {m['size'][0]:.2f} x {m['size'][1]:.2f} x {m['size'][2]:.2f} |" for b,(c,m) in group.items()]
    open(d+"/build.md","w",encoding="utf-8").write("\n".join(L)+"\n"); print(sk,len(J["pieces"]),"parts, max",max(live),"at once;",len(J["emitters"]),"emitters;",len(tex),"sheets;",sum(m["tris"] for m in M.values()),"triangles;",len(M),"meshes")
