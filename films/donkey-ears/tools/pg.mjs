// node pg.mjs OUT.jpg W COLS page.html?query 'setup js' '[[P,l,fov,js?],...]'
import {createRequire} from 'module';import fs from 'fs';import {execFileSync} from 'child_process';const {chromium}=createRequire('/')('playwright');
const [out,W=360,cols=4,page,js,json]=process.argv.slice(2),H=Math.round(W*16/9);const d=fs.mkdtempSync(process.env.TMPDIR||'/tmp/v');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:+W,height:H}});p.on('pageerror',e=>console.log('[ERR]',e.message));p.on('console',m=>{if(!/GPU stall/.test(m.text()))console.log('[c]',m.text().slice(0,600))});
await p.goto('http://127.0.0.1:8805/dev/'+page);await p.waitForFunction('window.__done',null,{timeout:120000});if(js)await p.evaluate(js);const L=JSON.parse(json);
for(const [i,v] of L.entries()){if(v[3])await p.evaluate(v[3]);await p.evaluate(v=>window.shot(v[0],v[1],v[2]||114),v);await p.screenshot({path:`${d}/${String(i).padStart(3,'0')}.png`});}
await b.close();execFileSync('ffmpeg',['-v','error','-y','-i',`${d}/%03d.png`,'-vf',`tile=${cols}x${Math.ceil(L.length/cols)}`,'-frames:v','1','-q:v','3',out]);fs.rmSync(d,{recursive:true});
