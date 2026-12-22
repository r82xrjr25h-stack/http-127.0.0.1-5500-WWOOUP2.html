// base5.js — shared by all shot files of "The Minister Who Dug Up Main Street". Owner: director. Builders import from here and do not change it.
import { THREE, applyLight, setCam, camAt, camera, clamp, lerp, ramp, bump, sunBehind, POST, scene } from './engine.js'; import { lips } from './char2d.js'; import { LOOK } from './cast.js'; import * as B from './sb.js'; import { addCast, P } from './act.js'; import { WORDS } from './words.js';
import * as C5 from './cast5.js'; import * as D from './ditch.js'; import * as X from './sets_street.js'; import * as Q from './palace.js'; import * as Y from './sets_palace.js';
export { THREE, C5, D, X, Q, Y, B, P, WORDS };
export const N = 2100, w = (i) => Math.round(WORDS[i].s * 30), we = (i) => Math.round(WORDS[i].e * 30), lp = (f, a, b) => lips(f, WORDS, a, b), PI = Math.PI, TAU = PI * 2, S = Math.sin, C = Math.cos; export const mix = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
// ---- cast: the 13 people plus eight more neighbours in other colours (an actor can stand only once in a picture)
addCast(Object.fromEntries(C5.CAST5.map(k => [k, LOOK[k]]))); const RC = [['nb1', '#4f8fd0', '#ffd166'], ['nb2', '#d9574a', '#fff0d8'], ['nb3', '#c77d2e', '#2f6f7a'], ['nb4', '#3f9c6b', '#ffe9b0'], ['nb1', '#8a63c8', '#ffe0ec'], ['nb2', '#2f8f9c', '#ffd9a8'], ['nb3', '#b8476e', '#ffe4b8'], ['nb4', '#5a78c2', '#f6e3c0']];
RC.forEach(([k, a, b], i) => { LOOK['nb' + (5 + i)] = C5.recolor(k, a, b); }); addCast(Object.fromEntries(RC.map((_, i) => ['nb' + (5 + i), LOOK['nb' + (5 + i)]])));
// ---- the fixed star: always here, never moves its feet
export const BUFP = [1.1, 0, -5]; export const buf = (f, o = {}) => C5.buffalo(f, BUFP, { yaw: 0, k: .8, ...o });
// ---- the street with the palace at its end. st = street.set numbers (see notes/street.md); far = { burnt, rise } of the palace behind the gate (hidden clue: rise grows from .02 to .36 while they dig)
export const far = Q.palaceFar(X.palaceAnchor); X.palaceStub.visible = false;
export const street = (f, st = {}, fa = {}) => { B.only(Y.PSETS, '-'); X.ST.visible = true; X.palaceStub.visible = false; X.street.set({ f, ...st }); far.set({ burnt: 1, rise: 0, ...fa }); far.at(f); };
// ---- one of the palace sets: 'ruin' 'rise' 'wall' 'under' 'slide' (see notes/palace.md); the street is hidden
export const palace = (f, name) => { X.ST.visible = false; B.only(Y.PSETS, name); };
// ---- camera keys in, camera and light set. call AFTER street()/palace() and BEFORE people, buffalo, rafts. dx = sun offset behind the camera axis
export const shoot = (f, keys, light, o = {}) => { const c = Array.isArray(keys) ? camAt(keys, f) : keys; setCam({ dof: .3, ...c, ...(o.cam || {}) }); sunBehind(light, c, o.dx ?? -14); applyLight(light, o.at || [c.p[0] * .4 + c.l[0] * .6, 0, lerp(c.p[2], c.l[2], .45)], o.size || 26); return c; };
