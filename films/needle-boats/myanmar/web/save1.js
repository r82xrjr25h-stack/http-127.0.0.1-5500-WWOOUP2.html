// save1.js — keeps the Egyptian looks while the Roman wardrobe (cast7.js) is loaded for one guest: the writer
import './cast6.js'; import { LOOK } from './cast.js'; import { PROPS } from './char2d.js'; import * as C5 from './cast5.js';
export const KEEP = { mini: LOOK.mini, emp: LOOK.emp, kid: LOOK.kid, WC: { ...C5.WC }, MF: C5.MF.fn, PROPS: { ...PROPS } };
