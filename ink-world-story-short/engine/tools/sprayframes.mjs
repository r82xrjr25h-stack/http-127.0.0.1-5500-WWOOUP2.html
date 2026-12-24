// node tools/sprayframes.mjs : which frames use the spray class (water drops, mist, dust), without drawing
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox', '--disable-dev-shm-usage'] }); const p = await b.newPage({ viewport: { width: 400, height: 300 } });
await p.goto(`http://localhost:${process.env.PORT || 8765}/index.html?m=story&s=.1`); await p.waitForFunction('window.ready', null, { timeout: 90000 });
const r = await p.evaluate(async () => { const B = await import('./stonebridge.js'); globalThis.LINT = []; const o = B.Spray.prototype.add; let n = 0; B.Spray.prototype.add = function (...a) { n++; return o.apply(this, a); }; const R = []; for (let f = 0; f < window.N; f++) { LINT.length = 0; n = 0; renderFrame(f); if (n) R.push(f); } return R; });
const S = []; for (const f of r) { const l = S[S.length - 1]; if (l && f === l[1] + 1) l[1] = f; else S.push([f, f]); } console.log(r.length); console.log(S.map(s => s.join('-')).join(',')); await b.close();
