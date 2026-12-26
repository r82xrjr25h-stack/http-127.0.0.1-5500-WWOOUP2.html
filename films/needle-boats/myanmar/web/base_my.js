// base_my.js — "He Overloaded Two Boats to Lift a Giant Stone", Burmese film with its own voice, cameras and boats
export * from './base6.js'; import './pliny.js'; import { fly, lerp, P, Q, D, C5, S, C, PI, h1, u01 } from './base6.js'; import { addCast } from './act.js'; import { LOOK } from './cast.js'; import { X } from './x.js'; import { T, P as PC, N } from './time.js'; export { T, N, X };
addCast({ pliny: LOOK.pliny });
export const s = (i) => T[i][0], e = (i) => T[i][1], at = (i, u) => Math.round(lerp(T[i][0], T[i][1], u)), pc = (i, j) => Math.round(PC[i][j]); // pc: frame where caption piece j of line i starts
// piecewise straight clock: pl([[new, old], ...], f)
export const pl = (A, f) => { let i = 0; while (i < A.length - 2 && f > A[i + 1][0]) i++; const [a, x] = A[i], [b, y] = A[i + 1]; return x + (f - a) * (y - x) / (b - a); };
// play a movement of the first film on a new clock through a new camera
const rising = (L, k) => { for (let i = 1; i < L.length; i++) if (L[i] <= L[i - 1]) console.error('ORDER', k, L.join(' ')); }; // times must rise, otherwise the picture jumps
export const old = (draw, A, K, hits = [], ex = {}, extra, o = {}) => (rising(A.map(a => a[0]), 'clock'), typeof K !== 'function' && rising(K.map(k => k.f), 'camera'), (f) => { X.c = typeof K === 'function' ? K(f) : fly(K, f, hits, ex); Object.assign(X, o); try { draw(pl(A, f)); extra && extra(f); } finally { for (const k in X) delete X[k]; } });
export const orbit = (c, r, yaw, h, lh = 0, fov = 56, roll = 0) => { const a = yaw * PI / 180; return { p: [c[0] + r * S(a), c[1] + h, c[2] + r * C(a)], l: [c[0], c[1] + lh, c[2]], fov, roll }; };
// camera path given as a function of time
export const flyF = (g, f, ex = {}) => { const c = g(f), q = g(f - 1); return { roll: 0, ...c, prev: { roll: 0, ...q }, ...ex }; };
// a loose flock of egrets that crosses the picture: from a to b in frames [f0, f1]
export const flock = (f, f0, f1, a, b, n = 5, k = 1.3) => { const t = (f - f0) / (f1 - f0); if (t < -.1 || t > 1.1) return; for (let i = 0; i < n; i++) { const r = Math.ceil(i / 2) * (i % 2 ? 1 : -1); C5.bird(f + i * 7, [lerp(a[0], b[0], t) - Math.abs(r) * 1.5 * Math.sign(b[0] - a[0]), lerp(a[1], b[1], t) + r * .8 + .4 * S(f * .07 + i), lerp(a[2], b[2], t) + r * 1.1], { k, fly: 1, id: 'fl' + i }); } };
