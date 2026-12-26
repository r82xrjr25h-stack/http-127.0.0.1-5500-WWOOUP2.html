import { KEEP } from './save1.js'; import './cast7.js'; import { LOOK } from './cast.js'; import { PROPS } from './char2d.js'; import * as C5 from './cast5.js';
for (const k of ['mini', 'emp', 'kid']) LOOK[k] = KEEP[k]; delete C5.WC.leaf; Object.assign(C5.WC, KEEP.WC); C5.MF.fn = KEEP.MF; Object.assign(PROPS, KEEP.PROPS); LOOK.pliny = LOOK.ex1; export const ok = 1;
