"""last tool result that starts with a given text, read from this session's log. python last.py <prefix>"""
import json,sys,glob,os
F=r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\subagents\agent-a59cf686d13c8d4cc.jsonl'
def last(pre):
    for l in reversed(open(F,encoding='utf8').readlines()):
        if '"tool_result"' not in l: continue
        try: m=json.loads(l)['message']['content']
        except Exception: continue
        for b in m if isinstance(m,list) else []:
            c=b.get('content') if b.get('type')=='tool_result' else None
            for t in ([c] if isinstance(c,str) else [q.get('text','') for q in c or [] if isinstance(q,dict)]):
                if t.startswith(pre): return t
if __name__=='__main__': t=last(sys.argv[1]); print(None if t is None else len(t))