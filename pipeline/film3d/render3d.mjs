// node render3d.mjs <page.html> stills "t1,t2" [query]  |  video <t0> <t1> <out.mp4> [query]   (run from a folder that has node_modules/three)
import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';import {spawn} from 'child_process';import {fileURLToPath} from 'url';
const {chromium}=createRequire('/')('playwright');const film=path.dirname(fileURLToPath(import.meta.url)),[,,page,mode,...a]=process.argv;
const srv=http.createServer((q,r)=>{const u=new URL(q.url,'http://x').pathname,f=u.startsWith('/film/')?path.join(film,u.slice(6)):path.join(process.cwd(),u);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('js')?'text/javascript':'text/html'});r.end(d)})}).listen(0);
await new Promise(r=>srv.on('listening',r));const b=await chromium.launch({args:['--use-gl=angle','--use-angle=vulkan','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('console',m=>['error','warning'].includes(m.type())&&console.log('PAGE',m.text().slice(0,400)));p.on('pageerror',e=>console.log('ERR',e.message));
const qs=mode=='stills'?a[1]:a[3];await p.goto(`http://localhost:${srv.address().port}/film/${page}?${qs||''}`);await p.waitForFunction('window.ready',null,{timeout:120000});
const grab=async(t,q=.95)=>Buffer.from((await p.evaluate(([t,q])=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',q)},[t,q])).split(',')[1],'base64');
if(mode=='stills'){for(const t of a[0].split(',')){const s=Date.now();fs.writeFileSync(`s_${t}.jpg`,await grab(+t));console.log(t,Date.now()-s,'ms');}}
else{const F=30,n0=Math.round(a[0]*F),n1=Math.round(a[1]*F),ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',a[2]],{stdio:['pipe','inherit','inherit']});
for(let i=n0;i<n1;i++){ff.stdin.write(await grab(i/F));if(i%15==0)console.log(i,new Date().toISOString().slice(11,19));}ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await b.close();srv.close();
