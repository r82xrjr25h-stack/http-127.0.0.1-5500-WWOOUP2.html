// story.js — "He Overloaded Two Boats to Lift a Giant Stone" (Alexandria, after Pliny, Natural History 36). The shots live in s1.js ... s4.js, the shared parts in base6.js, the set in nile.js, the people in cast6.js.
import { film } from './film.js'; import { ROWS1 } from './s1.js'; import { ROWS2 } from './s2.js'; import { ROWS3 } from './s3.js'; import { ROWS4 } from './s4.js';
export const N = 2134; export const CLEAN = 1; const ROWS = [...ROWS1, ...ROWS2, ...ROWS3, ...ROWS4];
export const RUNS = ROWS.map(r => r.at); export const renderFrame = film(ROWS);
