import http from 'http';import fs from 'fs';import path from 'path';
const T={'.js':'text/javascript','.html':'text/html','.json':'application/json','.ttf':'font/ttf'};const R=process.cwd();
http.createServer((q,s)=>{const u=decodeURIComponent(q.url.split('?')[0]);let p=path.join(R,u.startsWith('/node_modules')||u.startsWith('/fonts')||u.startsWith('/work')?u:'/web'+u);fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);s.end();return}s.writeHead(200,{'content-type':T[path.extname(p)]||'application/octet-stream','cache-control':'no-store'});s.end(d)})}).listen(process.argv[2]||8765);
