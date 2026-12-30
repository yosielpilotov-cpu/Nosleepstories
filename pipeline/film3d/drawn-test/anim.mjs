// node anim.mjs stills "t,t" outdir | node anim.mjs video t0 t1 out.mp4
import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';import {spawn} from 'child_process';import {fileURLToPath} from 'url';
const {chromium}=createRequire('/')('playwright');const root=path.dirname(fileURLToPath(import.meta.url)),[,,mode,...a]=process.argv,F=24;
const srv=http.createServer((q,r)=>fs.readFile(path.join(root,decodeURIComponent(new URL(q.url,'http://x').pathname)),(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':/js$/.test(q.url)?'text/javascript':/html$/.test(q.url)?'text/html':'image/jpeg'});r.end(d);})).listen(0);await new Promise(r=>srv.on('listening',r));
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.log('ERR',e.message,e.stack.slice(0,300));process.exit(1);});await p.goto(`http://localhost:${srv.address().port}/candle.html`);await p.waitForFunction('window.ready');
const grab=async t=>Buffer.from((await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.96);},t)).split(',')[1],'base64');
if(mode=='stills'){fs.mkdirSync(a[1],{recursive:true});for(const t of a[0].split(','))fs.writeFileSync(`${a[1]}/${t}.jpg`,await grab(+t));}
else{const n0=Math.round(a[0]*F),n1=Math.round(a[1]*F),ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r',''+F,'-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',a[2]],{stdio:['pipe','inherit','inherit']});for(let i=n0;i<n1;i++)if(!ff.stdin.write(await grab(i/F)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await b.close();srv.close();
