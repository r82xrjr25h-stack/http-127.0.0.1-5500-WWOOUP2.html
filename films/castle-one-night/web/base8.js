// base8.js — shared by all shot files of "He Built a Low Bridge to Lift a River"
import { THREE, applyLight, setCam, camera, clamp, lerp, ramp, bump, sunBehind, scene } from './engine.js'; import { lips, keyv, jelly } from './char2d.js'; import { LOOK } from './cast.js'; import { addCast, P } from './act.js'; import { WORDS } from './words.js';
import * as C5 from './cast5.js'; import * as C8 from './cast8.js'; import * as VL from './valley.js'; import * as B from './stonebridge.js'; import * as Vi from './village.js'; import { jet, burst, mist } from './stonebridge.js';
export { THREE, C5, C8, VL, B, Vi, jet, burst, mist, P, WORDS, clamp, lerp, ramp, bump, camera, scene, keyv, jelly };
export const w = (i) => Math.round(WORDS[i].s * 30), we = (i) => Math.round(WORDS[i].e * 30), lp = (f, a, b) => lips(f, WORDS, a, b), PI = Math.PI, TAU = PI * 2, S = Math.sin, C = Math.cos;
addCast(Object.fromEntries(C8.CAST8.map(k => [k, LOOK[k]])));
// ---- camera: one flowing line. key { f, p, l, fov, roll, i, o }: i / o = speed when arriving / leaving as a multiple of the mean speed of that move (nothing = fly through; i: 0 = settle; i: 1.6 = dead stop)
const flat = (k) => [...k.p, ...k.l, k.fov || 60, k.roll || 0];
const fly0 = (K, f) => { if (f <= K[0].f) return flat(K[0]); const n = K.length - 1; if (f >= K[n].f) return flat(K[n]); let j = 0; while (f > K[j + 1].f) j++; const a = K[j], b = K[j + 1], A = flat(a), B = flat(b), h = b.f - a.f, t = (f - a.f) / h, t2 = t * t, t3 = t2 * t; const tan = (k, q) => { if (k <= 0 || k >= n) return 0; return (flat(K[k + 1])[q] - flat(K[k - 1])[q]) / (K[k + 1].f - K[k - 1].f) * .9; };
  return A.map((v, q) => { const ch = (B[q] - v) / h, m0 = a.o != null ? ch * a.o : tan(j, q), m1 = b.i != null ? ch * b.i : tan(j + 1, q); return (2 * t3 - 3 * t2 + 1) * v + (t3 - 2 * t2 + t) * h * m0 + (3 * t2 - 2 * t3) * B[q] + (t3 - t2) * h * m1; }); };
const shk = (f, hits) => { const o = [0, 0]; for (const [f0, a, n = 3] of hits) { const t = f - f0; if (t < 0 || t > n + 5) continue; const k = a * (t < n ? 1 : Math.exp(-(t - n + 1) * .8)); o[0] += k * ([1, -.8, .55, -.4, .3, -.2, .1][t | 0] || 0); o[1] += k * ([-1, .9, -.6, .5, -.3, .2, -.1][t | 0] || 0); } return o; };
export const fly = (K, f, hits = [], ex = {}) => { const at = (q) => { const c = fly0(K, q), s = shk(q, hits), d = [Math.cos(q * .037) * .012, S(q * .051) * .010]; return { p: [c[0] + s[0] * .5 + d[0], c[1] + s[1] * .5 + d[1], c[2]], l: [c[3] + s[0], c[4] + s[1], c[5]], fov: c[6], roll: c[7] }; }; const c = at(f), s0 = shk(f, hits), c1 = at(f - 1), s1 = shk(f - 1, hits), b = [0, 1].map(i => (s0[i] - s1[i]) * .75); c1.p = [c1.p[0] + b[0] * .5, c1.p[1] + b[1] * .5, c1.p[2]]; c1.l = [c1.l[0] + b[0], c1.l[1] + b[1], c1.l[2]]; return { ...c, prev: c1, ...ex }; };
export const shoot = (f, c, light, o = {}) => { setCam({ dof: .3, ...c }); sunBehind(light, c, o.dx ?? -14); applyLight(light, o.at || [c.p[0] * .4 + c.l[0] * .6, 0, lerp(c.p[2], c.l[2], .5)], o.size || 24); VL.look(light, f); return c; };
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
export const folk = (f, L, o = {}) => L.forEach(([n, x, z, T = 0, yaw = 0, q = {}], i) => P(n, f, [x, (q.y ?? o.y ?? 0), z], { ex: [[0, q.ex || o.ex || 'laugh']], yaw, ...haha(f, T || i * 7.3), ...(o.pose ? o.pose(f, T || i * 7.3, n) : {}), ...q.p }));
export { V };

// laughing until the tears fly; everyone at another beat
export const cry = (f, T = 0) => ({ eye: 'happy', brow: [-14, -14, 12], mouth: 'jaw', jaw: .42, cheek: 1, fx: { tears: f + T } });
import * as Q from './props8.js'; export { Q };
export const Hy = VL.H, ON = .93, LIP = 6.03; // ON = top of the pipes on the deck, LIP = ground at the edge of the plateau
// start of every shot: state of bridge and fields, then camera + light. o.br = bridge state, o.fd = [field state, wet radius, level], o.my = height of the water that mirrors
export const set = (f, c, light, o = {}) => { B.state(o.br || {}, f); Vi.fields(...(o.fd || [0, 0])); VL.MIR.y.value = o.my ?? VL.RY; VL.MIR.on = o.mir ?? 1; return shoot(f, c, light, o); };
// a row of laughing people at the lip of the cliff, looking down at the bridge (they face -x)
export const LIPS = [['ro1', -5.2, 3], ['sa2', -3.3, 14], ['ro4', -1.7, 25], ['kid', -.35, 8], ['ro6', 1.0, 31], ['ro2', 2.7, 18], ['sa1', 4.5, 6], ['ro7', 6.4, 22]];
export const lipCrowd = (f, o = {}) => LIPS.forEach(([n, z, T], i) => P(n, f, [23.1 + .35 * (i % 2), LIP, z], { yaw: -PI / 2, ex: [[0, o.ex ? o.ex(n, i) : cry(f, T)]], ...haha(f, T, { hop: 8 * Math.abs(S((f + T) * .46)) }), ...([1, 4, 6].includes(i) ? point(f, T, -1, 108, 26) : {}), ...(o.p ? o.p(n, i, T) : {}) }));
// 3D drops of sweat, tears: tiny bursts
export const drip = (f, f0, p, s = .3) => burst(f, f0, p, s, { n: 24, T: .5 });
const dustS = new B.Spray(420, B.sprM.m.material.map, { ro: 6, col: '#cda878' });
export const puff = (f, f0, p, s = 1, op = .5, n = 7) => { const t = f - f0; if (t < 0 || t > 26) return; const k = t / 26; [...Array(n)].map((_, i) => [p[0] + (h1(i, 3) - .5) * 3 * s * (.4 + k), p[1] + .2 * s + 1.1 * s * k * h1(i, 5), p[2] + (h1(i, 4) - .5) * 2 * s * (.4 + k), s * (.9 + 1.7 * k), op * .8 * (1 - k), i]).forEach(([x, y, z, q, a, r]) => dustS.add(x, y, z, q, q, r, a)); };
// a point held next to somebody: dx = right on the screen, dy = up, dz = toward the lens (metres from pos)
export const held = (pos, dx, dy, dz = .25) => { const e = camera.matrixWorld.elements, l = Math.hypot(e[0], e[2]) || 1, rx = e[0] / l, rz = e[2] / l; return [pos[0] + rx * dx - rz * dz, pos[1] + dy, pos[2] + rz * dx + rx * dz]; };
