// Film web/index.html: node film.mjs <web> <out.mp4> <frameA> <frameB>   |  node film.mjs <web> --snap t1,t2,... <outdir>
import { chromium } from 'playwright';
import http from 'http'; import fs from 'fs'; import path from 'path'; import { spawn } from 'child_process';
const [web, a1, a2, a3] = process.argv.slice(2);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(web, decodeURIComponent(q.url.split('?')[0]) === '/' ? 'index.html' : decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); }).listen(0);
const port = srv.address().port;
const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-web-security'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
page.on('pageerror', (e) => console.error('PAGE ERROR', e.message)); page.on('console', (m) => { if (m.type() === 'error') console.error('console', m.text()); });
await page.goto(`http://127.0.0.1:${port}/`); await page.waitForFunction(() => window.__renderAt, null, { timeout: 120000 });
await page.evaluate(() => document.fonts.ready);
const shot = async (t) => { await page.evaluate((t) => window.__renderAt(t), t); return page.screenshot({ type: 'jpeg', quality: 92 }); };
if (a1 === '--snap') {
  fs.mkdirSync(a3, { recursive: true });
  for (const t of a2.split(',').map(Number)) { fs.writeFileSync(path.join(a3, `t${t.toFixed(2)}.jpg`), await shot(t)); }
} else {
  const A = +a2, B = +a3, ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', a1], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let f = A; f <= B; f++) { const buf = await shot(f / 30); if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r)); if ((f - A) % 60 === 0) console.log(`frame ${f} (${((Date.now() - t0) / 1000 / Math.max(1, f - A)).toFixed(2)} s/frame)`); }
  ff.stdin.end(); await new Promise((r) => ff.on('close', r));
}
await browser.close(); srv.close();
