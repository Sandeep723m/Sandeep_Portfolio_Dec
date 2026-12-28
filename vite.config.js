import { createReadStream } from 'node:fs';
import { readFile, stat } from 'node:fs/promises';
import { resolve } from 'node:path';
import { defineConfig } from 'vite';

const mediaFiles = new Map([
  ['/media/jumper/advanced-v2.mp4', 'advanced-v2.mp4'],
  ['/media/jumper/base.mp4', 'base.mp4'],
]);

function companionMedia() {
  return {
    name: 'sandeep-companion-media',
    async generateBundle() {
      for (const filename of mediaFiles.values()) {
        try {
          await stat(resolve('public/media/jumper', filename));
          continue;
        } catch (error) {
          if (error.code !== 'ENOENT') throw error;
        }
        try {
          const file = resolve('../Ysuria-Design-Media/public/media/jumper', filename);
          this.emitFile({
            type: 'asset',
            fileName: `media/jumper/${filename}`,
            source: await readFile(file),
          });
        } catch (error) {
          if (error.code !== 'ENOENT') throw error;
        }
      }
    },
    configureServer(server) {
      server.middlewares.use(async (req, res, next) => {
        const pathname = new URL(req.url, 'http://localhost').pathname;
        const filename = mediaFiles.get(pathname);
        if (!filename || !['GET', 'HEAD'].includes(req.method)) return next();

        try {
          const file = resolve('../Ysuria-Design-Media/public/media/jumper', filename);
          const info = await stat(file);
          let start = 0;
          let end = info.size - 1;
          const range = req.headers.range?.match(/^bytes=(\d*)-(\d*)$/);
          if (range && (range[1] || range[2])) {
            start = range[1] ? Number(range[1]) : Math.max(0, info.size - Number(range[2]));
            end = range[1] && range[2] ? Math.min(end, Number(range[2])) : end;
            if (start > end || start < 0) {
              res.writeHead(416, { 'Content-Range': `bytes */${info.size}` }).end();
              return;
            }
          }

          const headers = {
            'Content-Type': 'video/mp4',
            'Content-Length': end - start + 1,
            'Accept-Ranges': 'bytes',
          };
          if (range) headers['Content-Range'] = `bytes ${start}-${end}/${info.size}`;
          res.writeHead(range ? 206 : 200, headers);
          if (req.method === 'HEAD') return res.end();
          const stream = createReadStream(file, { start, end });
          stream.on('error', () => res.destroy());
          res.on('close', () => stream.destroy());
          stream.pipe(res);
        } catch (error) {
          if (error.code === 'ENOENT') return next();
          next(error);
        }
      });
    },
  };
}

export default defineConfig({
  plugins: [companionMedia()],
  build: { outDir: 'dist' },
});
