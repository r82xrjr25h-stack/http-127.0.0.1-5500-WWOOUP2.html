// v2draw.js — every picture of the second Burmese cut by name: old shots of the film (own frame numbers of the English film) with small changes, and the new ones
import { hook, pit, throne, G1 } from './s1.js'; import { ruins, dug, G2 } from './s2.js'; import { s10, s12, s13 } from './s3.js'; import { sRoof, sTurn, sDoor, s1920, sEmp } from './s4.js'; import * as N2 from './v2shots.js';
const g1 = (m) => (f) => { G1.m = m; throne(f); G1.m = 0; }, g2 = (m) => (f) => { G2.m = m; ruins(f); G2.m = 0; };
export const DRAW = { hook, pit, throne, burn: g1(1), noroof: g1(2), wallfar: g2(1), rooffar: g2(2), ruins, heap: N2.heap, earth: N2.earth, turn: sTurn.draw, door: sDoor.draw, dam: s12, bus: s13, raft: sRoof.draw, pile: s1920.draw, emp: sEmp.draw, town: N2.town, who: N2.who, again: N2.again, ask: s10, emp2: sEmp.draw, digpit: (f) => { G1.m = 3; pit(f); G1.m = 0; } };
export * from './v2shots.js';
