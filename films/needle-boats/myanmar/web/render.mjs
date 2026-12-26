// node render.mjs OUTDIR "0-100" | "1,5,9" [module] — RESUME=1 skips finished frames, STEP=n, Q=jpeg quality, SC=scale (.3 for a quick look)
import {createRequire} from 'module';const {chromium}=createRequire(import.meta.url)('playwright');import fs from 'fs';
const [out,spec,mod='story']=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const SC=+(process.env.SC||1);let F=[];for(const s of spec.split(',')){const [a,b]=s.split('-').map(Number);if(b!=null)for(let i=a;i<=b;i+=+(process.env.STEP||1))F.push(i);else F.push(a)}
const nm=f=>`${out}/f${String(f).padStart(4,'0')}.jpg`;if(process.env.RESUME)F=F.filter(f=>!fs.existsSync(nm(f)));
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']});
const p=await b.newPage({viewport:{width:400,height:300}});p.on('console',m=>{const t=m.text();if(!/GPU stall|swiftshader/i.test(t))console.log('>',t.slice(0,900));if(/context lost/i.test(t)){console.log('graphics context lost, restart me');process.exit(3)}});p.on('pageerror',e=>console.log('ERR',e.message,e.stack?.slice(0,600)));
await p.goto(`http://localhost:${process.env.PORT||8765}/index.html?m=${mod}&s=${SC}`);await p.waitForFunction('window.ready',null,{timeout:300000});
// a process's first drawing misses late textures: draw it twice and throw the first away, or it flashes where two processes meet
if(F.length)await p.evaluate(f=>{renderFrame(f);renderFrame(f)},F[0]);await p.waitForTimeout(300);
const t0=Date.now();let n=0;for(const f of F){const d=await p.evaluate(([f,q])=>{renderFrame(f);return document.querySelector('canvas').toDataURL('image/jpeg',q)},[f,+(process.env.Q||0.95)]);const B=Buffer.from(d.slice(23),'base64');if(B.length<40000*SC*SC){console.log('empty frame',f);process.exit(4)}fs.writeFileSync(nm(f)+'.t',B);fs.renameSync(nm(f)+'.t',nm(f));n++;if(n%50==0)console.log(n,'/',F.length,((Date.now()-t0)/n|0)+'ms/f')}
console.log('done',n,((Date.now()-t0)/Math.max(1,n)|0)+'ms/f');await b.close();
