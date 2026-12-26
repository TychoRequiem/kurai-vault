'use strict';
// How high the moving cloth goes, front and back apart. For every garment and movement, in the space of the torso (studs, seconds, degrees):
//   up    highest point of the hem above the hinge | chest: the highest of the whole panel (0 = middle of the torso, 1 = shoulders) | long: seconds that the hem stands above the hinge
//   past  most that a column (hinge to hem) stands higher than the raised leg nearest to it | short: smallest distance hinge to hem against rest (cloth that bunches up) | jump: most that a point changes its step from one frame to the next
// CLOTH_CLIPS=clips.json node lift.js <ClothMotion.js> <sand07_bones.json> <models folder> <titles with a comma between, or all> [out.json]
// Settings: MOVES=sweep,our sweep | FPS=60 | FLOOR=0 (0 = under the feet, none = no floor) | TRACE=movement
const { figure, place, MOVES, M, camera, REAL } = require('./run.js'), R = require('./roblox.js'), { G, V3 } = R, fs = require('fs'), path = require('path');
const { SETS, mesh, drawn } = require('./garments.js');
const env = process.env, dir = process.argv[4], only = process.argv[5] || 'all', C = M.get('Config'), deg = 180 / Math.PI, f2 = (x) => x.toFixed(2), f0 = (x) => x.toFixed(0), DT = 1 / (+env.FPS || 60);
C.set('Budget', 1e9); C.set('Full', 10);
const names = (env.MOVES || ['stand', 'walk', 'sprint', 'stop', 'jump', 'slide', 'slideout', 'highkick', 'sweep', 'sit', 'thrown', ...REAL].join(',')).split(',');
const result = {};
for (const [title, json, files] of SETS) {
	if (only !== 'all' && !only.split(',').includes(title)) continue;
	const D = JSON.parse(fs.readFileSync(path.join(dir, json), 'utf8')); if (D[0].limb) continue; // trouser legs hang on the leg
	const meshes = D.map((d) => mesh(files[d.part])), out = (result[title] = {});
	for (const name of names) {
		const move = MOVES[name], c = figure(G.workspace, D); place(c, move.f(0)); c.cloth.forEach((a) => M.get('Attach')(a));
		const base = c.cloth.map((a, k) => drawn(a, meshes[k])), hinge = c.cloth.map((a) => Math.max(...Object.entries(a.bones).filter(([n]) => n.endsWith('_r1')).map(([, b]) => b.home.p.Y)));
		const hem = base.map((p) => { const y = p.map((q) => q.Y), lo = Math.min(...y), hi = Math.max(...y); return p.map((q, j) => (q.Y < lo + 0.25 * (hi - lo) ? j : -1)).filter((j) => j >= 0); });
		const side = c.cloth.map((a) => (M.get('Garments').get(a.Name).get('Side') < 0 ? 'F' : 'B')), fresh = () => ({ up: -9, at: 0, chest: -9, long: 0, past: -99, short: 9, jump: 0 });
		const r = { F: fresh(), B: fresh(), P: [] }; let was = null, step = null;
		for (let t = 0; t <= move.len; t += DT) {
			place(c, move.f(t)); camera.CFrame = c.torso.CFrame; M.get('Pump')(DT, true);
			const rel = ['Right Leg', 'Left Leg'].map((n) => c.torso.CFrame.ToObjectSpace(c[n].CFrame)), now = c.cloth.map((a, k) => drawn(a, meshes[k])), top = { F: -9, B: -9 };
			now.forEach((p, k) => { const s = side[k]; hem[k].forEach((j) => (top[s] = Math.max(top[s], p[j].Y - hinge[k]))); p.forEach((q) => (r[s].chest = Math.max(r[s].chest, q.Y))); });
			for (const s of ['F', 'B']) { if (top[s] > r[s].up) { r[s].up = top[s]; r[s].at = t; } if (top[s] > 0) r[s].long += DT; }
			const b = M.get('Bodies').get(c), frame = [], say = [], who = [];
			for (const q of b.get('Panels').values()) {
				if (q.get('Lead')) continue;
				const P = q.get('P'), Q = q.get('Rest'), N = q.get('N'), s = q.get('Side'), k = s < 0 ? 'F' : 'B', line = [];
				for (let n = 0; n < q.get('C'); n++) {
					const u = P.get(n * N + 1), v = P.get(n * N + N), x = Q.get(n * N + 1).X, far = sub(v, u).Magnitude / sub(Q.get(n * N + N), Q.get(n * N + 1)).Magnitude;
					const leg = Math.max(0, ...rel.map((cf, j) => (Math.abs(x - (j ? -0.5 : 0.5)) < 0.75 ? Math.atan2(-s * cf.y.Z, cf.y.Y) * deg : 0)));
					let a = Math.atan2(s * (v.Z - u.Z), u.Y - v.Y) * deg; if (a < -90) a += 360;
					r[k].past = Math.max(r[k].past, a - leg); r[k].short = Math.min(r[k].short, far);
					for (let i = n * N + 1; i <= n * N + N; i++) { frame.push(P.get(i)); who.push(k); if (i > n * N + 1) line.push(f0(Math.atan2(s * (P.get(i).Z - P.get(i - 1).Z), P.get(i - 1).Y - P.get(i).Y) * deg)); }
					line.push('/');
				}
				say.push(k + ' ' + line.join(' '));
			}
			const next = was && frame.map((v, i) => sub(v, was[i]));
			if (step) next.forEach((d, i) => (r[who[i]].jump = Math.max(r[who[i]].jump, sub(d, step[i]).Magnitude)));
			step = next; was = frame; if (process.argv[6]) r.P.push(frame.map((v) => [v.X, v.Y, v.Z].map((x) => +x.toFixed(4))));
			if (env.TRACE === name && Math.round(t / DT) % 2 === 0) { const d = c.torso.CFrame.VectorToObjectSpace(new V3(0, -1, 0)); console.log(t.toFixed(2), 'down', f2(d.X), f2(d.Y), f2(d.Z), 'legs', rel.map((cf) => f0(Math.atan2(cf.y.Z, cf.y.Y) * deg)).join(' '), 'up', f2(top.F), f2(top.B), '|', say.join(' | ')); }
		}
		out[name] = r; c.cloth.forEach((a) => M.get('Release')(a));
		const tell = (s) => (r[s].up > -9 ? `${s} up ${f2(r[s].up).padStart(5)} (t ${f2(r[s].at)}) chest ${f2(r[s].chest).padStart(5)} long ${f2(r[s].long)} past ${f0(r[s].past).padStart(3)} short ${f2(r[s].short)} jump ${f2(r[s].jump)}` : '');
		if (!env.QUIET) console.log(`${title.padEnd(8)} ${name.padEnd(10)} ${[tell('F'), tell('B')].filter(Boolean).join(' | ')}`);
	}
}
function sub(a, b) { return R.sub(a, b); }
if (process.argv[6]) fs.writeFileSync(process.argv[6], JSON.stringify(result));
