// node shot.mjs OUT.jpg W H FRAME "&fov=.." : one picture of poster.js ; CUT=file.json : cut-outs of people instead
import {createRequire} from 'module';const {chromium}=createRequire(import.meta.url)('playwright');import fs from 'fs';
const [out,w,h,f,x='']=process.argv.slice(2);const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']});
const p=await b.newPage({viewport:{width:400,height:300}});p.on('console',m=>{const t=m.text();if(!/GPU stall|swiftshader|404/i.test(t))console.log('>',t.slice(0,700))});p.on('pageerror',e=>{console.log('ERR',e.message,e.stack?.slice(0,600));setTimeout(()=>process.exit(5),300)});
await p.goto(`http://localhost:${process.env.PORT||8931}/index.html?m=poster&w=${w}&h=${h}&s=${process.env.SC||1}${x}`);await p.waitForFunction('window.ready',null,{timeout:300000});
if(process.env.CUT){const L=JSON.parse(fs.readFileSync(process.env.CUT));for(const [file,n,o] of L){const r=await p.evaluate(([n,o])=>mod.cut(n,o),[n,o]);fs.writeFileSync(file,Buffer.from(r.png.slice(22),'base64'));console.log(file,r.w,r.h,JSON.stringify(r.box))}}
else for(const ff of f.split(',').map(Number)){await p.evaluate(f=>{renderFrame(f);renderFrame(f)},ff);await p.waitForTimeout(400);const d=await p.evaluate(f=>{renderFrame(f);return document.querySelector('canvas').toDataURL('image/jpeg',.96)},ff);fs.writeFileSync(out.replace('.jpg',f.includes(',')?`_${ff}.jpg`:'.jpg'),Buffer.from(d.slice(23),'base64'))}
console.log('done');await b.close();process.exit(0);
