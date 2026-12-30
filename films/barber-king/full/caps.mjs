// caps2.mjs : captions from film/words.json -> caps/NN.png (1080x260 transparent) + caps/list.json [{f0,f1,w,x}]
import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');const J=JSON.parse(fs.readFileSync('film/words.json'));fs.rmSync('caps',{recursive:true,force:true});fs.mkdirSync('caps');
let L=[],k=0;J.pieces.forEach((p,i)=>p.forEach((f,j)=>{L.push({i,j,f0:Math.max(0,f),w:J.caps[k++].w.replace(/[။၊]+$/,'')});}));
// a piece shorter than half a second: first let it borrow up to 2 frames, else join it with the next one
for(let n=0;n<L.length-1;n++){let d=L[n+1].f0-L[n].f0;if(d<15&&L[n+1].i===L[n].i){if(d>=13)L[n+1].f0+=15-d;else{L[n].w+=' '+L[n+1].w;L.splice(n+1,1);}}}
L.forEach((c,n)=>c.f1=n+1<L.length?L[n+1].f0:J.len);L[0].f0=1;
const font=fs.readFileSync('film/font.ttf').toString('base64'),size=92;
const h=`<style>@font-face{font-family:D;src:url(data:font/ttf;base64,${font})}body{margin:0;background:transparent}#b{width:1080px;height:260px;position:relative;font:${size}px/260px D;word-spacing:-.12em}span{position:absolute;left:0;width:1080px;text-align:center;white-space:nowrap;-webkit-text-stroke-linejoin:round;stroke-linejoin:round;paint-order:stroke fill}.o{color:#0d080e;-webkit-text-stroke:23px #0d080e}.y{color:#fff;-webkit-text-stroke:3px #fff}</style><div id=b><span class=o></span><span class=y></span></div>`;
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:260}});await p.setContent(h);await p.evaluate(()=>document.fonts.load('50px D','က'));
for(const [n,c] of L.entries()){c.x=Math.round(await p.evaluate(w=>{document.querySelectorAll('span').forEach(s=>{s.textContent=w;s.style.transform='';});const r=document.createRange();r.selectNodeContents(document.querySelector('.y'));const x=r.getBoundingClientRect().width,k=Math.min(1,750/x);document.querySelectorAll('span').forEach(s=>s.style.transform=`scale(${k})`);return x*k;},c.w));await p.screenshot({path:`caps/${String(n).padStart(2,'0')}.png`,omitBackground:true});}
fs.writeFileSync('caps/list.json',JSON.stringify(L));for(const c of L)console.log(c.f0,c.f1,((c.f1-c.f0)/30).toFixed(2),c.x,c.w);await b.close();
