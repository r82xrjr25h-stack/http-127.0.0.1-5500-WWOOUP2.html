import * as M from './t1.js'; export const N = 1; export const renderFrame = (f) => { try { M.renderFrame(f); } catch (e) { console.log(e.stack); } };
