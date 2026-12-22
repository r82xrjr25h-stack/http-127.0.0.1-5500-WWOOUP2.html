// s4.js — shots 17-21, the payoff: roof, walls, hole and pile, one hole, the emperor on his old palace. Every picture is a pure function of the frame.
import { camAt, setCam, applyLight, sunBehind, camera, clamp, lerp, ramp, bump, ease, POST, scene } from './engine.js'; import { PROPS } from './char2d.js'; import { Spr, HIDE } from './kit.js'; import { A, walker, walkOn, laugh, osc, hopAt, kick, punch } from './act.js';
import { THREE, w, we, lp, buf, BUFP, street, palace, far, P, C5, X, D, Q, Y, B, mix, PI, TAU, S, C } from './base5.js';
const V3 = THREE.Vector3, io = (f, a, b) => ramp(f, a, b, 'inOut'), WY = -.75;
// ---- camera + light that may blend from one state to another (t 0..1)
const shot = (f, c, l1, o = {}) => { setCam({ dof: .3, ...c, ...(o.cam || {}) }); sunBehind(l1, c, o.dx ?? -14); applyLight(l1, o.at || [c.p[0] * .4 + c.l[0] * .6, 0, lerp(c.p[2], c.l[2], .45)], o.size || 26, o.l2 || null, o.t || 0); return c; };
// point in the world for a place in the picture: x, y -1..1, d metres in front of the lens
const hud = (x, y, d) => { const t = Math.tan(camera.fov * PI / 360) * d; return new V3(x * t * 9 / 16, y * t, -d).applyQuaternion(camera.quaternion).add(camera.position).toArray(); };
const jolt = (f, f0, a = 1) => { const t = f - f0; return t < 0 || t > 16 ? 0 : a * Math.exp(-t * .24) * S(t * 2.3 + .9); };
// plaque that belongs to the picture (not to the place): drops in at f0, tick at ft, hangs at x, y
const plq = (f, kind, x, y, f0, ft, o = {}) => { const d = o.d || 3, t = Math.tan(camera.fov * PI / 360) * d, k = (o.w || .30) * 2 * t * 9 / 16 / 1.30, q = f - f0; if (q < 0) return; const dn = q < 7 ? (q / 7) ** 2 : 1, sw = kick(f, f0 + 6, .22, .30, .055) + .03 * S(f * .09 + x * 5) + (o.swing || 0), hit = bump(f, ft + 1, ft + 3, ft + 12); C5.plaque(f, hud(x, lerp(1.7, y, dn) + .03 * kick(f, f0 + 7, 1, .7, .16), d), { kind, tick: clamp((f - ft) / 8), swing: sw, k: k * (1 + .22 * hit), top: 1, tilt: 1, id: 's4' + kind }); };

// ================================================================ 17 ROOF  the logs carry a captain up the street
const fRoof = w(182), fUp = w(184), fGate = w(190), F0 = w(180);
const ST1 = fRoof + 5, ST2 = fUp + 1;                                             // the two strokes with the shovel
const RSV = (() => { const T = [6]; const v = (f, k) => f < ST1 ? .11 : f < ST2 ? lerp(.11, .40, ramp(f, ST1, ST1 + 6)) : lerp(.40, k, ramp(f, ST2, ST2 + 9, 'out')); let lo = .3, hi = 3, run = (k) => { let s = 6; for (let f = F0; f < fGate; f++) s -= v(f, k); return s; }; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; run(m) > -35.35 ? lo = m : hi = m; } for (let f = F0; f < fGate; f++) T.push(T[T.length - 1] - v(f, lo)); return T; })();
const rs = (f) => f <= F0 ? 6 + .11 * (F0 - f) : f >= fGate ? -35.35 + .30 * bump(f, fGate, fGate + 3, fGate + 12) : lerp(RSV[Math.floor(f - F0)], RSV[Math.min(RSV.length - 1, Math.floor(f - F0) + 1)], (f - F0) % 1);
const ru = (s) => s > -14 ? lerp(-1.5, .3, D.sm(-.6, 5.6, s)) : lerp(0, -1.5, D.sm(-24, -14, s));
const deck = (f) => { const s = rs(f); return [ru(s) + .30, WY + .94 + .035 * S(f * .08) + .05 * kick(f, fGate, 1, .6, .12), s - 1.7]; };
const sRoof = { at: F0, tr: 'dis', n: 6, draw: (f) => {
  street(f, { dig: -38, water: 1, front: -38, bus: -46, chop: .6 }, { rise: lerp(.5, .75, ramp(f, fUp, fGate + 1, 'linear')) });
  const M = deck(f), s = rs(f);
  // half an orbit round the captain: from his face on the water line to the view over his hat
  const a0 = Math.atan2(-.6 - M[0], -2 - M[2]), g = io(f, F0 + 6, ST2 + 6), ph = lerp(a0 > 0 ? a0 - TAU : a0, -.16, g), R = lerp(Math.hypot(-.6 - M[0], -2 - M[2]), lerp(2.9, 3.35, ramp(f, ST2 - 6, ST2 + 10)), io(f, F0 + 2, ST1 + 8)), h = lerp(-.2, lerp(1.05, 2.1, io(f, ST2 - 8, ST2 + 12)), io(f, F0 + 4, ST1 + 12));
  const lk = io(f, ST2 - 12, ST2 + 10), sh = jolt(f, fGate, .09), hold = Math.max(0, f - fGate);
  const c = { p: [M[0] + R * S(ph), h + sh, M[2] + R * C(ph)], l: mix(mix([.5, .7, 10], [M[0], M[1] + .75, M[2]], io(f, F0, F0 + 12)), [lerp(M[0], 0, .6), 2.3 + sh * .5, M[2] - 9], lk), fov: lerp(60, 66, lk) * punch(f, [[fGate, .05], [ST2 + 2, .04]]), roll: .05 * bump(f, ST1, ST2 - 2, ST2 + 14) };
  const t = io(f, ST1 + 2, ST2 + 2); shot(f, c, 'stGoldR', { l2: 'stGold', t, size: 22, at: [M[0], 0, lerp(M[2], M[2] - 7, lk)] });
  X.street.rafts([[s, ru(s), 0, 1], ...[6.6, 13.2, 19.7, 26.4].map((d, i) => [s + d, ru(s + d) * (i % 2 ? .8 : 1), .02 * S(i * 2), [0, 2, 1, 0][i]])]);
  buf(f, { bliss: 1, horn: bump(f, ST1 + 2, ST2 - 4, ST2 + 10) });
  // bow wave and splashes
  const v = Math.abs(rs(f + .5) - rs(f - .5)); D.foamAt([-1.5, -1.05, -.5, 0, .5, 1.05, 1.5].flatMap((x, i) => [0, 1, 2].map(j => [ru(s) + x * (1 + j * .22), WY + .10 + Math.min(.5, v * .5) * (1 - Math.abs(x) * .3) * (1 - j * .3), s - 2.75 + Math.abs(x) * .4 + j * .55, (.13 + .32 * Math.min(1, v)) * (1 - j * .2) * (1 + .2 * S(f * .9 + i * 2 + j)), i + f * .3])));
  D.splash(f, ST1, [M[0] + 1.35, WY, M[2] - .6], .9); D.splash(f, ST2, [M[0] + 1.35, WY, M[2] - .6], 1.2, { seed: 2 }); D.splash(f, fGate, [.2, WY, -37.9], 2.0, { seed: 4 });
  // the captain
  const fly = clamp((f - fGate) / 11), stroke = f < ST1 - 9 ? null : f < ST2 - 7 ? ST1 - 6.5 : ST2 - 6.5, dg = stroke != null && f < stroke + 25 ? C5.dig(f, stroke, 26, { side: -1, len: 640, opt: { dirt: 0 } }) : { armR: [52, -40], propR: 'shovel', optR: { aim: -1.45, len: 700, grip: .42 }, armL: f < fRoof - 2 ? [-46, 80] : [-86, 58], handL: 'point' };
  let mp = M, roll = 0; if (fly > 0) { const a = deck(fGate), b = [.2, 0, -40.9], u = fly; mp = [lerp(a[0], b[0], u), lerp(a[1], b[1], u) + 2.3 * 4 * u * (1 - u), lerp(a[2], b[2], u)]; roll = -TAU * u; const cx = S(roll) * .55, cy = .55 - C(roll) * .55; mp = [mp[0] + cx, mp[1] + cy, mp[2]]; }
  P('mini', f, mp, { yaw: f < ST2 - 6 ? PI : PI, turn: 0, back: 1, ...(fly > 0 ? { armL: [-96, -60], armR: [96, -60], handL: 'open', handR: 'open', st: 1 - .22 * bump(f, fGate + 11, fGate + 13, fGate + 18) } : dg), roll, headAt: fly > 0 ? undefined : undefined, ex: [[0, 'delight']], blob: fly > 0 && fly < 1 ? false : true, blobY: .01 });
  C5.bird(f, [M[0] - 1.18, M[1] + 1.32, M[2] + .05], { k: .62, look: 0, id: 'twig', fly: bump(f, fGate, fGate + 3, fGate + 16), flap: f * 1.1 });
  // the people at the gate, still turned to us
  [['noo', -2.6, -40.2], ['barb', 2.5, -40.0], ['tea', 1.75, -39.3], ['nb1', -3.5, -39.6], ['nb4', 3.5, -39.4], ['kid', -1.75, -39.2]].forEach(([n, x, z], i) => P(n, f, [x, 0, z], { ex: [[0, i % 2 ? 'jaw' : 'ring'], [fGate, 'shock']], hop: hopAt(f, fGate + 1 + i, 26, 10), armL: [-60, lerp(90, -60, bump(f, fGate, fGate + 4, fGate + 14))], armR: [60, lerp(90, -60, bump(f, fGate, fGate + 4, fGate + 14))] }));
  plq(f, 'roof', -.52, .62, fRoof - 5, fGate + 2);
} };

export const ROWS4 = [sRoof];
