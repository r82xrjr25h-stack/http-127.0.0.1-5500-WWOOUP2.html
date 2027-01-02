// node cap.mjs OUTDIR F0 F1 : full-size frames F0..F1-1 as PNG, skips the ones already there
import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');const [out,a,z]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('[ERR]',e.message));p.on('console',m=>{const t=m.text();if(!t.includes('GPU stall'))console.log('[c]',t.slice(0,300))});
await p.goto('http://127.0.0.1:8805/dev/film.html');await p.waitForFunction('window.__done',null,{timeout:180000});
let warm=false;for(let f=+a;f<+z;f++){const o=`${out}/${String(f).padStart(4,'0')}.png`;if(fs.existsSync(o)){warm=false;continue;}
 await p.evaluate(([f,w])=>{if(!w)for(let g=Math.max(0,f-40);g<f;g++)F.poseOnly(g);if(!w)F.at(f?f-1:1);F.at(f);},[f,warm]);warm=true;const s=await p.screenshot({type:'png'});fs.writeFileSync(o+'.t',s);fs.renameSync(o+'.t',o);}
await b.close();console.log('part done',a,z);
