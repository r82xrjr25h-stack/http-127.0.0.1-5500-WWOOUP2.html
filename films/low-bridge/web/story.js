// story.js — "He Built a Low Bridge to Lift a River" (the Tsujun aqueduct bridge, Kumamoto, 1854). Shots in s1.js ... s4.js, shared parts in base8.js, land in valley.js, bridge in stonebridge.js, village in village.js, props in props8.js, people in cast8.js.
import { film } from './film.js'; import { ROWS1 } from './s1.js'; import { ROWS2 } from './s2.js'; import { ROWS3 } from './s3.js'; import { ROWS4 } from './s4.js';
export const N = 1983; export const CLEAN = 1; const ROWS = [...ROWS1, ...ROWS2, ...ROWS3, ...ROWS4];
export const RUNS = ROWS.map(r => r.at); export const renderFrame = film(ROWS);
