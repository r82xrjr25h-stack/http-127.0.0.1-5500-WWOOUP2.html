import {createRequire} from 'module';import fs from 'fs';import {execFileSync} from 'child_process';const {chromium}=createRequire('/')('playwright');
const [out,W=216,cols=8,json,js]=process.argv.slice(2),H=Math.round(W*16/9);const d=fs.mkdtempSync('./v');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:+W,height:H}});p.on('pageerror',e=>console.log('[ERR]',e.message));p.on('console',m=>{if(!m.text().includes('GPU stall'))console.log('[c]',m.text().slice(0,400))});
await p.goto('http://127.0.0.1:8803/dev/film.html');await p.waitForFunction('window.__done',null,{timeout:180000});if(js)await p.evaluate(js);const L=JSON.parse(json);
for(const [i,v] of L.entries()){await p.evaluate(v=>{const [f,P,l,fov]=v;for(let g=Math.max(0,f-8);g<f;g++)F.poseOnly(g);F.poseOnly(f);const k=F.S.camera;k.fov=fov||111;k.up.set(0,1,0);k.position.set(...P);k.lookAt(...l);k.updateProjectionMatrix();k.updateMatrixWorld();const q=k.position.clone().set(...l).lerp(k.position,.35);q.y=.6;F.S.focus(q);F.S.render(0);},v);await p.screenshot({path:`${d}/${String(i).padStart(3,'0')}.png`});}
await b.close();execFileSync('ffmpeg',['-v','error','-y','-i',`${d}/%03d.png`,'-vf',`tile=${cols}x${Math.ceil(L.length/cols)}`,'-frames:v','1','-q:v','3',out]);fs.rmSync(d,{recursive:true});
