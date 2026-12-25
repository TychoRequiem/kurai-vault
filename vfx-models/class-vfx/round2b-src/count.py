"""python count.py <skill>: parts visible at once, emitters, triangles, unused or missing sheets"""
import json,sys,os
from rtex import folder
for sk in sys.argv[1:]:
    d=folder(sk); J=json.load(open(d+"/timeline.json")); M=json.load(open(d+"/meshes.json")); n=int(J["length"]*30)
    live=[[p["name"] for p in J["pieces"] if p["frame0"]<=f<p["frame0"]+len(p["keys"]) and p["keys"][f-p["frame0"]][13]<.99] for f in range(n)]; k=max(range(n),key=lambda i:len(live[i])); T={p["tex"] for p in J["pieces"] if p["tex"]}|{e["tex"] for e in J["emitters"]}; F={f[:-4] for f in os.listdir(d) if f.endswith(".png")}
    ok=lambda t:t in F or t+"_color" in F; print(sk,len(J["pieces"]),"parts, max",len(live[k]),"at %.2f"%(k/30),"|",len(J["emitters"]),"emitters",sum(e["count"] for e in J["emitters"]),"particles |",sum(m["tris"] for m in M.values()),"tris",len(M),"meshes | missing",[t for t in T if not ok(t)],"unused",[f for f in F if not any(f==t or f in(t+"_color",t+"_normal",t+"_glow") for t in T)]); print("  ",live[k] if len(live[k])>18 else "")
