'use strict';
// Dry test of ClothMotion.luau (made into JavaScript by luau2js.py) on a stand-in R6 body with the real bones of Sand 7 and made-up leg movements.
// node run.js <ClothMotion.js> <sand07_bones.json> <out.json>
const path = require('path'), fs = require('fs');
const R = require('./roblox.js');
const { T, V3, CF, turn, G, sub, mul, add } = R;
const M = require(path.resolve(process.argv[2]));
const BONES = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const rad = Math.PI / 180, X = new V3(1, 0, 0), Y = new V3(0, 1, 0), Zed = new V3(0, 0, 1);
const at = (x, y, z) => G.CFrame.new(x, y, z);

// ---- stand-ins
class Inst {
	constructor(cls, name, parent) { this.ClassName = cls; this.Name = name; this.Kids = []; this.At = {}; this.setParent(parent); }
	setParent(p) { this.Parent = p; if (p && p.Kids) p.Kids.push(this); }
	get Position() { return this.CFrame.p; }
	IsA(c) { return this.ClassName === c; }
	GetAttribute(k) { return this.At[k]; }
	FindFirstChild(n, deep) { for (const k of this.Kids) { if (k.Name === n) return k; if (deep) { const f = k.FindFirstChild(n, true); if (f) return f; } } return undefined; }
	IsDescendantOf() { return true; }
}
const HOLD = { 'Right Leg': 0.5, 'Left Leg': -0.5 };
function figure(space, BONES_ = BONES) {
	const c = new Inst('Model', 'Figure', space), part = (n, x, y, z) => { const p = new Inst('Part', n, c); p.Size = new V3(x, y, z); p.CFrame = at(0, 0, 0); c[n] = p; return p; };
	const torso = part('Torso', 2, 2, 1); part('Right Leg', 1, 2, 1); part('Left Leg', 1, 2, 1);
	const root = part('HumanoidRootPart', 2, 2, 1); root.AssemblyLinearVelocity = new V3();
	c.cloth = BONES_.map((d) => {
		const acc = new Inst('Accessory', d.part, c); acc.At = { Part: d.part };
		const h = new Inst('MeshPart', 'Handle', acc); h.seat = at(...d.centre); h.Size = new V3(...d.size); h.on = d.limb || 'Torso'; acc.handle = h;
		const made = {};
		for (const b of d.bones) { const p = b.parent ? made[b.parent] : h; const o = b.parent ? d.bones.find((q) => q.name === b.parent).part : [0, 0, 0]; const k = new Inst('Bone', b.name, p); k.CFrame = at(b.part[0] - o[0], b.part[1] - o[1], b.part[2] - o[2]); k.Transform = at(0, 0, 0); made[b.name] = k; k.home = at(...(b.torso || b.limb)); }
		acc.bones = made; return acc;
	});
	c.torso = torso; c.root = root;
	return c;
}
// pose: { pos, pitch (+ = lean forward), yaw, roll, legs: { R: [forward, out, twist], L } } in degrees
function place(c, p) {
	if (p.real) { // our own animation: places read from the clip
		const at0 = at(...p.pos).times(turn(Y, (p.yaw || 0) * rad));
		c.root.CFrame = at0; c.root.AssemblyLinearVelocity = new V3(...p.vel);
		c.torso.CFrame = at0.times(p.real.torso);
		for (const n of ['Right Leg', 'Left Leg']) c[n].CFrame = c.torso.CFrame.times(p.real[n]);
		for (const a of c.cloth) a.handle.CFrame = c[a.handle.on].CFrame.times(a.handle.seat);
		return;
	}
	c.torso.CFrame = at(...p.pos).times(turn(Y, (p.yaw || 0) * rad)).times(turn(X, -(p.pitch || 0) * rad)).times(turn(Zed, (p.roll || 0) * rad));
	c.root.CFrame = at(p.pos[0], p.root === undefined ? p.pos[1] : p.root, p.pos[2]); c.root.AssemblyLinearVelocity = new V3(...p.vel);
	for (const [k, name] of [['R', 'Right Leg'], ['L', 'Left Leg']]) {
		const [f, o, t] = [...p.legs[k], 0, 0], s = HOLD[name];
		c[name].CFrame = c.torso.CFrame.times(at(s, -1, 0)).times(turn(Zed, (o || 0) * rad * Math.sign(s))).times(turn(X, f * rad)).times(turn(Y, (t || 0) * rad)).times(at(0, -1, 0));
	}
	for (const a of c.cloth) a.handle.CFrame = c[a.handle.on].CFrame.times(a.handle.seat);
}
// ---- the cloth as it would be drawn: points of the mesh moved by the bones, weights as in skirt_07.py
const STEP = 0.375, Y0 = -0.62;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const SAMPLE = [];
for (let y = 0; y <= 12; y++) for (let x = -4; x <= 4; x++) {
	const q = y * 0.125 / STEP, a = clamp(q + 0.5, 0, 4 - 1e-6); let i = Math.floor(a), f = a - i; if (q < 0.5) { f = q * 2; i = 0; }
	const px = x * 0.2425 * (1 - 0.07 * y / 12), g = clamp(px + 0.5, 0, 1), H = [clamp(2 * g - 1, 0, 1), 1 - Math.abs(2 * g - 1), clamp(1 - 2 * g, 0, 1)], w = [];
	const K = [0, 0, 0, 0, 0]; K[i] += 1 - f; K[Math.min(i + 1, 4)] += f;
	if (K[0]) w.push(['hold', K[0]]); for (let c = 0; c < 3; c++) for (let r = 1; r < 5; r++) if (H[c] * K[r]) w.push([`c${c + 1}_r${r}`, H[c] * K[r]]);
	SAMPLE.push({ x: px, y: Y0 - y * 0.125, row: y, col: x, w });
}
const Zrow = [0.5749, 0.6006, 0.6343, 0.6677, 0.701];
function drawn(acc) { // in torso space
	const s = acc.Name === 'DressFront' ? -1 : 1, L = s < 0 ? 'F_' : 'B_', now = {};
	const go = (b, cf) => { const t = cf.times(b.CFrame).times(b.Transform); now[b.Name] = t.times(b.home.Inverse()); b.Kids.forEach((k) => go(k, t)); };
	go(acc.handle.Kids[0], acc.handle.seat);
	return SAMPLE.map((q) => { const u = q.row / 3, i = Math.min(Math.floor(u), 3), z = s * (Zrow[i] + (Zrow[i + 1] - Zrow[i]) * (u - i)); let p = new V3(); for (const [n, w] of q.w) p = add(p, mul(now[L + n].PointToWorldSpace(new V3(q.x, q.y, z)), w)); return p; });
}
const inside = (cf, half, p) => { const q = cf.PointToObjectSpace(p); return Math.min(half.X - Math.abs(q.X), half.Y - Math.abs(q.Y), half.Z - Math.abs(q.Z)); };

// ---- movements
const mix = (a, b, k) => a + (b - a) * k, ease = (k) => { k = clamp(k, 0, 1); return k * k * (3 - 2 * k); };
const STAND = { pos: [0, 3, 0], pitch: 0, vel: [0, 0, 0], legs: { R: [0], L: [0] } };
const cycle = (t, amp, hz, back = 1) => { const s = Math.sin(t * hz * 2 * Math.PI); return { R: [s > 0 ? s * amp : s * amp * back], L: [s < 0 ? -s * amp : -s * amp * back] }; };
const run = (t, sp, amp, hz, lean, back) => ({ pos: [0, 3 + 0.08 * Math.sin(t * hz * 4 * Math.PI), -sp * t], pitch: lean, vel: [0, 0, -sp], legs: cycle(t, amp, hz, back) });
const blend = (a, b, k) => { k = ease(k); const v = (p, q) => [0, 1, 2].map((i) => mix((p || [])[i] || 0, (q || [])[i] || 0, k)); return { pos: v(a.pos, b.pos), pitch: mix(a.pitch || 0, b.pitch || 0, k), yaw: mix(a.yaw || 0, b.yaw || 0, k), roll: mix(a.roll || 0, b.roll || 0, k), vel: v(a.vel, b.vel), root: a.root === undefined && b.root === undefined ? undefined : 3, legs: { R: v(a.legs.R, b.legs.R), L: v(a.legs.L, b.legs.L) } }; };
const hold = (from, to, a, b, c, d) => (t) => (t < a ? from : t < b ? blend(from, to, (t - a) / (b - a)) : t < c ? to : blend(to, from, (t - c) / (d - c)));
const still = (o) => ({ ...STAND, ...o });
const MOVES = {
	stand: { len: 3, f: () => STAND },
	walk: { len: 4, f: (t) => run(t, 14, 32, 1.1, 3, 0.8) },
	sprint: { len: 4, f: (t) => run(t, 32, 62, 1.7, 14, 0.9) },
	stop: { len: 4, stop: 2.12, f: (t) => { const k = clamp((t - 2) / 0.12, 0, 1), a = run(Math.min(t, 2.12), 32, 62, 1.7, 14, 0.9), b = { ...STAND, pos: a.pos }; return k ? blend(a, b, k) : a; } },
	slide: { len: 2.2, f: hold(run(0.1, 32, 62, 1.7, 14, 0.9), still({ pos: [0, 1.4, 0], root: 3, pitch: -42, vel: [0, 0, -36], legs: { R: [45], L: [66] } }), 0.4, 0.55, 1.5, 1.7) },
	highkick: { len: 1.8, f: hold(STAND, still({ pitch: -18, legs: { R: [112], L: [-8] } }), 0.4, 0.5, 0.8, 1.0) },
	sidekick: { len: 1.8, f: hold(STAND, still({ roll: 20, legs: { R: [10, 85], L: [0] } }), 0.4, 0.5, 0.8, 1.0) },
	sweep: { len: 1.8, f: (t) => ({ ...hold(STAND, still({ pos: [0, 1.9, 0], root: 3, pitch: 15, legs: { R: [70, 35, 30], L: [75] } }), 0.3, 0.45, 0.95, 1.15)(t), yaw: 360 * ease((t - 0.4) / 0.5) }) },
	jump: { len: 2, f: (t) => { const u = clamp((t - 0.3) / 0.8, 0, 1), v = u > 0 && u < 1 ? 55 - 110 * u : 0, p = u > 0 && u < 1 ? blend(STAND, still({ legs: { R: [55], L: [-28] } }), Math.min(u * 5, (1 - u) * 5)) : STAND; return { ...p, pos: [0, 3 + 44 * u * (1 - u), 0], vel: [0, v, 0] }; } },
	thrown: { len: 2.4, f: (t) => { const p = hold(STAND, still({ pos: [0, 0.6, 0], root: 3, pitch: -88, vel: [0, 0, 50], legs: { R: [12], L: [25] } }), 0.3, 0.6, 1.6, 1.9)(t); return { ...p, vel: [0, 0, t > 0.3 && t < 1.1 ? 50 : 0] }; } },
	sit: { len: 2, f: hold(STAND, still({ pos: [0, 2, 0], root: 3, legs: { R: [90], L: [90] } }), 0.3, 0.6, 2, 2.1) },
	teleport: { len: 2, f: (t) => (t < 1 ? run(t, 32, 62, 1.7, 14, 0.9) : { ...STAND, pos: [500, 40, 500], yaw: 137 }) },
	turning: { len: 2, f: (t) => ({ ...run(t, 32, 62, 1.7, 14, 0.9), pos: [0, 3, 0], yaw: 180 * clamp((t - 1) / 0.12, 0, 1), vel: t < 1.06 ? [0, 0, -32] : [0, 0, 32] }) },
};
// ---- the same with our own animations, read by clips.py (run.ps1 does it)
const REAL = [];
if (process.env.CLOTH_CLIPS && fs.existsSync(process.env.CLOTH_CLIPS)) {
	const D = JSON.parse(fs.readFileSync(process.env.CLOTH_CLIPS, 'utf8')), cf = (a) => new CF(new V3(a[0], a[1], a[2]), new V3(a[3], a[4], a[5]), new V3(a[6], a[7], a[8]), new V3(a[9], a[10], a[11]));
	for (const c of Object.values(D)) c.frames = c.frames.map((f) => { const torso = cf(f.Torso); return { torso, 'Right Leg': torso.ToObjectSpace(cf(f['Right Leg'])), 'Left Leg': torso.ToObjectSpace(cf(f['Left Leg'])) }; });
	const mixed = (a, b, k) => Object.fromEntries(Object.keys(a).map((n) => [n, a[n].Lerp(b[n], k)]));
	const clip = (n, t) => { const c = D[n], u = (c.loop ? t % c.length : clamp(t, 0, c.length)) / c.length * (c.frames.length - 1), i = Math.min(Math.floor(u), c.frames.length - 2); return mixed(c.frames[i], c.frames[i + 1], u - i); };
	const still0 = { torso: at(0, 0, 0), 'Right Leg': at(0.5, -2, 0), 'Left Leg': at(-0.5, -2, 0) };
	const FADE = 0.1; // between two animations
	// parts: [clip or null, from second, speed forwards, speed upwards at the start]
	const play = (...parts) => (t) => {
		const pose = (i, u) => (parts[i][0] ? clip(parts[i][0], u - parts[i][1]) : still0);
		let i = 0; while (i + 1 < parts.length && t >= parts[i + 1][1]) i++;
		let q = pose(i, t); if (i > 0 && t - parts[i][1] < FADE) q = mixed(pose(i - 1, t), q, ease((t - parts[i][1]) / FADE));
		let z = 0, y = 3, up = 0;
		parts.forEach((p, k) => { const end = k + 1 < parts.length ? parts[k + 1][1] : 1e9, d = clamp(t, p[1], end) - p[1]; z -= p[2] * d; });
		for (const p of parts) if (p[3] && t >= p[1]) { const d = t - p[1], h = p[3] * d - 98.1 * d * d; if (h > 0) { y = 3 + h; up = p[3] - 196.2 * d; } }
		return { real: q, pos: [0, y, z], vel: [0, up, -parts[i][2]] };
	};
	MOVES['our walk'] = { len: 3, f: play(['Walk2', 0, 14]) };
	MOVES['our sprint'] = { len: 3, f: play(['Sprint3', 0, 32]) };
	MOVES['our stop'] = { len: 3.2, f: play(['Sprint3', 0, 32], [null, 2, 0]) };
	MOVES['our sweep'] = { len: 1.7, f: play([null, 0, 0], ['Sweep', 0.4, 0], [null, 1.2, 0]) };
	MOVES['our kick'] = { len: 1.7, f: play([null, 0, 0], ['LaunchKick', 0.4, 0], [null, 1.15, 0]) };
	MOVES['our jump'] = { len: 2.7, f: play(['Sprint3', 0, 32], ['Jump2', 2, 32, 50], ['Fall2', 2.4, 32], [null, 2.51, 0]) };
	REAL.push('our walk', 'our sprint', 'our stop', 'our sweep', 'our kick', 'our jump');
}
const camera = { CFrame: at(0, 3, 0), FieldOfView: 70 };
G.workspace = { CurrentCamera: camera, Raycast: (from) => (process.env.FLOOR === 'none' ? undefined : { Normal: new V3(0, 1, 0), Position: new V3(from.X, +(process.env.FLOOR || 0), from.Z) }) };
G.typeof = (x) => typeof x;

const C = M.get('Config'); C.set('Budget', 1e9);
const results = {}, film = {};
function test(name, fps, { level = 2, hitch = 0 } = {}) {
	const move = MOVES[name], c = figure(G.workspace), dt = 1 / fps;
	C.set('Full', level === 2 ? 10 : 0);
	place(c, move.f(0));
	c.cloth.forEach((a) => { if (M.get('Attach')(a) === undefined) throw new Error('not attached'); });
	const r = { hinge: 0, short: 0, leg: 0, legAt: '', torso: 0, floor: 0, speed: 0, long: 0, wide: 0, wideMin: 9, back: [], front: [], wideAll: [], rest: null, shake: 0 };
	const base = c.cloth.map(drawn), legs = ['Right Leg', 'Left Leg'];
	let last = null, before = null, frames = [];
	for (let i = 0, t = 0; t <= move.len + 1e-9; i++, t += dt) {
		const p = move.f(t); place(c, p); camera.CFrame = c.torso.CFrame;
		M.get('Pump')(dt, true);
		const now = c.cloth.map(drawn), tor = c.torso.CFrame, rel = legs.map((n) => tor.ToObjectSpace(c[n].CFrame));
		const moving = [];
		now.forEach((pts, k) => pts.forEach((q, j) => {
			if (!(Math.abs(q.X) < 50)) throw new Error(`${name} ${fps}: NaN or far away at ${t}`);
			for (const cf of rel) { const d = inside(cf, new V3(0.5, 1, 0.5), q); if (SAMPLE[j].row > 0 && SAMPLE[j].row < 3) r.hinge = Math.max(r.hinge, d); else if (SAMPLE[j].row > 2 && d > r.leg) { r.leg = d; r.legAt = `${k ? 'B' : 'F'} row ${SAMPLE[j].row} col ${SAMPLE[j].col} t ${t.toFixed(2)}`; } }
			if (SAMPLE[j].row > 0) r.torso = Math.max(r.torso, inside(at(0, 0, 0), new V3(1, 1, 0.5), q));
			if (p.pos[1] < 2.5) r.floor = Math.max(r.floor, -tor.PointToWorldSpace(q).Y);
			if (last) { const s = sub(q, last[k][j]).Magnitude / dt; r.speed = Math.max(r.speed, s); if (before) { const a = sub(add(q, before[k][j]), mul(last[k][j], 2)).Magnitude; moving.push(a); } }
			if (SAMPLE[j].row >= 3 && [-2, 0, 2].includes(SAMPLE[j].col)) { const up = pts[j - 27], l = sub(q, up).Magnitude / sub(base[k][j], base[k][j - 27]).Magnitude; r.long = Math.max(r.long, l - 1); r.short = Math.max(r.short, 1 - l); }
			if (SAMPLE[j].col > -4) { const w = sub(q, pts[j - 1]).Magnitude / sub(base[k][j], base[k][j - 1]).Magnitude; r.wide = Math.max(r.wide, w); r.wideAll.push(w); r.wideMin = Math.min(r.wideMin, w); }
		}));
		const hem = now.map((pts, k) => [-1, 0, 1].map((s) => { const a = pts[4 + s * 2], b = pts[12 * 9 + 4 + s * 2]; return Math.atan2((k ? 1 : -1) * (b.Z - a.Z), a.Y - b.Y) / rad - 4.8; }));
		if (t > 0.8) { r.front.push(...hem[0]); r.back.push(...hem[1]); }
		if (move.stop && t >= move.stop) { const off = Math.max(...now.map((pts, k) => Math.max(...pts.map((q, j) => sub(q, base[k][j]).Magnitude)))); if (off > 0.06) r.rest = null; else if (r.rest === null) r.rest = +(t - move.stop).toFixed(2); }
		if (name === 'stand' || (name === 'highkick' && t > 0.68 && t < 0.79) || (name === 'sit' && t > 1.4 && t < 1.95)) r.shake = Math.max(r.shake, ...moving, 0);
		if (fps === 60 || level === 1) frames.push({ t, legs: rel.map((q) => [q.p, q.x, q.y, q.z].map((v) => [v.X, v.Y, v.Z])), pts: now.map((a) => a.map((q) => [q.X, q.Y, q.Z].map((v) => +v.toFixed(4)))) });
		before = last; last = now;
	}
	if (M.get('Stats').get('Broken') > 0) throw new Error(`${name} ${fps}: cloth broke`);
	const span = (a) => (a.length ? `${Math.min(...a).toFixed(0)}..${Math.max(...a).toFixed(0)}` : '-');
	const key = `${name} ${fps}${level === 1 ? ' cheap' : ''}`;
	results[key] = { hinge: +r.hinge.toFixed(3), short: +(r.short * 100).toFixed(1), leg: +r.leg.toFixed(3), at: r.legAt, torso: +r.torso.toFixed(3), floor: +r.floor.toFixed(3), speed: +r.speed.toFixed(0), long: +(r.long * 100).toFixed(1), wide: +r.wide.toFixed(2), narrow: +r.wideMin.toFixed(2), wide95: +r.wideAll.sort((a, b) => a - b)[Math.floor(r.wideAll.length * 0.95)].toFixed(2), shake: +r.shake.toFixed(4), front: span(r.front), back: span(r.back), rest: move.stop ? r.rest : undefined };
	if (frames.length) film[key] = frames;
	c.cloth.forEach((a) => M.get('Release')(a));
	return results[key];
}
if (require.main === module) {
for (const name of Object.keys(MOVES).filter((n) => !REAL.includes(n))) for (const fps of [144, 60, 30, 10]) test(name, fps);
for (const name of ['walk', 'sprint', 'slide', 'highkick', 'jump']) test(name, 60, { level: 1 });
const cols = ['leg', 'hinge', 'torso', 'floor', 'speed', 'long', 'short', 'wide', 'wide95', 'narrow', 'shake', 'front', 'back', 'rest', 'at'];
console.log('move'.padEnd(17) + cols.map((k) => k.padStart(k === 'front' || k === 'back' ? 10 : 7)).join(''));
for (const [k, v] of Object.entries(results)) console.log(k.padEnd(17) + cols.map((q) => (q === 'at' ? '  ' + v[q] : String(v[q] === undefined ? '' : v[q]).padStart(q === 'front' || q === 'back' ? 10 : 7))).join(''));
fs.writeFileSync(process.argv[4], JSON.stringify({ results, film }));
}
module.exports = { figure, place, MOVES, M, camera, hold, still, STAND, REAL };
