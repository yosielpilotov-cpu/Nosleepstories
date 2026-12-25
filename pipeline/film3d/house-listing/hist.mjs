import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const {chromium}=createRequire('/')('playwright');const film=path.dirname(fileURLToPath(import.meta.url));
const srv=http.createServer((q,r)=>{const u=new URL(q.url,'http://x').pathname,f=u.startsWith('/film/')?path.join(film,u.slice(6)):path.join(process.cwd(),u);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('js')?'text/javascript':f.endsWith('html')?'text/html':'application/octet-stream'});r.end(d)})}).listen(0);
await new Promise(r=>srv.on('listening',r));const b=await chromium.launch({args:['--use-gl=angle','--use-angle=vulkan','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${srv.address().port}/film/house3d.html`);await p.waitForFunction('window.ready',null,{timeout:240000});
const J=[['yard',2],['yard',5],['kitchen',6.6],['living',8.3],['bath',10],['bed',12],['mirror',15,'call'],['street',22],['door',24.5],['stairs',27],['you',30],['mirror',40,'refl']];
for(const [n,t,s] of J){const r=await p.evaluate(async([n,t,sn])=>{const {SHOT}=await import('/film/house_film.js'),s=SHOT[sn];const o={...s.f(t),k:.2,t};for(let q=0;q<(s.set=='you'?3:1);q++)shoot(s.set,0,o);return window.lum();},[n,t,s||n]);console.log((s||n).padEnd(8),t,r);}
await b.close();srv.close();
