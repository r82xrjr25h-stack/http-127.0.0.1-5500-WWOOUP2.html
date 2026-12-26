// story.js — "Castle in One Night" (Ishigakiyama, Japan 1590). Shots in s1.js ... s4.js, shared parts in base9.js, land in land.js, trees in forest.js, white castle in keep.js, enemy castle and crowds in odawara.js, props in props9.js, people in cast9.js.
import { film } from './film.js'; import { ROWS1 } from './s1.js'; import { ROWS2 } from './s2.js'; import { ROWS3 } from './s3.js'; import { ROWS4 } from './s4.js'; import { N as N_ } from './time.js';
export const N = N_; export const CLEAN = 1; const ROWS = [...ROWS1, ...ROWS2, ...ROWS3, ...ROWS4];
export const RUNS = ROWS.map(r => r.at); export const renderFrame = film(ROWS);
