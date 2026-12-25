// floating test per connected shell. node shells.js <workdir> [eps=0.15] [lift=partNo:shell:dy]  -> float.json
const fs=require('fs'),S=process.argv[2],EPS=+(process.argv[3]||.15),GE=.3,lift=(process.argv[4]||'').split(':').map(Number);
const rd=(f,C)=>{const b=fs.readFileSync(S+'/'+f);return new C(b.buffer.slice(b.byteOffset,b.byteOffset+b.length))};
const V=rd('v.bin',Float32Array),T=rd('t.bin',Int32Array),H=rd('h.bin',Int32Array),J=JSON.parse(fs.readFileSync(S+'/inst.json')),G=JSON.parse(fs.readFileSync(S+'/g.json')),ga=rd('ga.bin',Float32Array),gc=rd('gc.bin',Float32Array);
const OX=2600,OZ=24000;
function gh1(g,a,x,z){const [x0,z0,st,nx,nz]=g,fx=(x-x0)/st,fz=(z-z0)/st;if(fx<0||fz<0||fx>=nx-1||fz>=nz-1)return NaN;const i=fx|0,j=fz|0,u=fx-i,v=fz-j,q=(p,r)=>a[r*nx+p];return(q(i,j)*(1-u)+q(i+1,j)*u)*(1-v)+(q(i,j+1)*(1-u)+q(i+1,j+1)*u)*v}
const ground=(x,z)=>{const h=gh1(G.a,ga,x,z);return isNaN(h)?gh1(G.c,gc,x,z):h};
let nt=0,ns=0;const P=J.parts.filter(p=>!p[10]);for(const p of P){const q=J.idx[p[5]];nt+=q[3];ns+=q[4]}
const X=new Float32Array(nt*9),sh=new Int32Array(nt),sp=new Int32Array(ns),sl=new Int32Array(ns),bb=new Float32Array(ns*6);for(let i=0;i<ns;i++)for(let k=0;k<3;k++){bb[i*6+k]=1e9;bb[i*6+3+k]=-1e9}
const pa=new Int32Array(ns+1);for(let i=0;i<=ns;i++)pa[i]=i;const find=a=>{while(pa[a]!==a){pa[a]=pa[pa[a]];a=pa[a]}return a},uni=(a,b)=>{a=find(a);b=find(b);if(a!==b)pa[a]=b};
let t=0,s0=0;P.forEach((p,pi)=>{const [vo,vn,to,tn,sn]=J.idx[p[5]],[px,py,pz]=p[6],R=p[7],[sx,sy,sz]=p[8];const w=new Float32Array(vn*3);
 for(let i=0;i<vn;i++){const x=V[(vo+i)*3]*sx,y=V[(vo+i)*3+1]*sy,z=V[(vo+i)*3+2]*sz;w[i*3]=R[0]*x+R[1]*y+R[2]*z+px-OX;w[i*3+1]=R[3]*x+R[4]*y+R[5]*z+py;w[i*3+2]=R[6]*x+R[7]*y+R[8]*z+pz-OZ}
 for(let k=0;k<sn;k++){sp[s0+k]=pi;sl[s0+k]=k}
 for(let i=0;i<tn;i++){const g=s0+H[to+i];sh[t]=g;const dy=(p[0]===lift[0]&&sl[g]===lift[1])?lift[2]:0;for(let k=0;k<3;k++){const v=T[(to+i)*3+k];for(let a=0;a<3;a++){const q=w[v*3+a]+(a===1?dy:0);X[t*9+k*3+a]=q;if(q<bb[g*6+a])bb[g*6+a]=q;if(q>bb[g*6+3+a])bb[g*6+3+a]=q}}t++}
 s0+=sn});
// ground contact: sample each triangle
const gd=new Float32Array(ns).fill(1e9);
for(let i=0;i<nt;i++){const o=i*9,g=sh[i];const L=Math.max(Math.hypot(X[o]-X[o+3],X[o+1]-X[o+4],X[o+2]-X[o+5]),Math.hypot(X[o]-X[o+6],X[o+1]-X[o+7],X[o+2]-X[o+8]),Math.hypot(X[o+3]-X[o+6],X[o+4]-X[o+7],X[o+5]-X[o+8]));const n=Math.min(12,Math.max(1,Math.ceil(L/1)));
 for(let a=0;a<=n;a++)for(let b=0;a+b<=n;b++){const u=a/n,v=b/n,w=1-u-v,x=X[o]*w+X[o+3]*u+X[o+6]*v,y=X[o+1]*w+X[o+4]*u+X[o+7]*v,z=X[o+2]*w+X[o+5]*u+X[o+8]*v,h=ground(x+OX,z+OZ),d=y-h;if(d<gd[g])gd[g]=d}}
for(let i=0;i<ns;i++)if(gd[i]<=GE)uni(i,ns);
// geometry
const A=new Float64Array(9),B=new Float64Array(9);
function ptTri2(px,py,pz,Q){const ax=Q[0],ay=Q[1],az=Q[2],abx=Q[3]-ax,aby=Q[4]-ay,abz=Q[5]-az,acx=Q[6]-ax,acy=Q[7]-ay,acz=Q[8]-az;let apx=px-ax,apy=py-ay,apz=pz-az;const d1=abx*apx+aby*apy+abz*apz,d2=acx*apx+acy*apy+acz*apz;const D=(x,y,z)=>{x-=px;y-=py;z-=pz;return x*x+y*y+z*z};if(d1<=0&&d2<=0)return D(ax,ay,az);
 const bx=px-Q[3],by=py-Q[4],bz=pz-Q[5],d3=abx*bx+aby*by+abz*bz,d4=acx*bx+acy*by+acz*bz;if(d3>=0&&d4<=d3)return D(Q[3],Q[4],Q[5]);const vc=d1*d4-d3*d2;if(vc<=0&&d1>=0&&d3<=0){const v=d1/(d1-d3);return D(ax+v*abx,ay+v*aby,az+v*abz)}
 const cx=px-Q[6],cy=py-Q[7],cz=pz-Q[8],d5=abx*cx+aby*cy+abz*cz,d6=acx*cx+acy*cy+acz*cz;if(d6>=0&&d5<=d6)return D(Q[6],Q[7],Q[8]);const vb=d5*d2-d1*d6;if(vb<=0&&d2>=0&&d6<=0){const w=d2/(d2-d6);return D(ax+w*acx,ay+w*acy,az+w*acz)}
 const va=d3*d6-d5*d4;if(va<=0&&d4-d3>=0&&d5-d6>=0){const w=(d4-d3)/((d4-d3)+(d5-d6));return D(Q[3]+w*(Q[6]-Q[3]),Q[4]+w*(Q[7]-Q[4]),Q[5]+w*(Q[8]-Q[5]))}const de=1/(va+vb+vc),v=vb*de,w=vc*de;return D(ax+abx*v+acx*w,ay+aby*v+acy*w,az+abz*v+acz*w)}
function segSeg2(P,i,j,Q,k,l){const d1x=P[j]-P[i],d1y=P[j+1]-P[i+1],d1z=P[j+2]-P[i+2],d2x=Q[l]-Q[k],d2y=Q[l+1]-Q[k+1],d2z=Q[l+2]-Q[k+2],rx=P[i]-Q[k],ry=P[i+1]-Q[k+1],rz=P[i+2]-Q[k+2],a=d1x*d1x+d1y*d1y+d1z*d1z,e=d2x*d2x+d2y*d2y+d2z*d2z,f=d2x*rx+d2y*ry+d2z*rz;let s=0,t=0;if(a<1e-12||e<1e-12)return 1e9;const c=d1x*rx+d1y*ry+d1z*rz,b=d1x*d2x+d1y*d2y+d1z*d2z,dn=a*e-b*b;s=dn>1e-9?Math.min(1,Math.max(0,(b*f-c*e)/dn)):0;t=(b*s+f)/e;if(t<0){t=0;s=Math.min(1,Math.max(0,-c/a))}else if(t>1){t=1;s=Math.min(1,Math.max(0,(b-c)/a))}const x=rx+d1x*s-d2x*t,y=ry+d1y*s-d2y*t,z=rz+d1z*s-d2z*t;return x*x+y*y+z*z}
function segTri(P,i,j,Q){const dx=P[j]-P[i],dy=P[j+1]-P[i+1],dz=P[j+2]-P[i+2],e1x=Q[3]-Q[0],e1y=Q[4]-Q[1],e1z=Q[5]-Q[2],e2x=Q[6]-Q[0],e2y=Q[7]-Q[1],e2z=Q[8]-Q[2],hx=dy*e2z-dz*e2y,hy=dz*e2x-dx*e2z,hz=dx*e2y-dy*e2x,a=e1x*hx+e1y*hy+e1z*hz;if(Math.abs(a)<1e-12)return false;const f=1/a,sx=P[i]-Q[0],sy=P[i+1]-Q[1],sz=P[i+2]-Q[2],u=f*(sx*hx+sy*hy+sz*hz);if(u<0||u>1)return false;const qx=sy*e1z-sz*e1y,qy=sz*e1x-sx*e1z,qz=sx*e1y-sy*e1x,v=f*(dx*qx+dy*qy+dz*qz);if(v<0||u+v>1)return false;const t=f*(e2x*qx+e2y*qy+e2z*qz);return t>=0&&t<=1}
const E=[[0,3],[3,6],[6,0]];
function dist2(i,j,lim){for(let k=0;k<9;k++){A[k]=X[i*9+k];B[k]=X[j*9+k]}for(const [a,b] of E)if(segTri(A,a,b,B)||segTri(B,a,b,A))return 0;let m=1e9;for(let k=0;k<9;k+=3){m=Math.min(m,ptTri2(A[k],A[k+1],A[k+2],B),ptTri2(B[k],B[k+1],B[k+2],A))}if(m<=lim)return m;for(const [a,b] of E)for(const [c,d] of E)m=Math.min(m,segSeg2(A,a,b,B,c,d));return m}
// triangle grid
const NB=1<<22,CS=3,key=(x,y,z)=>((Math.imul(x,73856093)^Math.imul(y,19349663)^Math.imul(z,83492791))>>>0)%NB;
const tb=new Float32Array(nt*6);for(let i=0;i<nt;i++)for(let a=0;a<3;a++){const o=i*9+a;tb[i*6+a]=Math.min(X[o],X[o+3],X[o+6]);tb[i*6+3+a]=Math.max(X[o],X[o+3],X[o+6])}
function cells(i,m,f){const o=i*6,x0=Math.floor((tb[o]-m)/CS),x1=Math.floor((tb[o+3]+m)/CS),y0=Math.floor((tb[o+1]-m)/CS),y1=Math.floor((tb[o+4]+m)/CS),z0=Math.floor((tb[o+2]-m)/CS),z1=Math.floor((tb[o+5]+m)/CS);for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++)for(let z=z0;z<=z1;z++)f(key(x,y,z))}
const st=new Int32Array(NB+1);for(let i=0;i<nt;i++)cells(i,0,k=>st[k+1]++);for(let i=0;i<NB;i++)st[i+1]+=st[i];const fl=new Int32Array(NB),it=new Int32Array(st[NB]);for(let i=0;i<nt;i++)cells(i,0,k=>{it[st[k]+fl[k]++]=i});
const lim=EPS*EPS;let tests=0;
for(let i=0;i<nt;i++){const gi=sh[i],o=i*6;cells(i,EPS,k=>{for(let q=st[k];q<st[k+1];q++){const j=it[q];if(sh[j]===gi)continue;const p=j*6;if(tb[p]>tb[o+3]+EPS||tb[p+3]<tb[o]-EPS||tb[p+1]>tb[o+4]+EPS||tb[p+4]<tb[o+1]-EPS||tb[p+2]>tb[o+5]+EPS||tb[p+5]<tb[o+2]-EPS)continue;if(find(gi)===find(sh[j]))continue;tests++;if(dist2(i,j,lim)<=lim)uni(gi,sh[j])}})}
// result groups
const gr=new Map(),root=find(ns);for(let i=0;i<ns;i++){const r=find(i);if(r===root)continue;if(!gr.has(r))gr.set(r,[]);gr.get(r).push(i)}
const tOf=new Map();for(let i=0;i<nt;i++){const r=find(sh[i]);if(r!==root){if(!tOf.has(r))tOf.set(r,[]);tOf.get(r).push(i)}}
const out=[];for(const [r,l] of gr){const b=[1e9,1e9,1e9,-1e9,-1e9,-1e9];let g=1e9;for(const i of l){for(let a=0;a<3;a++){b[a]=Math.min(b[a],bb[i*6+a]);b[a+3]=Math.max(b[a+3],bb[i*6+a+3])}g=Math.min(g,gd[i])}
 // gap to nearest other comp, search up to 6
 let gap=g,to=g<6?'ground':'none';let ts=tOf.get(r);if(ts.length>400){const q=[];for(let k=0;k<400;k++)q.push(ts[(k*ts.length/400)|0]);ts=q}const stamp=new Set();for(const R of [.6,2,6]){for(const i of ts)cells(i,R,k=>{for(let q=st[k];q<st[k+1];q++){const j=it[q];if(find(sh[j])===r)continue;const o=i*6,p=j*6;if(tb[p]>tb[o+3]+gap||tb[p+3]<tb[o]-gap||tb[p+1]>tb[o+4]+gap||tb[p+4]<tb[o+1]-gap||tb[p+2]>tb[o+5]+gap||tb[p+5]<tb[o+2]-gap)continue;const d=Math.sqrt(dist2(i,j,0));if(d<gap){gap=d;const u=P[sp[sh[j]]];to=u[1]+'/'+u[2]+'/'+u[3]+'/'+u[4]}}});if(gap<=R)break}
 const ps={};for(const i of l){const p=P[sp[i]],k=p[1]+'/'+p[2]+'/'+p[3]+'/'+p[4];(ps[k]=ps[k]||[p[0]]).push(sl[i])}
 out.push({n:l.length,c:[(b[0]+b[3])/2+OX,(b[1]+b[4])/2,(b[2]+b[5])/2+OZ].map(v=>+v.toFixed(2)),s:[b[3]-b[0],b[4]-b[1],b[5]-b[2]].map(v=>+v.toFixed(2)),gap:+gap.toFixed(2),to,above:+g.toFixed(2),ps})}
out.sort((a,b)=>b.gap-a.gap);fs.writeFileSync(S+'/float.json',JSON.stringify(out));
console.log('parts',P.length,'shells',ns,'tris',nt,'tests',tests,'| floating groups',out.length,'shells',out.reduce((a,b)=>a+b.n,0));
const by={};for(const o of out){const k=[...new Set(Object.keys(o.ps).map(q=>{const w=q.split('/');return w[0]+'/'+w[2]+'/'+w[3]}))].join('+');(by[k]=by[k]||[]).push(o.gap)}for(const [k,v] of Object.entries(by).sort((a,b)=>b[1].length-a[1].length))console.log(v.length,k,'gap',Math.min(...v),'..',Math.max(...v));

// ---------- lines and cloths: tied at both ends / all corners, nothing pierced, 9 studs of head room
const mat=g=>P[sp[g]][4].replace(/\d+$/,''),mod=g=>{const p=P[sp[g]];return p[1]+'/'+p[2]+'/'+p[3]},ROPE={rope:1,wire:1},SOFT={cloth:1,ochre:1,linen:1,trimcloth:1};
const tl=new Map();for(let i=0;i<nt;i++){const g=sh[i],m=mat(g);if(ROPE[m]||SOFT[m]){if(!tl.has(g))tl.set(g,[]);tl.get(g).push(i)}}
const Q9=new Float64Array(9);
function near(x,y,z,g,R,hard){let b=1e9,bj=-1;const x0=Math.floor((x-R)/CS),x1=Math.floor((x+R)/CS),y0=Math.floor((y-R)/CS),y1=Math.floor((y+R)/CS),z0=Math.floor((z-R)/CS),z1=Math.floor((z+R)/CS);for(let a=x0;a<=x1;a++)for(let c=y0;c<=y1;c++)for(let d=z0;d<=z1;d++){const k=key(a,c,d);for(let q=st[k];q<st[k+1];q++){const j=it[q];if(sh[j]===g)continue;const m=mat(sh[j]);if(hard&&SOFT[m])continue;const p=j*6;if(tb[p]>x+R||tb[p+3]<x-R||tb[p+1]>y+R||tb[p+4]<y-R||tb[p+2]>z+R||tb[p+5]<z-R)continue;for(let e=0;e<9;e++)Q9[e]=X[j*9+e];const v=ptTri2(x,y,z,Q9);if(v<b){b=v;bj=j}}}const h=ground(x+OX,z+OZ);const gg=Math.abs(y-h);if(gg<Math.sqrt(b))return [gg,'ground'];return [Math.sqrt(b),bj<0?'none':mod(sh[bj])+'/'+mat(sh[bj])]}
function down(x,y,z,own){let best=ground(x+OX,z+OZ),n='ground';for(let yy=y;yy>best-CS;yy-=CS){const k=key(Math.floor(x/CS),Math.floor(yy/CS),Math.floor(z/CS));for(let q=st[k];q<st[k+1];q++){const j=it[q],m=mat(sh[j]);if(!/^(adobe|strata|dune|stone|timber)/.test(m)||mod(sh[j])===own)continue;const o=j*9;const ax=X[o],az=X[o+2],bx=X[o+3],bz=X[o+5],cx=X[o+6],cz=X[o+8],D=(bz-cz)*(ax-cx)+(cx-bx)*(az-cz);if(Math.abs(D)<1e-6)continue;const u=((bz-cz)*(x-cx)+(cx-bx)*(z-cz))/D,v=((cz-az)*(x-cx)+(ax-cx)*(z-cz))/D;if(u<0||v<0||u+v>1)continue;const h=u*X[o+1]+v*X[o+4]+(1-u-v)*X[o+7];
 const e1x=bx-ax,e1y=X[o+4]-X[o+1],e1z=bz-az,e2x=cx-ax,e2y=X[o+7]-X[o+1],e2z=cz-az,nx=e1y*e2z-e1z*e2y,ny=e1z*e2x-e1x*e2z,nz=e1x*e2y-e1y*e2x;if(Math.abs(ny)/Math.hypot(nx,ny,nz)<.75)continue;if(!/^(Walls|Buildings|Bridges|Landmarks|Cliffs)/.test(mod(sh[j])))continue;if(h<y-.3&&h>best){best=h;n=mod(sh[j])}}}return [y-best,n]}
const soft=[];const LOW=/clothline|dyeyard|rugrack|roofset|lampost|basin|windfence|stall|cart|baskets|oven|waterstore|potrack|goods/;
for(const [g,ts] of tl){const m=mat(g),pts=[];for(const i of ts)for(let k=0;k<9;k+=3)pts.push([X[i*9+k],X[i*9+k+1],X[i*9+k+2]]);const far=p=>{let b=-1,r=p;for(const q of pts){const d=(q[0]-p[0])**2+(q[1]-p[1])**2+(q[2]-p[2])**2;if(d>b){b=d;r=q}}return r};const e0=far(pts[0]),e1=far(e0),L=Math.hypot(e0[0]-e1[0],e0[1]-e1[1],e0[2]-e1[2]);const F=[];let ends=[];
 const S3=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2]);const fm=p=>[p[0]+OX,p[1],p[2]+OZ].map(v=>+v.toFixed(1));
 if(ROPE[m]){if(L<2.5)continue;ends=[e0,e1];ends.forEach(p=>{const [d,w]=near(p[0],p[1],p[2],g,1.5,true);if(d>.3)F.push(['END',fm(p),+Math.min(d,9).toFixed(2),w])})}
 else{let ar=0,vo=0;for(const i of ts){const o=i*9,ax=X[o],ay=X[o+1],az=X[o+2],ux=X[o+3]-ax,uy=X[o+4]-ay,uz=X[o+5]-az,vx=X[o+6]-ax,vy=X[o+7]-ay,vz=X[o+8]-az,nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;ar+=Math.hypot(nx,ny,nz)/2;vo+=((ax-pts[0][0])*nx+(ay-pts[0][1])*ny+(az-pts[0][2])*nz)/6}
  if(ar<10||Math.abs(vo)/ar>.1)continue;const hy=bb[g*6+4]-bb[g*6+1];
  let mx=0,mz=0;for(const p of pts){mx+=p[0];mz+=p[2]}mx/=pts.length;mz/=pts.length;let a=0,b=0,c=0;for(const p of pts){const x=p[0]-mx,z=p[2]-mz;a+=x*x;b+=x*z;c+=z*z}const th=.5*Math.atan2(2*b,a-c),U=[Math.cos(th),Math.sin(th)],Wd=[-U[1],U[0]];const ext=f=>{let r=pts[0],v0=-1e9;for(const p of pts){const v=f(p);if(v>v0){v0=v;r=p}}return r},pu=p=>(p[0]-mx)*U[0]+(p[2]-mz)*U[1],pw=p=>(p[0]-mx)*Wd[0]+(p[2]-mz)*Wd[1];
  const wd=pw(ext(pw))-pw(ext(p=>-pw(p)));if(hy<.8*Math.max(wd,.1)&&wd>1.5)ends=[[1,1],[1,-1],[-1,1],[-1,-1]].map(([i,j])=>ext(p=>i*pu(p)+j*pw(p)));else ends=[1,-1].map(i=>ext(p=>i*pu(p)*.7+p[1]*1.5));
  ends.forEach(p=>{const [d,w]=near(p[0],p[1],p[2],g,1.5,false);if(d>.45)F.push(['CORNER',fm(p),+Math.min(d,9).toFixed(2),w])})}
 const own=mod(g),hit=new Map();for(const i of ts)cells(i,0,k=>{for(let q=st[k];q<st[k+1];q++){const j=it[q],h=sh[j];if(h===g||mod(h)===own)continue;const o=i*6,p=j*6;if(tb[p]>tb[o+3]||tb[p+3]<tb[o]||tb[p+1]>tb[o+4]||tb[p+4]<tb[o+1]||tb[p+2]>tb[o+5]||tb[p+5]<tb[o+2])continue;if(dist2(i,j,0)>0)continue;const c=[(X[i*9]+X[i*9+3]+X[i*9+6])/3,(X[i*9+1]+X[i*9+4]+X[i*9+7])/3,(X[i*9+2]+X[i*9+5]+X[i*9+8])/3];if(ends.some(e=>S3(e,c)<1.6))continue;hit.set(mod(h)+'/'+mat(h),fm(c))}});for(const [w,c] of hit)F.push(['THROUGH',c,0,w]);
 for(const i of ts){const c=[(X[i*9]+X[i*9+3]+X[i*9+6])/3,(X[i*9+1]+X[i*9+4]+X[i*9+7])/3,(X[i*9+2]+X[i*9+5]+X[i*9+8])/3];if(c[1]<ground(c[0]+OX,c[2]+OZ)-.1&&ROPE[m]){F.push(['UNDERGROUND',fm(c),0,'']);break}}
 if(L>12&&!LOW.test(own)){let w=null;for(let q=0;q<ts.length;q+=Math.max(1,ts.length>>6)){const i=ts[q],o=i*9;const [d,n]=down((X[o]+X[o+3]+X[o+6])/3,Math.min(X[o+1],X[o+4],X[o+7]),(X[o+2]+X[o+5]+X[o+8])/3,own);if(d<9&&(!w||d<w[0]))w=[d,n,fm([X[o],X[o+1],X[o+2]])]}if(w)F.push(['LOW',w[2],+w[0].toFixed(1),w[1]])}
 if(F.length)soft.push({p:P[sp[g]][0],m:own+'/'+m,s:sl[g],L:+L.toFixed(1),F})}
fs.writeFileSync(S+'/soft.json',JSON.stringify(soft));const sb={};for(const q of soft)for(const f of q.F){const k=q.m.split('/')[0]+'/'+q.m.split('/')[2]+' '+f[0];(sb[k]=sb[k]||new Set()).add(q.m.split('/')[1])}
console.log('--- lines and cloths: tested',tl.size,'shells, bad',soft.length);for(const [k,v] of Object.entries(sb).sort((a,b)=>b[1].size-a[1].size))console.log(v.size,k);
