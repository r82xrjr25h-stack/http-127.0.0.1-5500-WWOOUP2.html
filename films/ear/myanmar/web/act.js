// act.js — acting helpers shared by every film. Everything is a pure function of the frame number, so any frame can be rendered alone.
import { clamp, lerp, ramp, camera, THREE, POST } from './engine.js';
import { F, expr, idle, walkPath, walkFn, U, HIST, hideAll as hide2 } from './char2d.js'; import { Man, hideMen } from './man3d.js'; const hideAll = () => { hide2(); hideMen(); };
export const V = THREE.Vector3, TAU = Math.PI * 2; const S = Math.sin, C = Math.cos;
export const A = {}, SEED = {};
// addCast({name: LOOK...}) once at the top of story.js. The same look can be registered under two names when two copies stand in one shot.
export const addCast = (looks) => { for (const k in looks) { A[k] = new Man(k, looks[k]); SEED[k] = Object.keys(A).length * 1.37 + 1; } return A; };

// withHist(f, draw, reset): plays the 18 frames before f without painting anything, then draws f for real. Hat wings, beads, sleeves, hair and bellies then hang behind the
// movement, although frame f can still be drawn alone. film.js does this for every shot; code that paints canvases by itself can skip its work while HIST.on is set.
export const withHist = (f, draw, reset = hideAll) => { const P0 = { ...POST }; HIST.map.clear(); HIST.on = 1; try { for (let k = 9; k > 0; k--) draw(f - 2 * k); } finally { HIST.on = 0; Object.assign(POST, P0); reset(); } draw(f); HIST.map.clear(); };

// --- curves -------------------------------------------------------------------------------------------------
export const osc = (f, per, ph = 0) => S((f / per) * TAU + ph);
export const hopAt = (f, f0, h = 22, d = 10) => { const t = (f - f0) / d; return t < 0 || t > 1 ? 0 : h * 4 * t * (1 - t); };            // one jump
export const kick = (f, f0, amp, fr = .42, d = .075) => { const t = f - f0; return t < 0 ? 0 : amp * Math.exp(-t * d) * S(t * fr); };   // hit, then ring down
// one-frame zoom pop, back to base in about 10 frames (measured on the Jar film). Use on impacts only: cam.fov *= punch(f, [[f0, .05]])
export const punch = (f, hits) => hits.reduce((k, [f0, a]) => { const t = f - f0; return t < 0 || t > 14 ? k : k * (1 - a * Math.exp(-t * .30)); }, 1);
export const sac = (f, s) => { const k = Math.floor((f + s * 31) / 37), r = S(k * 12.9898 + s * 7.3) * 43758.5, q = r - Math.floor(r); return q < .45 ? 0 : (q - .72) * 1.1; }; // small eye darts

// --- hands on 3D things -------------------------------------------------------------------------------------
// where is a world point in an actor's card space (units from the shoulder)?
export const reach = (n, pos, pt, s, o = {}) => { const L = A[n].L, sc = (L.scale || 1) * (o.scale || 1) * U, cy = Math.atan2(camera.position.x - pos[0], camera.position.z - pos[2]), x = ((pt.x - pos[0]) * C(cy) - (pt.z - pos[2]) * S(cy)) / sc, y = -(pt.y - pos[1]) / sc, sh = [s * L.tw * .95, -((L.gown || o.bust ? 0 : L.legs) + L.torso * .82)]; return [x - sh[0] + (o.dx || 0), y - sh[1] + (o.dy || 0)]; };
// touchL / touchR: [x,y,z] in the world. The hand lands exactly there; when it is too far away the body steps closer by itself.
const stepIn = (n, pos, o) => { const L = A[n].L; let q = pos; for (const [k, s] of [['touchL', -1], ['touchR', 1]]) { if (!o[k]) continue; const T = o[k].isVector3 ? o[k] : new V(...o[k]), w = reach(n, q, T, s, o), m = (L.arm || 150) * 1.06; if (Math.hypot(...w) > m) { const vx = Math.sqrt(Math.max(0, m * m - Math.min(m * .98, Math.abs(w[1])) ** 2)), mv = (Math.abs(w[0]) - vx) * Math.sign(w[0]); if (Math.abs(w[0]) > vx) { const cy = Math.atan2(camera.position.x - q[0], camera.position.z - q[2]), sc = (L.scale || 1) * (o.scale || 1) * U; q = [q[0] + C(cy) * mv * sc, q[1], q[2] - S(cy) * mv * sc]; } } } return q; };
// stage cheat: a body may turn away, but the head keeps within 57 degrees of the lens so the face stays readable. back: 1 switches it off.
const cheat = (pos, o) => { const cy = Math.atan2(camera.position.x - pos[0], camera.position.z - pos[2]); let h = (o.yaw || 0) + (o.turn || 0) - cy; h = Math.atan2(S(h), C(h)); const a = Math.abs(h); return a > 1 && a < 2.25 ? -Math.sign(h) * Math.min(.8, a - 1) : 0; };

// --- pose, walk ---------------------------------------------------------------------------------------------
// P(name, f, [x,y,z], opts): stands, breathes, blinks, shifts weight. opts: ex (expression track [[frame,'smug'],...]), lp (lips()), armL/armR [x,y], handL/handR,
// touchL/touchR (world points), yaw, turn, lean, hy, ht, mode:'sit', seat, prop..., still:1 only for sleepers
export const P = (n, f, pos, o = {}) => { if ((o.touchL || o.touchR) && !o.stay) pos = stepIn(n, pos, o); if (!o.back && o.headAt == null) o = { ...o, turn: (o.turn || 0) + cheat(pos, o) }; const s = SEED[n], { ex, lp, nod = 0, ...r } = o, d = idle(f, s), lv = r.still ? 0 : 1; return A[n].pose({ ...d, ...r, lean: (r.lean || 0) + lv * .026 * S(f / 13 + s * 2.1), ht: d.ht + (r.ht || 0) + nod * .05 + lv * .035 * S(f / 13 + s * 2.1 - .6), hy: (r.hy || 0) + nod * 7 - lv * 3.4 * Math.abs(S(f / 12 + s)), sq: d.sq * (r.sq || 1) * (1 - Math.abs(nod) * .012), pos, face: { look: sac(f, s), ...(ex ? expr(f, ex, s * 3 | 0) : F[A[n].L.face] || F.smug), ...(lp && lp.mo > .03 ? { mo: lp.mo, mw: lp.mw } : {}) } }); };
const armBlend = (o, f, sw, y) => { if (!o.win) return o; const k = Math.min(ramp(f, o.win[0], o.win[0] + 8), 1 - ramp(f, (o.win[1] ?? 1e9) - 8, o.win[1] ?? 1e9)), bl = (a, b) => b ? a.map((v, i) => lerp(v, b[i], k)) : a; return { ...o, armL: bl([-20 + sw, y], o.armL), armR: bl([20 - sw, y], o.armR) }; };
// walker(name, f, [[frame,[x,y,z]],...]): walks between marks with planted feet. win: [from, to] = frames in which armL/armR override the swing
export const walker = (n, f, path, o = {}) => { const w = walkPath(f, path, { scale: A[n].L.scale || 1, stride: o.stride ?? 60, endYaw: o.endYaw }), sw = w.walk != null ? S(w.walk * TAU) * 44 : 0; return P(n, f, w.pos, { yaw: w.yaw, walk: w.walk, stride: w.stride, lean: w.moving ? .05 * Math.sign(S(w.yaw - Math.atan2(camera.position.x - w.pos[0], camera.position.z - w.pos[2]))) : 0, armL: [-20 - sw, 128], armR: [20 + sw, 128], ...armBlend(o, f, -sw, 128) }); };
// walkOn(name, f, f0, q => [x,y,z]): any continuous path; the body turns into it
export const walkOn = (n, f, f0, at, o = {}) => { const w = walkFn(f, f0, at, { scale: (A[n].L.scale || 1) * (o.scale || 1), yaw: o.yaw, stride: o.stride }), sw = w.walk != null ? S(w.walk * TAU) * Math.min(46, w.stride * .75) : 0; let yaw = w.yaw; if (o.yaw != null) { const p = at(f + .5), q = at(f - .5), v = Math.hypot(p[0] - q[0], p[2] - q[2]), d = Math.atan2(S(w.yaw - o.yaw), C(w.yaw - o.yaw)); yaw = o.yaw + d * clamp((v - .003) / .014); } return P(n, f, w.pos, { walk: w.walk, stride: w.stride, lean: w.walk != null ? .05 * Math.sign(S(w.yaw)) : 0, armL: [-20 + sw, 132], armR: [20 - sw, 132], ...armBlend(o, f, sw, 132), yaw, scale: o.scale }); };
// laugh(f, f0, big): spread into opts. Reaction ladder: give each person in a group a later f0 (3-8 frames apart)
export const laugh = (f, f0, big = 1) => { const t = f - f0; if (t < 0) return {}; const k = Math.min(1, t / 6), b = Math.abs(S(t * .52)); return { hy: -9 * big * b * k, lean: .10 * big * S(t * .26) * k, sq: 1 + .03 * big * (b - .5) * k, armL: [lerp(-40, -34, b), lerp(60, 48, b)], armR: [lerp(40, 34, b), lerp(60, 48, b)] }; };
// body(name, pos, 'bust'?): the two points fitCam needs to frame one actor
export const body = (n, pos, part) => { const L = A[n].L, sc = (L.scale || 1) * U, h = ((L.gown ? 0 : L.legs) + L.torso + 190) * sc; return part === 'bust' ? [[pos[0], pos[1] + h - .05, pos[2], .42 * (L.scale || 1)], [pos[0], pos[1] + h * .45, pos[2], .30]] : [[pos[0], pos[1] + h - .02, pos[2], .40 * (L.scale || 1)], [pos[0], pos[1] + .1, pos[2], .28]]; };
