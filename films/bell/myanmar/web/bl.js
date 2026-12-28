// bl.js — what every shot of the bell film shares: the places, the bell's path, small helpers
import { cam, keys, matchK, proj, king, el, add, p10, held, tr, sine, back, inn, out, h1, u01, lerp, clamp, VF, S, C, PI, TAU, N, s, e, pc, at, HIST, halo, glyph, row, face, drop, BU, A, P, EL, BF, front, gulls } from './let.js'; import * as RV from './river.js'; import * as BL from './bell3d.js'; import * as SH from './shwe3d.js'; import * as SE from './sea4.js'; import { HIDE } from './kit.js'; import { Elephant } from './wild3d.js';
export * from './let.js'; export { RV, BL, SH, SE }; export const V = SE.S4, W = (p) => [p[0] + 1200, p[1], p[2]], BB = RV.BB, PY = SH.PY, TB = [0, PY + .72, SH.BZ], norm = (b) => { const n = Math.hypot(...b); return b.map(v => v / n); };
// the same camera path above and below the surface
const shiftY = (c, y) => { const g = (q) => ({ ...q, p: [q.p[0], y(q.p[1]), q.p[2]] }); return { ...g(c), prev: c.prev ? g(c.prev) : undefined }; };
export const over = (c, m = .13) => shiftY(c, v => Math.max(v, m)), below = (c, m = -.13) => shiftY(c, v => Math.min(v, m));
export const riv = (f, c, o) => RV.under(f, below(c), o), top = (f, c, o) => RV.above(f, over(c), o);
export const terr = (f, c, li = 'bGold', o = {}) => BU.set(f, c, li, { w: null, shwe: 1, flags: 0, gate: 0, size: 12, at: W([0, 3, 22]), ...o });
export const mid = (c, p, u = 1.8) => { const q = proj(c, [p[0], p[1] + u, p[2]]); return [q[0], q[1]]; };
// swimmer: kicks, arms push the water, a few bubbles from the mouth
export const swimmer = (n, f, p, o = {}) => { const { ph = 0, sp = .42, bubbles = 1, mouth = 1.75, ...r } = o; P(n, f, p, { scale: 1.18, walk: f * .055 + ph, stride: 34, blob: false, still: 1, armL: [-58 - 26 * S(f * sp + ph), 40], armR: [58 + 26 * S(f * sp + ph + .5), 40], ...r, roll: (r.roll || 0) + .05 * S(f * .12 + ph) }); if (bubbles && !HIST.on) RV.stream(f + ph * 40, [p[0] + .12, p[1] + mouth, p[2]], 7, .16, .055, 1.1, 60 + ph * 9); };
// puff of silt from the bed
export const silt = (f, f0, p, k = 1) => { if (HIST.on) return; for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + h1(i, 3), r = k * (.8 + 1.6 * h1(i, 4)); VF.puff(f, f0 + (i % 3), [p[0] + S(a) * r, p[1] + .1 + .3 * h1(i, 5), p[2] + C(a) * r], k * (.75 + .65 * h1(i, 6)), .20, 2, i, 40); } };
export const HERD = [1, 2, 3, 4, 5].map(i => new Elephant({ seed: 20 + i * 3, cow: i % 2, mat: { color: ['#a8a2b0', '#9a98a6', '#b0a49c', '#a29cae', '#aaa0a0'][i - 1] } }));
// gold words that stand in the scene
export const words = (L, size) => { const g = L.map(t => glyph(t, size, undefined, 1.5)); return { g, x: row(g, .05) }; };
export const ring3 = VF.ringAt;
// ---------------------------------------------------------------- camera rows that travel with something: K built with matchK([0,0,0], b, rows), of(f) = where that thing is
export const camOn = (K, f, of, ex = {}) => { const c = cam(K, f, ex), a = of(f), b = of(f - 1), g = (q, o) => ({ ...q, p: add(q.p, o), l: add(q.l, o) }); return { ...g(c, a), prev: g(c.prev, b) }; };
// the river as one stage: r to the right, u up from the water, d toward us, seen from the deep water toward the pagoda hill
export const DB = norm([.908, .419]), R9 = (r, u, d) => V([BB[0] + DB[1] * r + DB[0] * d, u, BB[2] - DB[0] * r + DB[1] * d]), O9 = V([BB[0], 0, BB[2]]), YB = Math.atan2(DB[0], DB[1]), rk = (L) => matchK(O9, DB, L); // YB: yaw of somebody who looks at us; a boat along r has ry = YB + PI / 2
export const bed0 = RV.BB[1];
// ---------------------------------------------------------------- acting, pose to pose. K = [[frame, { armL, armR, lean, roll, turn, nod, hop, sq, ... }], ...]
// every new pose: 4 frames of wind-up the other way with a small crouch, 6 frames of fast move that shoots a little past, then a held pose that breathes. o.n = frames of the move
const AD = { armR: [42, 56], armL: [-42, 56], lean: 0, roll: 0, turn: 0, nod: 0, sq: 1 }, mixP = (a, b, u) => Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], u)) : lerp(a, b, u);
export const acting = (f, K, o = {}) => { let i = 0; while (i + 1 < K.length && f >= K[i + 1][0] - 4) i++; const [f0, tq] = K[i], pq = i ? K[i - 1][1] : tq, n = tq.n || o.n || 6, t = f - f0, r = {}; const w = i ? (t < 0 ? -.16 * S((t + 4) / 4 * PI / 2) : t < n ? (() => { const u = t / n, c = 1.9, q = u - 1; return lerp(-.16 * (1 - u), 1, 1 + (c + 1) * q * q * q + c * q * q); })() : 1) : 1; const keys_ = new Set([...Object.keys(AD), ...Object.keys(tq), ...Object.keys(pq)]);
  for (const k of keys_) { if (['n', 'handL', 'handR', 'shake', 'beat', 'touchL', 'touchR'].includes(k)) continue; const a = pq[k] ?? AD[k] ?? 0, b = tq[k] ?? AD[k] ?? 0; r[k] = mixP(a, b, w); } const z = t < 0 && !i ? pq : (t < 0 ? pq : tq); for (const k of ['handL', 'handR', 'touchL', 'touchR']) if (z[k]) r[k] = z[k];
  if (i) r.sq = (r.sq || 1) * (t < 0 ? 1 - .07 * S((t + 4) / 4 * PI / 2) : t < n ? lerp(.93, 1.05, Math.min(1, t / n * 1.6)) : 1 + .05 * Math.exp(-(t - n) * .35) * C((t - n) * .9)); const hold = t >= n ? 1 : 0, bt = tq.beat || 0; if (bt && hold) { r.armR = [r.armR[0] + bt * .5 * S(t * .45), r.armR[1] + bt * S(t * .45)]; r.armL = [r.armL[0] - bt * .5 * S(t * .45 + .6), r.armL[1] + bt * S(t * .45 + .6)]; } if (tq.shake && hold) r.roll = (r.roll || 0) + tq.shake * S(t * 1.1) * Math.exp(-t * .02); if (tq.jump && t >= 0) r.hop = (r.hop || 0) + tq.jump * Math.abs(S(t * .32)); delete r.jump; return r; };
