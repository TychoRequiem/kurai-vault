'use strict';
// What the eye sees, with our own animations: holes (thigh with trousers in front of the cloth, square studs), the angle of the panels between steps, how long a panel stands out alone.
// CLOTH_CLIPS=clips.json node real.js <ClothMotion.js> <sand07_bones.json> <models> [part of a title]
const { figure, place, MOVES, M, camera, REAL } = require('./run.js'), R = require('./roblox.js'), { G, V3 } = R, fs = require('fs'), path = require('path');
const { SETS, mesh, drawn } = require('./garments.js');
const dir = process.argv[4], only = process.argv[5] || '', C = M.get('Config'), S = 0.04, PUFF = 0.07;
C.set('Budget', 1e9); C.set('Full', 10);
const STILL = { 'Sand 7': ['hq_v07.glb', 'SandDress', 'sand07_parts.json'] };
function part(file, name, parts) {
	const b = fs.readFileSync(path.join(dir, file)), n = b.readUInt32LE(12), g = JSON.parse(b.toString('utf8', 20, 20 + n)), base = 28 + n;
	const node = g.nodes.find((q) => q.name === name), p = g.meshes[node.mesh].primitives[0], c = JSON.parse(fs.readFileSync(path.join(dir, parts), 'utf8'))[name].center;
	const get = (i) => {
		const a = g.accessors[i], v = g.bufferViews[a.bufferView], o = [], w = { SCALAR: 1, VEC3: 3 }[a.type], z = { 5123: 2, 5125: 4, 5126: 4 }[a.componentType];
		for (let k = 0; k < a.count * w; k++) { const q = base + (v.byteOffset || 0) + (a.byteOffset || 0) + k * z; o.push(z === 2 ? b.readUInt16LE(q) : a.componentType === 5126 ? b.readFloatLE(q) : b.readUInt32LE(q)); }
		return o;
	};
	const f = get(p.attributes.POSITION), pts = [];
	for (let i = 0; i < f.length; i += 3) pts.push(new V3(f[i], f[i + 1], f[i + 2]));
	const mid = (k) => (Math.min(...pts.map((q) => q[k])) + Math.max(...pts.map((q) => q[k]))) / 2, m = [mid('X'), mid('Y'), mid('Z')];
	return { pts: pts.map((q) => new V3(q.X - m[0] + c[0], q.Y - m[1] + c[1], q.Z - m[2] + c[2])), tris: get(p.indices) };
}
// furthest cloth (side * z) on a grid over x, y
const W = 60, H = 60, X0 = -1.2, Y0 = -2.3;
function layer(map, pts, tris, side) { // keeps the largest side * z
	for (let i = 0; i < tris.length; i += 3) {
		const a = pts[tris[i]], b = pts[tris[i + 1]], c = pts[tris[i + 2]], D = (b.X - a.X) * (c.Y - a.Y) - (c.X - a.X) * (b.Y - a.Y);
		if (Math.abs(D) < 1e-7) continue;
		const x1 = Math.max(0, Math.ceil((Math.min(a.X, b.X, c.X) - X0) / S)), x2 = Math.min(W - 1, Math.floor((Math.max(a.X, b.X, c.X) - X0) / S));
		const y1 = Math.max(0, Math.ceil((Math.min(a.Y, b.Y, c.Y) - Y0) / S)), y2 = Math.min(H - 1, Math.floor((Math.max(a.Y, b.Y, c.Y) - Y0) / S));
		for (let y = y1; y <= y2; y++) for (let x = x1; x <= x2; x++) {
			const px = X0 + x * S - a.X, py = Y0 + y * S - a.Y, u = (px * (c.Y - a.Y) - (c.X - a.X) * py) / D, v = ((b.X - a.X) * py - px * (b.Y - a.Y)) / D;
			if (u < -1e-6 || v < -1e-6 || u + v > 1 + 1e-6) continue;
			const z = side * (a.Z + (b.Z - a.Z) * u + (c.Z - a.Z) * v), k = y * W + x;
			if (!(map[k] > z)) map[k] = z;
		}
	}
}
// how far a leg box reaches out along z at x, y
function reach(cf, x, y, side) {
	const o = cf.PointToObjectSpace(new V3(x, y, 0)), d = cf.VectorToObjectSpace(new V3(0, 0, side)); let lo = -1e9, hi = 1e9;
	for (const [k, h] of [['X', 0.5 + PUFF], ['Y', 1], ['Z', 0.5 + PUFF]]) {
		if (Math.abs(d[k]) < 1e-9) { if (Math.abs(o[k]) > h) return -1e9; continue; }
		const a = (-h - o[k]) / d[k], b = (h - o[k]) / d[k]; lo = Math.max(lo, Math.min(a, b)); hi = Math.min(hi, Math.max(a, b));
	}
	return hi > lo ? hi : -1e9;
}
// highest cloth on a grid over x and side * z (0 to 1.6): a thigh under a lifted panel is not a hole
function roof(map, pts, tris, side) {
	const q = pts.map((p) => new V3(p.X, side * p.Z + Y0, p.Y)); layer(map, q, tris, 1);
}
// trouser legs: the turns added up from the leg (+ = forwards), rows 1 to 3
function legs(title, D) {
	console.log(`== ${title}: turns against the leg, rows 1 to 3, when the leg is furthest forward and furthest back; most in the whole movement: towards the leg, off the leg`);
	for (const name of ['stand', 'slide', 'sit', 'sweep', 'highkick', ...REAL]) {
		const move = MOVES[name], c = figure(G.workspace, D), rows = []; place(c, move.f(0)); c.cloth.forEach((a) => M.get('Attach')(a));
		for (let t = 0; t <= move.len; t += 1 / 60) {
			place(c, move.f(t)); camera.CFrame = c.torso.CFrame; M.get('Pump')(1 / 60, true); if (t < 0.3) continue;
			const body = M.get('Bodies').get(c), list = [...body.get('Panels').values()].filter((q) => q.get('Piece') === c.cloth[0]), cf = c.torso.CFrame.ToObjectSpace(c['Right Leg'].CFrame);
			rows.push({ leg: Math.atan2(cf.y.Z, cf.y.Y) * deg, turn: list.map((q) => [1, 2, 3].map((r) => { const g = (T_) => { const a = T_.get(r), b = T_.get(r + 1); return Math.atan2(-(b.Z - a.Z), a.Y - b.Y) * deg; }; return g(q.get('P')) - g(q.get('Rest')); })) });
		}
		rows.sort((a, b) => a.leg - b.leg);
		const say = (r) => `leg ${f1(r.leg)}: front ${r.turn[0].map(f1).join(' ')}, back ${r.turn[1].map(f1).join(' ')}`, F = rows.flatMap((r) => r.turn[0]), B = rows.flatMap((r) => r.turn[1]);
		console.log(`  ${name.padEnd(11)} ${say(rows[rows.length - 1])} | ${say(rows[0])} | most front ${f1(Math.min(...F))} ${f1(Math.max(...F))}, back ${f1(Math.max(...B))} ${f1(Math.min(...B))}`);
		c.cloth.forEach((a) => M.get('Release')(a));
	}
}
const deg = 180 / Math.PI, f1 = (x) => x.toFixed(0), f2 = (x) => x.toFixed(2);
for (const [title, json, files] of SETS) {
	if (!title.includes(only) || !fs.existsSync(path.join(dir, json))) continue;
	const D = JSON.parse(fs.readFileSync(path.join(dir, json), 'utf8')); if (D[0].limb) { legs(title, D); continue; }
	const meshes = D.map((d) => mesh(files[d.part])), hard = STILL[title] && part(...STILL[title]);
	console.log(`== ${title}`);
	for (const name of ['slide', ...REAL]) {
		const move = MOVES[name], c = figure(G.workspace, D); place(c, move.f(0)); c.cloth.forEach((a) => M.get('Attach')(a));
		const top = { '-1': [0, 0, 0], 1: [0, 0, 0] }, low = { '-1': [0, 0, 0], 1: [0, 0, 0] }, hem = c.cloth.map(() => []), alone = c.cloth.map(() => 0); let n = 0;
		const from = /sprint|walk/.test(name) ? 1 : /jump/.test(name) ? 2 : 0.2;
		for (let t = 0; t <= move.len; t += 1 / 60) {
			place(c, move.f(t)); camera.CFrame = c.torso.CFrame; M.get('Pump')(1 / 60, true); if (t < from) continue; n++;
			const rel = ['Right Leg', 'Left Leg'].map((q) => c.torso.CFrame.ToObjectSpace(c[q].CFrame)), now = c.cloth.map((a, k) => drawn(a, meshes[k]));
			for (const side of [-1, 1]) {
				const map = new Array(W * H); if (hard) layer(map, hard.pts, hard.tris, side); now.forEach((p, k) => layer(map, p, meshes[k].tris, side));
				const over = new Array(W * H); now.forEach((p, k) => { if (M.get('Garments').get(D[k].part).get('Side') === side) roof(over, p, meshes[k].tris, side); });
				let up = 0, down = 0, deep = 0; const cells = [];
				for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
					const z = map[y * W + x]; if (!(z > 0)) continue;
					const l = Math.max(...rel.map((cf) => reach(cf, X0 + x * S, Y0 + y * S, side)));
					const far = Math.round((z + 0.08) / S); // the cell just outside the cloth
					if (l > z + 0.01 && !(over[Math.min(far, H - 1) * W + x] > Y0 + y * S - 0.02)) { cells.push(y * W + x); deep = Math.max(deep, l - z); if (Y0 + y * S > -0.75) up++; else down++; }
				}
				if (process.env.HOLE && process.env.HOLE === `${name} ${side}` && up + down > 20) { const b = M.get('Bodies').get(c), pn = [...b.get('Panels').values()].find((q) => q.get('Data').get('Side') === side), o = cells.map((k) => [X0 + (k % W) * S, Y0 + Math.floor(k / W) * S]), r = (j) => Math.min(...o.map((q) => q[j])).toFixed(2) + '..' + Math.max(...o.map((q) => q[j])).toFixed(2); console.log(t.toFixed(2), 'holes', up, down, 'x', r(0), 'y', r(1), 'deepest', deep.toFixed(2), 'edge', [...pn.get('Edge').values()].map(f2).join(' '), 'out', [...pn.get('Out').values()].map(f2).join(' ')); }
				for (const [q, v] of [[top, up], [low, down]]) { q[side][0] += v; if (v * S * S > q[side][1]) { q[side][1] = v * S * S; q[side][2] = t; } }
			}
			c.cloth.forEach((a, k) => { // the angle of each column from hinge to last bone against the torso, and of the leg under it
				const data = M.get('Garments').get(a.Name), body = M.get('Bodies').get(c), panel = [...body.get('Panels').values()].find((p) => p.get('Piece') === a);
				if (panel.get('Lead')) return;
				const P = panel.get('P'), N = panel.get('N'), s = data.get('Side'), row = [], leg = Math.max(...rel.map((cf) => Math.atan2(-s * cf.y.Z, cf.y.Y) * deg)); let free = true;
				for (let q = 1; q <= panel.get('C'); q++) { const i = (q - 1) * N + 1, u = P.get(i), v = P.get(i + N - 1), g = Math.atan2(s * (v.Z - u.Z), u.Y - v.Y) * deg; row.push(g); if (g < 55 || leg > g - 15) free = false; }
				hem[k].push(row); if (free) alone[k] += 1 / 60;
				if (process.env.TRACE === name) console.log(t.toFixed(2), a.Name, 'legs', rel.map((cf) => f1(Math.atan2(-s * cf.y.Z, cf.y.Y) * deg)).join(' '), 'cloth', row.map(f1).join(' '));
			});
		}
		const say = (q, v) => `${q} ${f2(v[1])} (t ${f2(v[2])}, mean ${(v[0] * S * S / n).toFixed(3)})`;
		console.log(`  ${name.padEnd(11)} HOLES top ${say('F', top[-1])} ${say('B', top[1])} | below ${say('F', low[-1])} ${say('B', low[1])}`);
		console.log('     least/mean/most angle ' + c.cloth.map((a, k) => (hem[k].length ? `${a.Name}: ` + hem[k][0].map((_, q) => { const l = hem[k].map((r) => r[q]).sort((x, y) => x - y); return `${f1(l[0])}/${f1(l.reduce((x, y) => x + y) / l.length)}/${f1(l[l.length - 1])}`; }).join(' ') + ` alone ${f2(alone[k])} s` : '')).filter(Boolean).join(' | '));
		c.cloth.forEach((a) => M.get('Release')(a));
	}
}
