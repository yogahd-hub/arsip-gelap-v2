// Render frame tertentu sebagai PNG ukuran penuh (pembanding titik sambungan render paralel).
// Pakai: node tools/seam.mjs <outDir> <frame1,frame2,...>
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';
const [outDir, framesArg] = process.argv.slice(2);
const browser = ['/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium'].find((p) => fs.existsSync(p));
fs.mkdirSync(outDir, {recursive: true});
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
const opts = {serveUrl, id: 'Episode', browserExecutable: browser ?? null, chromiumOptions: {gl: 'swangle'}};
const composition = await selectComposition(opts);
for (const f of framesArg.split(',').map(Number)) {
  await renderStill({...opts, composition, frame: f, output: path.join(outDir, `f${f}.png`), imageFormat: 'png'});
  console.log('ok', f);
}
