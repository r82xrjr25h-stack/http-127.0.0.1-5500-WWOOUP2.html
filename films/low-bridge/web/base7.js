// base6.js — shared by all shot files of "He Sank the Greatest Ship to Save the Rest"
import { THREE, applyLight, setCam, camera, clamp, lerp, ramp, bump, sunBehind, scene } from './engine.js'; import { lips, keyv, jelly } from './char2d.js'; import { LOOK } from './cast.js'; import { addCast, P } from './act.js'; import { WORDS } from './words.js';
import * as C5 from './cast5.js'; import * as C7 from './cast7.js'; import * as D from './ditch.js'; import * as O from './ostia.js';
export { THREE, C5, C7, D, O, P, WORDS, clamp, lerp, ramp, bump, camera, scene, keyv, jelly };
export const w = (i) => Math.round(WORDS[i].s * 30), we = (i) => Math.round(WORDS[i].e * 30), lp = (f, a, b) => lips(f, WORDS, a, b), PI = Math.PI, TAU = PI * 2, S = Math.sin, C = Math.cos;
addCast(Object.fromEntries(C7.CAST7.map(k => [k, LOOK[k]])));
// ---- camera: one flowing line. key { f, p, l, fov, roll, i, o }: i / o = speed when arriving / leaving as a multiple of the mean speed of that move (nothing = fly through; i: 0 = settle; i: 1.6 = dead stop)
const flat = (k) => [...k.p, ...k.l, k.fov || 60, k.roll || 0];
const fly0 = (K, f) => { if (f <= K[0].f) return flat(K[0]); const n = K.length - 1; if (f >= K[n].f) return flat(K[n]); let j = 0; while (f > K[j + 1].f) j++; const a = K[j], b = K[j + 1], A = flat(a), B = flat(b), h = b.f - a.f, t = (f - a.f) / h, t2 = t * t, t3 = t2 * t; const tan = (k, q) => { if (k <= 0 || k >= n) return 0; return (flat(K[k + 1])[q] - flat(K[k - 1])[q]) / (K[k + 1].f - K[k - 1].f) * .9; };
  return A.map((v, q) => { const ch = (B[q] - v) / h, m0 = a.o != null ? ch * a.o : tan(j, q), m1 = b.i != null ? ch * b.i : tan(j + 1, q); return (2 * t3 - 3 * t2 + 1) * v + (t3 - 2 * t2 + t) * h * m0 + (3 * t2 - 2 * t3) * B[q] + (t3 - t2) * h * m1; }); };
const shk = (f, hits) => { const o = [0, 0]; for (const [f0, a, n = 3] of hits) { const t = f - f0; if (t < 0 || t > n + 5) continue; const k = a * (t < n ? 1 : Math.exp(-(t - n + 1) * .8)); o[0] += k * ([1, -.8, .55, -.4, .3, -.2, .1][t | 0] || 0); o[1] += k * ([-1, .9, -.6, .5, -.3, .2, -.1][t | 0] || 0); } return o; };
export const fly = (K, f, hits = [], ex = {}) => { const at = (q) => { const c = fly0(K, q), s = shk(q, hits), d = [Math.cos(q * .037) * .012, S(q * .051) * .010]; return { p: [c[0] + s[0] * .5 + d[0], c[1] + s[1] * .5 + d[1], c[2]], l: [c[3] + s[0], c[4] + s[1], c[5]], fov: c[6], roll: c[7] }; }; const c = at(f), s0 = shk(f, hits), c1 = at(f - 1), s1 = shk(f - 1, hits), b = [0, 1].map(i => (s0[i] - s1[i]) * .75); c1.p = [c1.p[0] + b[0] * .5, c1.p[1] + b[1] * .5, c1.p[2]]; c1.l = [c1.l[0] + b[0], c1.l[1] + b[1], c1.l[2]]; return { ...c, prev: c1, ...ex }; };
export const shoot = (f, c, light, o = {}) => { setCam({ dof: .3, ...c }); sunBehind(light, c, o.dx ?? -14); applyLight(light, o.at || [c.p[0] * .4 + c.l[0] * .6, 0, lerp(c.p[2], c.l[2], .5)], o.size || 24); return c; };
export const tr = (T, f, e) => keyv(T, f, e), lin = (t) => t, inn = (t) => t * t, out = (t) => 1 - (1 - t) * (1 - t), sine = (t) => t * t * (3 - 2 * t), h1 = (i, s = 0) => { const v = S(i * 127.1 + s * 311.7 + 1.3) * 43758.5453; return v - Math.floor(v); }, u01 = (f, a, b) => clamp((f - a) / (b - a));
// the buffalo: k 1.55 on this film's scale, y = where its feet stand
export const buf = (f, o = {}) => { const { x = 0, y = 0, z = 0, ...r } = o; return C5.buffalo(f, [x, y, z], { yaw: 0, k: 1.5, ...r }); };
export const sleepy = (f) => ({ bliss: 1, chew: 0, atUs: 0 });
// a lob: rock from a to b in frames [f0, f1], height h; returns [x, y, z, ry, rx, rz] or null
export const lob = (f, f0, f1, a, b, h = 2, sp = 1) => { const t = (f - f0) / (f1 - f0); if (t < 0 || t >= 1) return null; return [lerp(a[0], b[0], t), lerp(a[1], b[1], t) + h * 4 * t * (1 - t), lerp(a[2], b[2], t), t * 5 * sp, t * 7 * sp, t * 3 * sp]; };
// crowd laughter: loose, everyone at another beat; spread into P options
export const haha = (f, T, o = {}) => { const q = f + T, b = Math.abs(S(q * .46)); return { hop: 8 * b, lean: .09 * S(q * .23), sq: 1 + .035 * (b - .5), armL: [lerp(-44, -34, b), lerp(66, 46, b)], armR: [lerp(44, 36, b), lerp(66, 48, b)], ...o }; };
export const point = (f, T, s, dx = 104, dy = -20) => { const q = f + T; const a = [s * (dx + 7 * S(q * .5)), dy + 8 * S(q * .43)]; return s > 0 ? { armR: a, handR: 'point' } : { armL: a, handL: 'point' }; };

import { V } from './act.js';
export const bob = (f, i) => .035 * S(f * .13 + i * 2.1);
// villagers. L = [[name, x, z, laughs?, yaw?]] ; ex by default laugh; T = own time shift
export const folk = (f, L, o = {}) => L.forEach(([n, x, z, T = 0, yaw = 0, q = {}], i) => P(n, f, [x, (q.y ?? o.y ?? O.QY), z], { ex: [[0, q.ex || o.ex || 'laugh']], yaw, ...haha(f, T || i * 7.3), ...(o.pose ? o.pose(f, T || i * 7.3, n) : {}), ...q.p }));
export const drops = (f, f0, p, n = 5) => { for (let i = 0; i < n; i++) D.splash(f, f0 + i * 2, [p[0] + (h1(i, f0) - .5) * 1.2, p[1], p[2] + (h1(i, f0 + 5) - .5) * 1.2], .35 + .3 * h1(i, 3), { seed: i }); };
export { V };

// laughing until the tears fly; everyone at another beat
export const cry = (f, T = 0) => ({ eye: 'happy', brow: [-14, -14, 12], mouth: 'jaw', jaw: .42, cheek: 1, fx: { tears: f + T } });
export const jets = (f, L) => { for (const [x, y, z, s, T] of L) for (let i = 0; i < 2; i++) { const u = ((f + T + i * 5) % 11) / 11; D.foamAt([[x + s * (.3 + 1.0 * u), y + .5 * u - 1.3 * u * u, z + .2, .085 * (1 - .5 * u)]]); } };
// round the ship: foam where hull meets water. y = deck height
export const hullFoam = (f, n = 46, k = 1, big = 0) => { const L = []; for (let i = 0; i < n; i++) { const a = i / n * TAU, x = C(a), z = S(a), px = 6.1 * Math.sign(x) * Math.abs(x) ** .45, pz = 17.2 * Math.sign(z) * Math.abs(z) ** .8; L.push([px * (1 + .02 * S(f * .3 + i)), O.waveY(px, pz, f, .5, big) + .06, pz, k * (.26 + .12 * S(f * .35 + i * 2.4)), i + f * .06]); } D.foamAt(L); };
export const ring = (f, x, z, r, n = 14, s = .16) => D.foamAt([...Array(n)].map((_, i) => { const a = i / n * TAU; return [x + C(a) * r * (1 + .06 * S(f * .2 + i)), O.WY + .05, z + S(a) * r * (1 + .06 * S(f * .2 + i * 2)), s * (1 + .3 * S(f * .3 + i * 2)), i + f * .05]; }));
