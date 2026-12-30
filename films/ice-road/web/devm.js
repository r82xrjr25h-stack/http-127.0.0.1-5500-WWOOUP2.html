// devm.js — for working: the world stays loaded, only the shot file is read again. window.use('v1') -> its rows
import * as AL from './ic.js'; import * as I from './ice7.js'; import { film } from './film.js'; import { wrap } from './ic.js'; let R = null; export const N = 9999; void AL; void I;
window.use = async (L) => { const rows = []; let own = null; for (const m of L.split('+')) { const q = await import('./' + m + '.js?v=' + Date.now()); if (q.renderFrame) own = q.renderFrame; else rows.push(...Object.entries(q).filter(([k]) => /^ROWS/.test(k)).flatMap(([, v]) => v)); } R = own || film(wrap(rows)); window.renderFrame = R; return rows.map(r => r.at).join(','); };
export const renderFrame = (f) => R && R(f);
