// look2.js — picture dispatcher for tests: old source frame + 10000 * variant
import { film } from './film.js'; import { compose } from './engine.js'; import { hideAll, RIM } from './char2d.js'; import { hideFx, HIDE } from './kit.js'; import { withHist } from './act.js'; import * as V from './v2draw.js';
const reset = () => { hideAll(); hideFx(); HIDE.forEach(m => { m.visible = false; }); RIM.col = null; };
const IDS = ['hook', 'pit', 'throne', 'burn', 'noroof', 'wallfar', 'rooffar', 'heap', 'ruins', 'earth', 'turn', 'door', 'dam', 'bus', 'raft', 'pile', 'emp', 'town', 'who', 'ask', 'digpit', 'again'];
export const N = 1e6; export const renderFrame = (f) => { const id = IDS[Math.floor(f / 10000)], q = f % 10000; compose(() => { reset(); withHist(q, V.DRAW[id], reset); }); };
