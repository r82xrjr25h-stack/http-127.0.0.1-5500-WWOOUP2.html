// ec.js — the ceremony and the cavalry, shared by the shot files p1..p6
import { s, e, at, pc, N, fly, orbit, set as set0, tr, sine, h1, u01, lerp, clamp, p10, K1, BU, buf, VF, A, THREE, camYaw, mix3, S, C, PI, TAU, C5, camera, HIST } from './base10.js'; import { Horses, saddle, WHITE } from './horse3d.js'; import * as E from './ear3d.js'; import { setConf } from './kit.js';
export { E, WHITE, saddle, setConf }; export const X0 = 1200, PY = 2.2, DY = 2.42, KP = [X0, DY, 21.7], GP = [X0 + 1.12, DY, 21.55]; // the king's seat, the master's place
export const H = new Horses(500, [30, 110]), KH = new Horses(2, [2, 2], 1);
export const set = (f, c, l, o = {}) => set0(f, c, l, { shwe: 1, size: 30, dx: 16, ...o });
// ---- people sit on the horse: rows of horses { p, ry, g, ph, k, c, rear, cheer }
export const cav = (f, L, extra = []) => { H.at(f, L, '#c8202e'); BU.crowdR.draw(f, [...L.map((q, i) => { const a = saddle(f, q); return [a.p[0], a.p[1] - .56, a.p[2], q.cheer ? 13 : 12, 1.12, q.ph || 0, 0, q.ry || 0, 0]; }), ...extra]); };
export const ride = (n, f, q, o = {}) => { const a = saddle(f, q); p10(n, f, [a.p[0], a.p[1] - .50, a.p[2]], { mode: 'ride', yaw: q.ry || 0, gal: q.g ?? 0, rx: a.tilt * .5, armL: [-34, 44], armR: [34, 44], ...o }); return a.p; };
// ---- a point on somebody's head after he is drawn: side +1 = his left ear
export const ear = (n, sd, up = -40, out = 104) => { const h = A[n].head; h.updateWorldMatrix(true, false); const v = h.localToWorld(new THREE.Vector3(sd * out, up, 1)); return [v.x, v.y, v.z]; };
export const hand = (n, k) => { const v = A[n].hand[k]; return [v.x, v.y, v.z]; };
// ---- the two rings: ours close to the platform, theirs outside, all looking at the pagoda
const ringL = (n, r0, r1, sd, gap = 3.6) => { const L = []; for (let i = 0; i < n * 3 && L.length < n; i++) { const a = h1(i, sd) * TAU, r = Math.sqrt(lerp(r0 * r0, r1 * r1, h1(i, sd + 1))), x = S(a) * r, z = C(a) * r; if (L.length > 40 && L.slice(-260).some(q => (q[0] - x) ** 2 + (q[2] - z) ** 2 < .50)) continue; if (Math.abs(x) < gap && z > 0 && r < 40 && gap) continue; L.push([x, 0, z, a]); } return L; };
export const BR = ringL(1080, 34, 46, 1, 0), RR = [...Array(150)].map((_, i) => { const a = (i + .5) / 150 * TAU; return [S(a) * (29.2 + .5 * (i % 2)), 0, C(a) * (29.2 + .5 * (i % 2)), a]; }).filter(q => Math.min(Math.abs(q[0]), Math.abs(q[2])) > 3.6);
export const blue = (f, o = {}) => { const k = o.k ?? 1; BU.crowdB.draw(f, BR.map(([x, y, z, a], i) => { const j = o.move ? o.move(x, z, a, i) : null; if (j) return [X0 + j[0], j[1] || 0, j[2], j[3] ?? 0, 1.12, i * 7 % 60, 0, j[4] ?? a + PI]; return [X0 + x * k, 0, z * k, (o.pose ?? 0), 1.12, i * 7 % 60, 0, a + PI]; }).concat(o.more || [])); };
export const red = (f, o = {}) => { if (o.none) return; BU.crowdR.draw(f, RR.map(([x, y, z, a], i) => [X0 + x, 0, z, o.pose ?? 0, 1.12, i * 7 % 60, 0, a])); };
// ---- the place of the ceremony: stool, tray, men in white. o.king / o.guru: options for the two, null = not drawn; o.rings: [his right, his left] earring size 0..1
export const BRH = [...Array(10)].map((_, i) => { const sd = i % 2 ? 1 : -1, j = i >> 1; return [X0 + sd * (3.0 + .85 * j), PY, 20.3 - .5 * j, 0, 1.12, i * 11, 0, -sd * .35]; });
export const cer = (f, o = {}) => { E.stool.at([KP[0], DY, KP[2] - .06]); E.tray.at([X0 - 1.05, DY, 22.35], { k: 1.05 }); BU.crowdP.draw(f, BRH); if (o.king !== null) p10('tab', f, KP, { mode: 'sit', seat: 62, swingLegs: 0, yaw: 0, ex: [[0, 'steady']], armL: [-30, 92], armR: [30, 92], rings: o.rings, ringSw: .6, ...(o.king || {}) }); if (o.guru !== null) p10('guru', f, GP, { yaw: -.75, ex: [[0, 'worry']], ...(o.guru || {}) }); if (o.ye !== null) p10('ye', f, [X0 - 2.05, PY, 20.7], { ex: [[0, 'smug']], yaw: .22, armL: [-46, 70], armR: [30, 66], ...(o.ye || {}) }); };
export const shake = (f, a = 1) => [a * (S(f * 2.1) * .6 + S(f * 3.3 + 1) * .4), a * (S(f * 2.7 + 2) * .6 + S(f * 1.9) * .4)];
