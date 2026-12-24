// story.js — "He Sank the Greatest Ship to Save the Rest" (the harbour of Rome, after Pliny, Suetonius and Cassius Dio). Shots in s1.js ... s4.js, shared parts in base7.js, the set in ostia.js, the people in cast7.js.
import { film } from './film.js'; import { ROWS1 } from './s1.js'; import { ROWS2 } from './s2.js'; import { ROWS3 } from './s3.js'; import { ROWS4 } from './s4.js';
export const N = 2046; export const CLEAN = 1; const ROWS = [...ROWS1, ...ROWS2, ...ROWS3, ...ROWS4];
export const RUNS = ROWS.map(r => r.at); export const renderFrame = film(ROWS);
