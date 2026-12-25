'use strict';
// Crowd test: start, 30 characters, who gets which level, the time limit, cleaning up. node crowd.js <ClothMotion.js> <sand07_bones.json>
const { figure, place, MOVES, M, camera } = require('./run.js'), R = require('./roblox.js'), { G, V3 } = R;
const signal = () => { const l = []; return { l, Connect: (f) => { l.push(f); return { Disconnect() { l.splice(l.indexOf(f), 1); } }; }, fire: (...a) => l.slice().forEach((f) => f(...a)) }; };
const added = signal(), removed = signal(), render = signal(), tagged = [];
G.game = { GetService: (n) => (n === 'CollectionService' ? { GetInstanceAddedSignal: () => added, GetInstanceRemovedSignal: () => removed, GetTagged: () => tagged } : { PreRender: render }) };
const S = M.get('Stats'), C = M.get('Config'), size = (t) => t.size, say = (ok, what) => { console.log(ok ? 'ok  ' : 'FAIL', what); if (!ok) process.exitCode = 1; };
C.set('Full', 10); C.set('Budget', 1e9);
const people = [];
for (let i = 0; i < 40; i++) { const c = figure(G.workspace); c.n = i; people.push(c); c.cloth.forEach((a) => tagged.push(a)); }
const pose = (t) => people.forEach((c, i) => { const p = MOVES.sprint.f(t + i * 0.13); place(c, { ...p, pos: [(i % 5 - 2) * 3, 3, -10 - i * 3] }); });
camera.CFrame = G.CFrame.new(0, 5, 0);
pose(0); M.get('Start')(); M.get('Start')();
say(render.l.length === 1, 'one loop, also after a second Start'); say(size(M.get('Bodies')) === 40, '40 characters known');
let ops = 0; const dot = V3.prototype.Dot;
const run = (n, dt = 1 / 60) => { for (let i = 0; i < n; i++) { run.t = (run.t || 0) + dt; pose(run.t); render.fire(dt); } };
run(30); say(S.get('Full') === 10 && S.get('Cheap') === 20, `full ${S.get('Full')}, cheap ${S.get('Cheap')} of 40`);
const level = (i) => M.get('Bodies').get(people[i]).get('Level');
say(level(0) === 2 && level(9) === 2 && level(10) === 1 && level(35) === 0, 'the nearest move fully, the next turn, the last rest');
const rest = people[35].cloth[0].bones.F_c1_r1.Transform.ToAxisAngle()[1]; say(rest < 1e-6, 'far away: modelled shape');
C.set('Budget', 0); const late = S.get('Late'); run(20); say(S.get('Late') > late, 'over the time limit: characters wait, no error');
C.set('Budget', 1e9); run(20);
let bad = 0; people.slice(0, 10).forEach((c) => c.cloth.forEach((a) => Object.values(a.bones).forEach((b) => { if (!(b.Transform.p.Magnitude < 1)) bad++; }))); say(bad === 0, 'after waiting: every bone in a sound place');
people[0].cloth.forEach((a) => removed.fire(a)); say(size(M.get('Bodies')) === 39, 'clothes off: character gone from the list');
people[0].cloth.forEach((a) => added.fire(a)); run(2); say(size(M.get('Bodies')) === 40, 'clothes on again');
const hole = people[1].cloth[0], kids = hole.handle.Kids; removed.fire(hole); hole.handle.Kids = []; added.fire(hole); run(20); say(M.get('Bodies').get(people[1]).get('Panels').size === 1, 'bones not here yet: waits'); hole.handle.Kids = kids; run(20); say(M.get('Bodies').get(people[1]).get('Panels').size === 2, 'bones came later: joins');
V3.prototype.Dot = function (b) { ops++; return dot.call(this, b); };
C.set('Full', 1); C.set('Cheap', 0); run(30); ops = 0; run(60); console.log('    dot products for one sprinting character a frame (measure of the work):', Math.round(ops / 60));
M.get('Stop')(); say(size(M.get('Bodies')) === 0 && render.l.length + added.l.length + removed.l.length === 0, 'Stop: nothing left, no connections');
