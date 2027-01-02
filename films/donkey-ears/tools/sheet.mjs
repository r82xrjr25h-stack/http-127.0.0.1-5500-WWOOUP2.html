// node sheet.mjs OUT.jpg W COLS f1,f2,... [warm] : film frames, small, tiled
import {createRequire} from 'module';import fs from 'fs';import {execFileSync} from 'child_process';const {chromium}=createRequire('/')('playwright');
const [out,W=216,cols=8,list,js]=process.argv.slice(2),H=Math.round(W*16/9);const d=fs.mkdtempSync(process.env.TMPDIR||'/tmp/v');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:+W,height:H}});p.on('pageerror',e=>console.log('[ERR]',e.message));p.on('console',m=>{if(!m.text().includes('GPU stall'))console.log('[c]',m.text().slice(0,400))});
await p.goto('http://127.0.0.1:8805/dev/film.html');await p.waitForFunction('window.__done',null,{timeout:120000});if(js)await p.evaluate(js);const L=list.includes(':')?(()=>{const[a,z,s]=list.split(':').map(Number);const r=[];for(let f=a;f<=z;f+=s)r.push(f);return r;})():list.split(',').map(Number);
for(const [i,f] of L.entries()){await p.evaluate(f=>{window.at(f);let e=document.getElementById('n')||document.body.appendChild(Object.assign(document.createElement('div'),{id:'n'}));e.style='position:fixed;left:3px;top:2px;color:#fff;font:bold 13px sans-serif;text-shadow:0 0 3px #000,0 0 3px #000';e.textContent=f;},f);await p.screenshot({path:`${d}/${String(i).padStart(3,'0')}.png`});}
await b.close();execFileSync('ffmpeg',['-v','error','-y','-i',`${d}/%03d.png`,'-vf',`tile=${cols}x${Math.ceil(L.length/cols)}`,'-frames:v','1','-q:v','3',out]);fs.rmSync(d,{recursive:true});
