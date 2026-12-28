import {createServer} from 'node:http';
import {createReadStream} from 'node:fs';
import {stat} from 'node:fs/promises';
import {extname, resolve, sep} from 'node:path';
import {fileURLToPath} from 'node:url';
const root = fileURLToPath(new URL('./public', import.meta.url));
const mediaRoot = fileURLToPath(new URL('../Ysuria-Design-Media/public', import.meta.url));
const companionFiles = new Set([
  '/media/jumper/advanced-v2.mp4',
  '/media/jumper/base.mp4',
]);
const mime = {'.webmanifest':'application/manifest+json','.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8',
 '.js':'text/javascript; charset=utf-8','.json':'application/json; charset=utf-8',
 '.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg',
 '.webp':'image/webp','.avif':'image/avif','.gif':'image/gif','.ico':'image/x-icon',
 '.woff':'font/woff','.woff2':'font/woff2','.ttf':'font/ttf','.otf':'font/otf',
 '.mp4':'video/mp4','.webm':'video/webm','.pdf':'application/pdf','.riv':'application/octet-stream','.glb':'model/gltf-binary','.gltf':'model/gltf+json','.mp3':'audio/mpeg','.mjs':'text/javascript; charset=utf-8','.wasm':'application/wasm'};
const port = Number(process.env.PORT || 4173);
createServer(async (req, res) => {
  res.setHeader('X-Robots-Tag','noindex, nofollow');
  res.setHeader('Cache-Control','no-store');
  if (!['GET','HEAD'].includes(req.method)) {res.writeHead(405, {Allow:'GET, HEAD'}).end(); return;}
  try {
    const rawPath = new URL(req.url, 'http://localhost').pathname;
    const path = decodeURIComponent(rawPath);
    let file = resolve(root, '.' + path);
    if (file !== root && !file.startsWith(root + sep)) {res.writeHead(403).end(); return;}
    let info;
    try { info = await stat(file); } catch (error) {
      if (companionFiles.has(path)) {
        file = resolve(mediaRoot, '.' + path);
      } else {
        if (rawPath === path || !rawPath.startsWith('/assets/')) throw error;
        file = resolve(root, '.' + rawPath);
        if (!file.startsWith(root + sep)) throw error;
      }
      info = await stat(file);
    }
    if (info.isDirectory()) {file = resolve(file, 'index.html'); info = await stat(file);}
    if (!info.isFile()) {res.writeHead(404).end(); return;}
    const headers = {'Content-Type':mime[extname(file).toLowerCase()] ?? 'application/octet-stream',
                     'Content-Length':info.size,'Accept-Ranges':'bytes'};
    let start = 0, end = info.size - 1;
    const range = req.headers.range?.match(/^bytes=(\d*)-(\d*)$/);
    if (range && (range[1] || range[2])) {
      start = range[1] ? Number(range[1]) : Math.max(0, info.size - Number(range[2]));
      end = range[1] && range[2] ? Math.min(end, Number(range[2])) : end;
      if (start > end || start < 0) {res.writeHead(416, {'Content-Range':'bytes */'+info.size}).end(); return;}
      headers['Content-Range'] = 'bytes '+start+'-'+end+'/'+info.size;
      headers['Content-Length'] = end-start+1;
    }
    res.writeHead(range ? 206 : 200, headers);
    if (req.method === 'HEAD' || info.size === 0) {res.end();return;}
    const stream = createReadStream(file,{start,end});
    stream.on('error', () => res.destroy()); res.on('close',() => stream.destroy()); stream.pipe(res);
  } catch { if (!res.headersSent) res.writeHead(404, {'Content-Type':'text/plain'}).end('Not found'); else res.end(); }
}).listen(port,'127.0.0.1',()=>console.log('Preview: http://127.0.0.1:'+port));
