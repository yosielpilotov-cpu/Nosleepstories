// node dt/shot.mjs "name,name" out
import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const {chromium}=createRequire('/')('playwright');const root=path.dirname(fileURLToPath(import.meta.url)),[,,names,out='.']=process.argv;fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,r)=>fs.readFile(path.join(root,decodeURIComponent(new URL(q.url,'http://x').pathname)),(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':/js$/.test(q.url)?'text/javascript':/html$/.test(q.url)?'text/html':'image/jpeg'});r.end(d);})).listen(0);await new Promise(r=>srv.on('listening',r));
const b=await chromium.launch(),p=await b.newPage();p.on('console',m=>m.type()=='error'&&!/404/.test(m.text())&&console.log('PAGE',m.text()));p.on('pageerror',e=>{console.log('ERR',e.message,e.stack.slice(0,300));process.exit(1);});
await p.goto(`http://localhost:${srv.address().port}/stills.html`);await p.waitForFunction('window.ready');
for(const n of names.split(',')){const u=await p.evaluate(async n=>{await draw(n);return document.getElementById('c').toDataURL('image/jpeg',.93);},n);fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from(u.split(',')[1],'base64'));}
await b.close();srv.close();
