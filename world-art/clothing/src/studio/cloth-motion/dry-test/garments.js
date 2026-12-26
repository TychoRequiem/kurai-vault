'use strict';
// All garments with bones, with their real meshes: every point is moved by the bones as the engine does it and tested against the legs.
// node garments.js <ClothMotion.js> <sand07_bones.json> <models folder> [out.json] [titles, with a comma between]
const { figure, place, MOVES, M, camera, hold, still, STAND, REAL } = require('./run.js'), R = require('./roblox.js'), { G, V3, add, sub, mul } = R, fs = require('fs'), path = require('path');
const dir = process.argv[4], C = M.get('Config');
const SETS = [
	['Sand 7', 'sand07_bones.json', { DressFront: 'hq_v07_front', DressBack: 'hq_v07_back' }], ['Sand 8', 'sand08_bones.json', { DuneEnd: 'hq_v08_end' }],
	['Sand 9', 'sand09_bones.json', { SplitSkirtFront: 'hq_v09_front', SplitSkirtBack: 'hq_v09_back' }], ['Sand 10', 'sand10_bones.json', { ToggleFront: 'hq_v10_front', ToggleBack: 'hq_v10_back' }],
	['Sand 11', 'sand11_bones.json', { DrapeFront: 'hq_v11_front', DrapeBack: 'hq_v11_back' }], ['Sand 12', 'sand12_bones.json', { RobeFrontR: 'hq_v12_robefrontr', RobeFrontL: 'hq_v12_robefrontl', RobeBack: 'hq_v12_robeback' }],
	['Sand 48', 'sand48_bones.json', { TravelFrontR: 'hq_v48_travelfrontr', TravelFrontL: 'hq_v48_travelfrontl', TravelBack: 'hq_v48_travelback' }], ['Leaf 43', 'leaf43m_bones.json', { SkirtFrontR: 'hq_m43_SkirtFrontR', SkirtFrontL: 'hq_m43_SkirtFrontL', SkirtBack: 'hq_m43_SkirtBack' }], ['Leaf 44', 'leaf44m_bones.json', { WrapSkirtFront: 'hq_m44_WrapSkirtFront', WrapSkirtBack: 'hq_m44_WrapSkirtBack', LinenApron: 'hq_m44_LinenApron' }],
	['Sand 50', 'sand50_bones.json', { TownDressFront: 'hq_v50_towndressfront', TownDressBack: 'hq_v50_towndressback', TownVestFront: 'hq_v50_townvestfront', TownVestBack: 'hq_v50_townvestback' }], ['Sand 52', 'sand52_bones.json', { HighRobeFront: 'hq_v52_highrobefront', HighRobeBack: 'hq_v52_highrobeback' }], ['Sand 49', 'sand49_bones.json', { DuskLegR: 'hq_v49_dusklegr', DuskLegL: 'hq_v49_dusklegl' }], ['Sand 53', 'sand53_bones.json', { WorkBibSkirt: 'hq_v53_workbibskirt' }],
	['Mist 14', 'mist14_bones.json', { FogWrapFront: 'hq_v14_front', FogWrapBack: 'hq_v14_back' }], ['Mist 15', 'mist15_bones.json', { DiagTunicFront: 'hq_v15_diagtunicfront', DiagTunicBack: 'hq_v15_diagtunicback' }], ['Mist 16', 'mist16_bones.json', { HighVestFront: 'hq_v16_highvestfront', HighVestBack: 'hq_v16_highvestback' }], ['Mist 18', 'mist18_bones.json', { TideCoatFront: 'hq_v18_tidecoatfront', TideCoatBack: 'hq_v18_tidecoatback' }], ['Mist 54', 'mist54_bones.json', { WrapPanelR: 'hq_v54_wrappanelr', WrapPanelL: 'hq_v54_wrappanell', WrapPanelBack: 'hq_v54_wrappanelback' }], ['Mist 55', 'mist55_bones.json', { HalfSkirtFront: 'hq_v55_halfskirtfront', HalfSkirtBack: 'hq_v55_halfskirtback' }], ['Mist 56', 'mist56_bones.json', { LongBibSkirt: 'hq_v56_longbibskirt' }], ['Mist 57', 'mist57_bones.json', { FunnelTopFront: 'hq_v57_funneltopfront', FunnelTopBack: 'hq_v57_funneltopback' }], ['Mist 58', 'mist58_bones.json', { SplitCoatFront: 'hq_v58_splitcoatfront', SplitCoatBack: 'hq_v58_splitcoatback' }], ['Mist 59', 'mist59_bones.json', { BoatJacketFront: 'hq_v59_boatjacketfront', BoatJacketBack: 'hq_v59_boatjacketback', BoatSashEnds: 'hq_v59_boatsashends' }],
];
MOVES.slideout = { len: 2, f: hold(STAND, still({ pos: [0, 1.4, 0], root: 3, pitch: -42, vel: [0, 0, -36], legs: { R: [45, 8], L: [66, 12] } }), 0.4, 0.55, 1.5, 1.7) };
MOVES.kickout = { len: 1.8, f: hold(STAND, still({ pitch: -10, legs: { R: [82, 25], L: [-8] } }), 0.4, 0.5, 0.9, 1.1) };

const WIDTH = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }, KIND = { 5121: ['readUInt8', 1], 5123: ['readUInt16LE', 2], 5125: ['readUInt32LE', 4], 5126: ['readFloatLE', 4] };
function mesh(file) {
	const b = fs.readFileSync(path.join(dir, `${file}.glb`)), n = b.readUInt32LE(12), g = JSON.parse(b.toString('utf8', 20, 20 + n)), base = 28 + n;
	const get = (i) => {
		const a = g.accessors[i], v = g.bufferViews[a.bufferView], w = WIDTH[a.type], [r, z] = KIND[a.componentType], out = [];
		for (let k = 0; k < a.count; k++) { const q = []; for (let j = 0; j < w; j++) q.push(b[r](base + (v.byteOffset || 0) + (a.byteOffset || 0) + (k * w + j) * z)); out.push(q); }
		return out;
	};
	const p = g.meshes[0].primitives[0], J = g.skins[0].joints.map((j) => g.nodes[j].name), pos = get(p.attributes.POSITION), jo = get(p.attributes.JOINTS_0), we = get(p.attributes.WEIGHTS_0), ix = get(p.indices).flat(), edges = new Map();
	const edge = (a, c) => edges.set(`${Math.min(a, c)},${Math.max(a, c)}`, [Math.min(a, c), Math.max(a, c)]);
	for (let i = 0; i < ix.length; i += 3) { edge(ix[i], ix[i + 1]); edge(ix[i + 1], ix[i + 2]); edge(ix[i + 2], ix[i]); }
	return { pts: pos.map((q, i) => ({ p: new V3(...q), w: jo[i].map((j, k) => [J[j], we[i][k]]).filter((x) => x[1] > 1e-4) })), edges: [...edges.values()], tris: ix };
}
const inside = (cf, q0) => { const q = cf.PointToObjectSpace(q0); return Math.min(0.5 - Math.abs(q.X), 1 - Math.abs(q.Y), 0.5 - Math.abs(q.Z)); };
function drawn(acc, m) {
	const now = {}, go = (b, cf) => { const t = cf.times(b.CFrame).times(b.Transform); now[b.Name] = t.times(b.home.Inverse()).times(acc.handle.seat); b.Kids.forEach((k) => go(k, t)); };
	go(acc.handle.Kids[0], acc.handle.seat);
	return m.pts.map((q) => { let p = new V3(); for (const [n, w] of q.w) p = add(p, mul(now[n].PointToWorldSpace(q.p), w)); return p; });
}
C.set('Budget', 1e9); C.set('Full', 10);
const film = {}, tris = {};
if (require.main === module) console.log('\nALL GARMENTS, REAL MESHES. Deepest point inside a leg (studs), below the hinge zone (.35) | in brackets: most points deeper than .02 at one moment | widest 1% of the edges against rest');
const names = process.env.MOVES ? process.env.MOVES.split(',') : ['stand', 'walk', 'sprint', 'stop', 'slide', 'slideout', 'highkick', 'kickout', 'sidekick', 'sweep', 'jump', 'thrown', 'sit', ...REAL];
if (require.main === module) {
for (const [title, json, files] of SETS) {
	if (process.argv[6] && !process.argv[6].split(',').includes(title)) continue;
	if (!fs.existsSync(path.join(dir, json))) { console.log(title, 'no file'); continue; }
	if (!Object.keys(files).every((n) => M.get('Garments').get(n))) { console.log(title, 'no entry'); continue; }
	const D = JSON.parse(fs.readFileSync(path.join(dir, json), 'utf8')), out = [], meshes = D.map((d) => mesh(files[d.part]));
	tris[title] = meshes.map((m) => m.tris);
	for (const name of names) {
		const move = MOVES[name], c = figure(G.workspace, D); place(c, move.f(0));
		c.cloth.forEach((a) => { if (!R.tr(M.get('Attach')(a))) throw new Error(`${a.Name} not attached`); });
		const base = c.cloth.map((a, k) => drawn(a, meshes[k])), hinge = c.cloth.map((a) => Math.max(...Object.entries(a.bones).filter(([n]) => n.endsWith('_r1')).map(([, b]) => b.home.p.Y)));
		const legs = ['Right Leg', 'Left Leg'], rest2 = [0.5, -0.5].map((x) => G.CFrame.new(x, -2, 0)), wide = [], frames = [];
		let worst = 0, share = 0, where = '';
		for (let t = 0, i = 0; t <= move.len; t += 1 / 60, i++) {
			place(c, move.f(t)); camera.CFrame = c.torso.CFrame; M.get('Pump')(1 / 60, true);
			const legs2 = legs.map((n) => c.torso.CFrame.ToObjectSpace(c[n].CFrame)), now = c.cloth.map((a, k) => drawn(a, meshes[k]));
			let n = 0, all = 0;
			now.forEach((pts, k) => {
				pts.forEach((q, j) => {
					const own = D[k].limb, rel = own ? [G.CFrame.identity] : legs2, rest = own ? rel : rest2; // cloth on a leg: in the space of that leg
					const r = base[k][j]; if (!(Math.abs(q.X) < 20)) throw new Error(`${title} ${name} NaN`);
					if (r.Y > hinge[k] - 0.35 || Math.max(...rest.map((cf) => inside(cf, r))) > 0) return;
					all++; const d = Math.max(...rel.map((cf) => inside(cf, q)));
					if (d > 0.02) n++;
					if (d > worst) { worst = d; where = `${c.cloth[k].Name} rest (${r.X.toFixed(2)},${r.Y.toFixed(2)},${r.Z.toFixed(2)}) t ${t.toFixed(2)}`; }
				});
				if (i % 6 === 0) for (const [u, v] of meshes[k].edges) { const l = sub(base[k][u], base[k][v]).Magnitude; if (l > 0.06) wide.push(sub(pts[u], pts[v]).Magnitude / l); }
			});
			share = Math.max(share, n / Math.max(all, 1));
			if (process.argv[5]) frames.push({ t, legs: legs2.map((q) => [q.p, q.x, q.y, q.z].map((v) => [v.X, v.Y, v.Z])), pts: now.map((a, k) => a.map((q) => (D[k].limb ? legs2[legs.indexOf(D[k].limb)].PointToWorldSpace(q) : q)).map((q) => [q.X, q.Y, q.Z].map((v) => +v.toFixed(3)))) });
		}
		wide.sort((a, b) => a - b);
		out.push(`${name.padEnd(9)} ${worst.toFixed(3)} (${(share * 100).toFixed(0)}%) x${wide[Math.floor(wide.length * 0.99)].toFixed(2)}${worst > 0.025 ? '  ' + where : ''}`);
		if (process.argv[5]) film[`${title} ${name}`] = frames;
		c.cloth.forEach((a) => M.get('Release')(a));
	}
	console.log(`== ${title}\n   ${out.join('\n   ')}`);
}
if (process.argv[5]) { // piece by piece: too long for one text
	const f = fs.openSync(process.argv[5], 'w'), put = (x) => fs.writeSync(f, x);
	put('{"film":{'); Object.entries(film).forEach(([k, v], i) => put(`${i ? ',' : ''}${JSON.stringify(k)}:${JSON.stringify(v)}`)); put(`},"tris":${JSON.stringify(tris)}}`); fs.closeSync(f);
}
}
module.exports = { SETS, mesh, drawn, inside };
