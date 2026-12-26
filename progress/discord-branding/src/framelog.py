"""film.ps1 frames + the stage's log -> one list of picture files per shot"""
import os,sys,re
def read(log,frames):
    t=log.split(); first=int(t[0]); ms=first; cur=None; L=[]; it=iter(t[1:])
    for x in it:
        if x.startswith('|'): cur=x[1:]; continue
        ms+=int(x); L.append((cur,ms))
    shots=sorted(int(f[:-4]) for f in os.listdir(frames) if f.endswith('.jpg')); out={}; miss=0; last=None
    import bisect
    for (n,a),(_,b) in zip(L,L[1:]):
        i=bisect.bisect_left(shots,b-5)-1
        if i>=0 and shots[i]>=a+70: last=shots[i]
        else: miss+=1
        out.setdefault(n,[]).append(os.path.join(frames,f'{last}.jpg'))
    return out,miss
