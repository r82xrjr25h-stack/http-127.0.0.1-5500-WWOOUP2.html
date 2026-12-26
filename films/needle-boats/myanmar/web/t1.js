import { compose } from './engine.js'; import { hideAll } from './char2d.js'; import { hideFx, HIDE } from './kit.js'; import * as B from './base_my.js'; const { Q, P, C5, shoot, buf, boats, fly } = B; export const N = 10; const T = [
() => { Q.set({ f: 10 }); boats(10, -.3, 8); Q.rocks({ load: [200, 200], heap: [40, 40] }); shoot(10, { p: [-3, 3.4, 25], l: [0, .6, 6], fov: 62 }, 'egNoon'); buf(10); P('mini', 10, [2.2, .7, 13], { ex: [[0, 'delight']], scale: 1.5 }); },
() => { Q.set({ f: 10 }); boats(10, .9, 8); shoot(10, { p: [-6.4, .4, 21], l: [-2, 1.2, 10], fov: 58 }, 'egGold'); buf(10); },
() => { Q.set({ f: 10 }); boats(10, 0, 0); shoot(10, { p: [9, 9, 26], l: [-4, 2, 0], fov: 62 }, 'egWarm'); buf(10); B.flock(10, 0, 20, [-20, 12, -20], [20, 14, -20]); },
() => { Q.set({ f: 10, dig: 99, front: 99, needle: 0 }); shoot(10, { p: [0, 1.6, 27], l: [0, 1.2, 20], fov: 60 }, 'egNoon'); ['pliny', 'mini', 'emp', 'kid'].forEach((n, i) => P(n, 10, [i * 1.5 - 2.2, 0, 20], { ex: [[0, 'smug']] })); }];
export const renderFrame = (f) => compose(() => { hideAll(); hideFx(); HIDE.forEach(m => { m.visible = false; }); T[f](); });
