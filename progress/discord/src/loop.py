from teaser import *
def loop():
    # strike first (also the poster frame), aftermath, then the leader coming down again: end meets start
    fr,fps=frames(TB,18.30,5.6); T=[]; t=18.78
    while t<20.9: T.append(t); t+=1.0/50
    while t<23.4: T.append(t); t+=1.6/50
    t=18.36
    while t<18.78: T.append(t); t+=1.0/50
    for t in T: yield grade(zoom(fr[min(int(round((t-18.30)*fps)),len(fr)-1)].astype(np.float32)/255,TBOX,1),1.08,1.05,.35)
if __name__=='__main__':
    import teaser
    L=logo_layer(1280,720)
    save(put_logo(next(still(grade(load(P+r'\gallery-2026-12-24\15-earth-wall-in-leaf.jpg')[60:592,372:1317],1.06,1.03,.3),1,1,1)),L),'peek-4-earth-wall.jpg',95)
    teaser.FPS=50; p=pipe(OUT+'peek-5-lightning-loop.mp4',17,'9000k'); n=0
    for x in loop(): p.stdin.write((np.clip(put_logo(x,L),0,1)*255+.5).astype(np.uint8).tobytes()); n+=1
    p.stdin.close(); p.wait(); print(n/50,'s')

