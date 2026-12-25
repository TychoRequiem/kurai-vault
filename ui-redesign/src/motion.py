"""hud-casting.mp4: same HUD nodes, driven only by position/size/transparency/rotation keyframes (all TweenService-able)."""
from hud import *
import shutil, tempfile
s = Screen('motion', 'day'); s.img('speed_lines', -40, -30, 2000, 1140, '#E0301C', 0, id='hit')
s.img('sun_disc', 900, 560, 120, 120, EL['fire'], 0, id='orb'); s.img('ink_splat', 930, 420, 320, 320, EL['fire'], 0, id='boom')
hud(s, hp=.92, ghost=.93, ch=.80, post=.5, combat=1, states=(), cds=False); topbar(s)
s.group(36, 1000, 330, 50, id='jc', a=0); s.img('brush_swath', 0, 0, 320, 44, INK, .9); s.clip(0, 0, 290, 44, id='jcf'); s.img('brush_swath', 0, 0, 320, 44, EL['fire'], .62); s.end(); s.ic('icons_main', 0, 10, 4, 36, PAPER); s.text('Fire Ball Fast', 54, 0, 170, 44, 25, 'lab', '#FFFFFF', sc=INK, sw=2); s.text('9', 226, 0, 44, 44, 30, 'num', '#FFFFFF', 'c', sc=INK, sw=2, id='jct'); s.end()
s.clip(380, 560, 1160, 270, id='slc'); s.img('brush_slash', 60, 6, 1040, 250, EL['fire'], .95); s.end()
cast(s, [('1', EL['fire']), ('1', None), ('2', None)], 'ready', first=EL['fire'])
s.anim = r'''
const $=i=>document.getElementById(i),L=(a,b,t)=>a+(b-a)*t,C=(t,a,b)=>Math.max(0,Math.min(1,(t-a)/(b-a))),Q=t=>1-(1-t)*(1-t),B=t=>1+2.7*Math.pow(t-1,3)+1.7*Math.pow(t-1,2);
const line=$('cast').children[0];
const HP=[[0,.92],[.7,.92],[.82,.74],[1.5,.74],[1.62,.55],[9,.55]],GH=[[0,.92],[1.15,.92],[1.5,.74],[2.0,.74],[2.35,.55],[9,.55]],CH=[[0,.80],[4.0,.80],[4.25,.62],[9,.74]],PO=[[0,0],[2.55,0],[2.65,.46],[3.6,.46],[5.4,0],[9,0]];
const K=(k,t)=>{for(let i=1;i<k.length;i++)if(t<=k[i][0])return L(k[i-1][1],k[i][1],C(t,k[i-1][0],k[i][0]));return k.at(-1)[1]};
window.SEEK=ms=>{const t=ms/1000;
 let h=K(HP,t),g=K(GH,t),c=K(CH,t),p=K(PO,t);
 $('hpf').style.width=544*h+'px';$('hpe').style.left=731+544*h+'px';$('hpg').style.width=544*g+'px';$('hpn').firstChild.textContent=Math.round(420*h);
 $('chf').style.width=544*c+'px';$('che').style.left=731+544*c+'px';$('chn').firstChild.textContent=Math.round(600*c);
 $('pst').style.width=536*p+'px';$('pst').style.left=960-268*p+'px';
 let sh=0;for(const[a,m]of[[.7,9],[1.5,12],[2.55,5]])if(t>a&&t<a+.3)sh=Math.sin((t-a)*62)*m*(1-(t-a)/.3);
 $('band').style.transform=`translate(${sh}px,${Math.abs(sh)*.35}px)`;
 $('hit').style.opacity=Math.max(t>.7?.75*(1-Q(C(t,.7,1.05))):0,t>1.5?.9*(1-Q(C(t,1.5,1.95))):0);
 let q=C(t,.72,.92);$('cmb').style.opacity=q;$('cmb').style.transform=`scale(${L(1.7,1,B(q))})`;
 $('cmbf').style.width=206*(t<1.5?1-.06*C(t,.9,1.5):t<2.55?1-.1*C(t,1.5,2.55):1-.42*C(t,2.55,7))+'px';
 const out=C(t,4.12,4.4);$('cast').style.opacity=1-out;$('cast').style.transform=`translateY(${-46*Q(out)}px)`;
 line.style.transformOrigin='0 50%';line.style.transform=`scaleX(${Q(C(t,2.75,3.0))})`;
 [3.0,3.35,3.7].forEach((a,i)=>{const u=C(t,a,a+.17),e=$('sg'+i),r=[-4,3,-2][i];e.style.opacity=u>0?Math.min(1,u*2):0;e.style.transform=`scale(${L(1.75,1,B(u))}) rotate(${L(r-22,r,u)}deg)`});
 const sw=Q(C(t,3.98,4.14)),so=C(t,4.26,4.6);$('slc').style.width=1160*sw+'px';$('slc').style.opacity=1-so;
 const o=C(t,4.12,4.5);$('orb').style.opacity=o>0&&o<1?1:0;$('orb').style.left=L(900,1035,o)+'px';$('orb').style.top=L(600,480,o)+'px';$('orb').style.transform=`scale(${L(1.25,.55,o)}) rotate(${o*300}deg)`;
 const b=C(t,4.5,4.95);$('boom').style.opacity=b>0?1-b*b:0;$('boom').style.transform=`scale(${L(.4,1.25,Q(b))}) rotate(20deg)`;
 const j=C(t,4.3,4.5);$('jc').style.opacity=j;$('jc').style.left=L(-60,36,Q(j))+'px';$('jcf').style.width=290*(1-C(t,4.4,13.4))+'px';$('jct').firstChild.textContent=Math.ceil(9-Math.max(0,t-4.4));
};SEEK(0);'''
s.write(); d = tempfile.mkdtemp(dir=os.environ['S']); N, F = 200, 30
f = os.path.join(os.environ['S'], 'mj.json'); json.dump([dict(url='file:///' + os.path.join(OUT, 'motion.html').replace('\\', '/'), w=W, h=H, scale=2/3, frames=dict(n=N, fps=F, dir=d))], open(f, 'w'))
r = subprocess.run(['node', os.path.join(HERE, 'shot.mjs'), f], capture_output=True, text=True); print(r.stdout, r.stderr[-600:])
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(F), '-i', os.path.join(d, '%04d.jpg'), '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(ROOT, 'hud-casting.mp4')], check=True)
im = Image.new('RGB', (1920, 1080))
for i, t in enumerate([.8, 1.6, 2.7, 3.1, 3.8, 4.1, 4.35, 4.65, 6.0]): im.paste(Image.open(os.path.join(d, '%04d.jpg' % round(t * F))).resize((640, 360)), ((i % 3) * 640, (i // 3) * 360))
im.save(os.path.join(os.environ['S'], 'mo.jpg')); shutil.rmtree(d)
