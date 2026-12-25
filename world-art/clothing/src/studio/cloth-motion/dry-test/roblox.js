'use strict';
// The few Roblox and Luau things that ClothMotion.luau uses, for the dry test. nil = undefined, tables = Map.
class T extends Map {
	static of(list) { const t = new T(); for (const [k, v] of list) if (v !== undefined) t.set(k, v); return t; }
}
class Multi extends Array { static get [Symbol.species]() { return Array; } }
const mk = (...v) => { const m = new Multi(); for (const x of v) m.push(x); return m; };
const one = (r) => (r instanceof Multi ? r[0] : r);
const many = (r) => (r instanceof Multi ? Array.from(r) : r === undefined ? [undefined] : [r]);
const tr = (x) => x !== undefined && x !== null && x !== false;
const num = (x, what) => { if (typeof x !== 'number') throw new Error(`${what} on ${x === undefined ? 'nil' : typeof x}`); return x; };

class V3 {
	constructor(x, y, z) { this.X = x || 0; this.Y = y || 0; this.Z = z || 0; }
	get Magnitude() { return Math.hypot(this.X, this.Y, this.Z); }
	get Unit() { const m = this.Magnitude; return new V3(this.X / m, this.Y / m, this.Z / m); }
	Dot(b) { return this.X * b.X + this.Y * b.Y + this.Z * b.Z; }
	Cross(b) { return new V3(this.Y * b.Z - this.Z * b.Y, this.Z * b.X - this.X * b.Z, this.X * b.Y - this.Y * b.X); }
	Lerp(b, k) { return new V3(this.X + (b.X - this.X) * k, this.Y + (b.Y - this.Y) * k, this.Z + (b.Z - this.Z) * k); }
}
// rotation as three column vectors
class CF {
	constructor(p, x, y, z) { this.p = p; this.x = x; this.y = y; this.z = z; }
	get Position() { return this.p; }
	get Rotation() { return new CF(new V3(), this.x, this.y, this.z); }
	get RightVector() { return this.x; }
	get UpVector() { return this.y; }
	get LookVector() { return neg(this.z); }
	VectorToWorldSpace(v) { return add(add(mul(this.x, v.X), mul(this.y, v.Y)), mul(this.z, v.Z)); }
	VectorToObjectSpace(v) { return new V3(v.Dot(this.x), v.Dot(this.y), v.Dot(this.z)); }
	PointToWorldSpace(v) { return add(this.VectorToWorldSpace(v), this.p); }
	PointToObjectSpace(v) { return this.VectorToObjectSpace(sub(v, this.p)); }
	times(b) { return new CF(this.PointToWorldSpace(b.p), this.VectorToWorldSpace(b.x), this.VectorToWorldSpace(b.y), this.VectorToWorldSpace(b.z)); }
	Inverse() { const x = new V3(this.x.X, this.y.X, this.z.X), y = new V3(this.x.Y, this.y.Y, this.z.Y), z = new V3(this.x.Z, this.y.Z, this.z.Z), r = new CF(new V3(), x, y, z); return new CF(neg(r.VectorToWorldSpace(this.p)), x, y, z); }
	ToObjectSpace(b) { return this.Inverse().times(b); }
	ToAxisAngle() {
		const c = Math.max(-1, Math.min(1, (this.x.X + this.y.Y + this.z.Z - 1) / 2)), a = Math.acos(c), v = new V3(this.y.Z - this.z.Y, this.z.X - this.x.Z, this.x.Y - this.y.X), m = v.Magnitude;
		return m < 1e-9 ? mk(new V3(1, 0, 0), 0) : mk(div(v, m), a);
	}
	Lerp(b, k) { const r = this.ToObjectSpace(b), [ax, an] = r.ToAxisAngle(); const t = turn(ax, an * k); const q = this.times(t); return new CF(this.p.Lerp(b.p, k), q.x, q.y, q.z); }
}
function turn(axis, a) {
	const c = Math.cos(a), s = Math.sin(a), t = (v) => add(add(mul(v, c), mul(axis.Cross(v), s)), mul(axis, axis.Dot(v) * (1 - c)));
	return new CF(new V3(), t(new V3(1, 0, 0)), t(new V3(0, 1, 0)), t(new V3(0, 0, 1)));
}
const both = (f, w) => (a, b) => (typeof a === 'number' && typeof b === 'number' ? f(a, b) : a instanceof V3 && b instanceof V3 ? new V3(f(a.X, b.X), f(a.Y, b.Y), f(a.Z, b.Z)) : num(undefined, w));
const add = both((a, b) => a + b, 'add'), sub = both((a, b) => a - b, 'sub'), mm = both((a, b) => a * b, 'mul'), dd = both((a, b) => a / b, 'div');
const mul = (a, b) => (a instanceof CF ? (b instanceof CF ? a.times(b) : a.PointToWorldSpace(b)) : typeof a === 'number' && b instanceof V3 ? mul(b, a) : a instanceof V3 && typeof b === 'number' ? new V3(a.X * b, a.Y * b, a.Z * b) : mm(a, b));
const div = (a, b) => (a instanceof V3 && typeof b === 'number' ? new V3(a.X / b, a.Y / b, a.Z / b) : dd(a, b));
const neg = (a) => (a instanceof V3 ? new V3(-a.X, -a.Y, -a.Z) : -num(a, 'minus'));
const idiv = (a, b) => Math.floor(num(a, 'idiv') / num(b, 'idiv')), mod = (a, b) => num(a, 'mod') - Math.floor(a / b) * num(b, 'mod'), pow = (a, b) => num(a, 'pow') ** num(b, 'pow');
const cat = (a, b) => { if (a === undefined || b === undefined) throw new Error('cat on nil'); return `${a}${b}`; };
const lt = (a, b) => { if (typeof a !== typeof b || a === undefined) throw new Error(`compare ${a} < ${b}`); return a < b; }, le = (a, b) => !lt(b, a);
const eq = (a, b) => a === b || (a === undefined && b === null);
const len = (t) => { if (t instanceof T) { let n = 0; while (t.has(n + 1)) n++; return n; } return t.length; };
const and = (a, f) => (tr(a) ? f() : a), or = (a, f) => (tr(a) ? a : f());
const idx = (o, k) => { if (o === undefined || o === null || typeof o === 'number') throw new Error(`index nil with '${String(k)}'`); return o instanceof T ? o.get(k) : o[k]; };
const set = (o, k, v) => { if (o === undefined) throw new Error(`set nil.${String(k)}`); if (o instanceof T) { if (k === undefined || Number.isNaN(k)) throw new Error('nil key'); if (v === undefined) o.delete(k); else o.set(k, v); } else o[k] = v; };
const meth = (o, n, ...a) => { const f = idx(o, n); if (typeof f !== 'function') throw new Error(`no method ${n}`); return o instanceof T ? f(o, ...a) : o[n](...a); };
function* iter(t) {
	if (Array.isArray(t)) { for (let i = 0; i < t.length; i++) yield [i + 1, t[i]]; return; }
	const n = len(t); for (let i = 1; i <= n; i++) if (t.has(i)) yield [i, t.get(i)];
	for (const [k, v] of Array.from(t)) if (!(Number.isInteger(k) && k >= 1 && k <= n) && t.has(k)) yield [k, v];
}
const G = {
	Vector3: { new: (x, y, z) => new V3(x, y, z), zero: new V3() },
	CFrame: {
		new: (x, y, z) => new CF(x instanceof V3 ? x : new V3(x, y, z), new V3(1, 0, 0), new V3(0, 1, 0), new V3(0, 0, 1)),
		Angles: (x, y, z) => turn(new V3(1, 0, 0), x).times(turn(new V3(0, 1, 0), y)).times(turn(new V3(0, 0, 1), z)),
		fromMatrix: (p, x, y, z) => new CF(p, x, y, z || x.Cross(y).Unit),
	},
	math: { ...Object.fromEntries(['abs', 'min', 'max', 'sin', 'cos', 'exp', 'sqrt', 'ceil', 'floor', 'atan2'].map((n) => [n, Math[n]])), huge: Infinity, pi: Math.PI, rad: (x) => (x * Math.PI) / 180, deg: (x) => (x * 180) / Math.PI },
	table: {
		insert: (t, v) => t.set(len(t) + 1, v),
		remove: (t, i) => { const n = len(t); if (i === undefined) i = n; const v = t.get(i); for (let k = i; k < n; k++) t.set(k, t.get(k + 1)); t.delete(n); return v; },
		find: (t, v) => { const n = len(t); for (let i = 1; i <= n; i++) if (t.get(i) === v) return i; return undefined; },
		clear: (t) => t.clear(),
		sort: (t, f) => { const a = []; const n = len(t); for (let i = 1; i <= n; i++) a.push(t.get(i)); a.sort((p, q) => (tr(f(p, q)) ? -1 : tr(f(q, p)) ? 1 : 0)); a.forEach((v, i) => t.set(i + 1, v)); },
	},
	string: { format: (f, ...a) => { let i = 0; return f.replace(/%d/g, () => a[i++]); } },
	os: { clock: () => performance.now() / 1000 },
	pcall: (f, ...a) => { try { return mk(true, ...many(f(...a))); } catch (e) { return mk(false, String(e)); } },
	next: (t) => { for (const [k, v] of t) return mk(k, v); return undefined; },
	RaycastParams: { new: () => ({}) },
	debug: { profilebegin() {}, profileend() {} },
};
G.CFrame.identity = G.CFrame.new(0, 0, 0);
module.exports = { T, Multi, G, one, many, idx, set, meth, iter, tr, add, sub, mul, div, idiv, mod, pow, cat, lt, le, eq, neg, len, and, or, V3, CF, turn };
