"""python buildmd.py -> build.md for every round 1 skill, from meshes.json + timeline.json + the texts below"""
import json,os,re
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
T=dict(
tipping_stone=("taijutsu-kenjutsu","Tipping Stone (Taijutsu)","You stomp one end of a paving slab and the far end flings the enemy up.",
 "Caster: 0.20 knee high, 0.33 stomp, 0.80 stands on the low end, 1.18 hops off, 1.42 lands low. Target: 0.52 thrown, 0.95 to 1.35 hangs on his back (air combo), 1.76 lands.",
 "Tint `slab*` and `rock*` with the colour of the ground under the caster. Flat ground only: the low end sinks through the floor. The `chips` can stay out on weak PCs."),
hanging_cut=("taijutsu-kenjutsu","Hanging Cut (Kenjutsu)","Three cuts stay in the air as hair-thin lines; sheathing the sword closes them all.",
 "Caster: 0.24 hand on the sword, 0.33 / 0.51 / 0.68 the three cuts, 1.24 turned away and calm, 1.22 to 1.80 slides the sword in, 1.80 click. Target: 1.34 stops at the lines, 1.92 jolts, 2.4 on his knees.",
 "The time between the last cut and the click is free (the player decides): keep `line1..3` standing and start everything from 1.80 on at the click. `cut*`, `line*`, `slash*` share one place and angle per number."),
folded_return=("ninjutsu-medical","Folded Return (Ninjutsu)","A sheet of chakra folds itself round an enemy jutsu, becomes a swallow and flies back.",
 "Caster: 0.42 open palm, 0.85 pushed back, 1.12 handsign, 1.35 sends it off. Target: 0.24 throws, 1.80 blown back, 2.18 lands.",
 "`panel` is one triangle used eight times; the four `corner*` turn on the sides of the inner square. `body`, `ember`, `trail_c`, `bolt*` take the colour of the caught element (here fire). The swallow follows the target: use the timeline for shape and wings, own code for the flight. The enemy fireball in the film is not part of it."),
lifeline_stitch=("ninjutsu-medical","Lifeline Stitch (Medical)","A needle sews through the air to a wounded friend, closes the wound, and one tug pulls the friend out of danger.",
 "Caster: 0.16 winds up, 0.33 throws, 1.42 pulls with the whole body, 1.72 receives. Friend: kneels, 1.44 yanked, 1.78 lands beside you, 2.35 stands. Enemy: 1.54 hits the empty spot.",
 "Seven `stitch*` between caster and friend: spread them over the real distance (length = distance / 7). `cord` is one part between hand and chest, set its length every frame. `wound` and `sew*` stay on the friend's chest."),
hanging_scroll=("fuinjutsu-genjutsu","Hanging Scroll (Fuinjutsu)","A tall scroll drops behind the enemy and he is drawn into it as an ink painting; tearing the paper frees him.",
 "Caster: 0.14 handsign, 0.42 pulls down, 0.90 claps, 1.18 stamps. Target: 0.76 dragged backwards off his feet, 0.81 to 0.90 pure ink and gone, 2.14 stumbles out, 2.44 on one knee.",
 "From 0.90 to 1.92 the target is invisible and held; the hold may last longer, keep swapping painting cell 1 and 2 (0.1 s on 2, about 0.25 s apart). 0.81 to 0.90 and 1.92 to 2.06: all limbs of the target plain black. Tear = start of 1.92."),
upturned_lake=("fuinjutsu-genjutsu","Upturned Lake (Genjutsu)","Still water spreads above the enemy and the caster hangs in it upside down; the real one stands right under his reflection.",
 "Caster: 0.12 handsign, 0.34 to 0.56 sinks into the ground, 1.82 to 2.0 comes up under the reflection. Reflection: 0.66 to 0.86 grows out of the water, 1.36 lets the arms hang, 1.64 pulls back, 1.77 strikes. Target: looks left 0.80, right 1.16, up 1.56, 1.82 struck down.",
 "The reflection is a clone of the caster turned half round (CFrame.Angles(math.pi,0,0)), all parts one violet (belt and wraps pale lilac), no mesh of its own. Client side for the target only, or for everybody. The space under the reflection is the real place of the caster."))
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
    L=[f"# {title}","",idea,"",f"Length {J['length']} s. **{len(J['pieces'])} parts in total, at most {max(live)} visible at once, {len(J['emitters'])} emitters ({sum(e['count'] for e in J['emitters'])} particles), {len(tex)} sheets, {sum(m['tris'] for m in M.values())} triangles in the file.** Debris after {J['length']+.2:.1f} s.","",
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
