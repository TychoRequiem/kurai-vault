const path=process.argv[4], R=require(path+'/roblox.js'),{T,G,V3}=R; const {figure,place,M,camera,MOVES}=require(path+'/run.js');
M.get('Config').set('Budget',1e9);
const base=M.get('Garments').get('DressBack'), cape=new T(base); for(const [k,v] of [['Bones','K_c%d_r%d'],['Rows',5],['Margin',0.3],['Follow',0.3],['Tail',0.5]]) cape.set(k,v); M.get('Garments').set('TestCape',cape);
const bones=[{name:'K_root',parent:null,torso:[0,-.5,.8],part:[0,0,0]}];
[.7,0,-.7].forEach((x,c)=>{for(let r=0;r<5;r++){const t=[x,.9-.56*r,.58+.07*r]; bones.push({name:`K_c${c+1}_r${r+1}`,parent:r?`K_c${c+1}_r${r}`:'K_root',torso:t,part:[t[0],t[1]+.5,t[2]-.8]});}});
const D=[{part:'TestCape',centre:[0,-.5,.8],size:[1.8,2.8,.4],bones}];
const ins=(cf,h,p)=>{const q=cf.PointToObjectSpace(p);return Math.min(h[0]-Math.abs(q.X),h[1]-Math.abs(q.Y),h[2]-Math.abs(q.Z));};
for(const n of Object.keys(MOVES)){const m=MOVES[n],c=figure(G.workspace,D);place(c,m.f(0));if(!M.get('Attach')(c.cloth[0]))throw 1;let leg=0,tor=0,a=[99,-99];
for(let t=0;t<m.len;t+=1/60){place(c,m.f(t));camera.CFrame=c.torso.CFrame;M.get('Pump')(1/60,true);const p=M.get('Bodies').get(c).get('Panels').get(1).get('P');
for(let col=0;col<3;col++)for(let r=1;r<6;r++)for(const k of [0,.33,.66,1]){const q=p.get(col*6+r).Lerp(p.get(col*6+r+1),k);tor=Math.max(tor,ins(G.CFrame.new(0,0,0),[1,1,.5],q));for(const l of ['Right Leg','Left Leg'])leg=Math.max(leg,ins(c.torso.CFrame.ToObjectSpace(c[l].CFrame),[.5,1,.5],q));}
const u=p.get(7),v=p.get(12),g=Math.atan2(v.Z-u.Z,u.Y-v.Y)*57.3;if(t>.8){a[0]=Math.min(a[0],g);a[1]=Math.max(a[1],g);}}
console.log(n.padEnd(10),'leg',leg.toFixed(3),'torso',tor.toFixed(3),'lean of the cape',a.map(x=>x.toFixed(0)).join('..'));M.get('Release')(c.cloth[0]);}
