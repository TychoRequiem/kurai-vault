import json,re
W=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d"
T=r"C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\ea3a0b95-588c-445d-8c29-fce99cc5c5e6\subagents\agent-a1ddaf1373731ef40.jsonl"
cmd=None
for l in open(T,encoding="utf-8"):
    if "class Fig:" not in l: continue
    c=json.loads(l).get("message",{}).get("content",[])
    for x in c if isinstance(c,list) else []:
        q=str(x.get("input",{}).get("command","")) if isinstance(x,dict) and x.get("type")=="tool_use" else ""
        if "class Fig:" in q and "recover" not in q: cmd=q
if not cmd: print("NOT FOUND")
else:
    for name in ("work\\pf3.py","stage.py","fire.py"):
        e=cmd.index("'@ | Out-File \"$w\\"+name+"\""); b=cmd.rindex("@'\n",0,e)+3; open(W+"\\"+name,"w").write(cmd[b:e]); print(name,e-b)
