// story.js — "The Minister Who Dug Up Main Street" (Kaifeng, 1015). The shots live in s1.js ... s4.js, the shared parts in base5.js.
import { film } from './film.js'; import { ROWS1 } from './s1.js'; import { ROWS2 } from './s2.js'; import { ROWS3 } from './s3.js'; import { ROWS4 } from './s4.js';
export const N = 2100; export const CLEAN = 1; const ROWS = [...ROWS1, ...ROWS2, ...ROWS3, ...ROWS4];
export const RUNS = ROWS.map(r => r.at); export const renderFrame = film(ROWS);
