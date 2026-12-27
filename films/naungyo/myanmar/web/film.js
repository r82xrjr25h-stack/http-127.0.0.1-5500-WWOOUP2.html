// film.js — the shot table. Each row: { at: frame of its first word, draw: f => {...}, tr, n, c, r }
//   tr: 'dis' (default) new place or time · 'cut' once per film, on a rule or a hit · 'bubble' what a character sees through a lens or hears about
//       'portal' the camera goes through the story object (mirror, jar mouth, window) · 'smoke' out of an explosion or dust
//   n:  transition length in frames (dis 9, bubble 6, portal 14, smoke 16) · c: [x,y] centre in picture units 0-1 (y up) · lead: frames before the word (default 4)
import { compose, ease, clamp, lamps, POST, TRC } from './engine.js'; import { hideAll, RIM } from './char2d.js'; import { hideFx, HIDE } from './kit.js'; import { hideMen } from './man3d.js'; import { withHist } from './act.js';
const LEN = { dis: 9, cut: 0, bubble: 6, portal: 14, smoke: 16 }, CODE = { dis: 0, bubble: 6, portal: 7, smoke: 8 };
export const film = (R) => { const start = R.map(r => r.at - (r.lead ?? (r.tr === 'portal' || r.tr === 'smoke' ? 8 : r.tr === 'cut' ? 1 : 4)));
  const reset = () => { hideAll(); hideMen(); hideFx(); HIDE.forEach(m => { m.visible = false; }); RIM.col = null; }, go = (j, f) => () => { reset(); if (R[j].lag === 0) R[j].draw(f); else withHist(f, R[j].draw, reset); }; // lag: 0 in a row = no follow-through (saves a little time)
  return (f) => { let i = 0; while (i + 1 < R.length && f >= start[i + 1]) i++; const r = R[i], tr = r.tr || 'dis', n = r.n ?? LEN[tr], k = f - start[i]; TRC.c = r.c || [.5, .5]; TRC.r = r.r || .30;
    if (i > 0 && k < n) compose(go(i - 1, f), go(i, f), tr === 'dis' ? ease.smoother((k + 1) / (n + 1)) : (k + 1) / (n + 1), CODE[tr]); else compose(go(i, f)); }; };
export const runsOf = (R) => R.map(r => r.at);
