// save0.js — keeps the first, Chinese looks (little minister in the red Ming robe, emperor in gold) before the wardrobes of the other films change them
import { LOOK } from './cast.js'; import * as C5 from './cast5.js';
export const KEEP0 = { mini: LOOK.mini, emp: LOOK.emp, WC: { ...C5.WC } };
