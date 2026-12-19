// Render satu gambar per adegan (untuk pratinjau) dengan satu bundel + satu browser.
// Pakai: node tools/stills.mjs <outDir> <frame1,frame2,...> [scale]
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';

const [outDir, framesArg, scaleArg] = process.argv.slice(2);
const frames = framesArg.split(',').map(Number);
const scale = Number(scaleArg ?? 0.4);
const browser = [process.env.REMOTION_BROWSER, '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser']
  .find((p) => p && fs.existsSync(p));
fs.mkdirSync(outDir, {recursive: true});
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
const opts = {serveUrl, id: 'Episode', browserExecutable: browser ?? null, chromiumOptions: {gl: 'swangle'}};
const composition = await selectComposition(opts);
for (const [i, frame] of frames.entries()) {
  const output = path.join(outDir, `s${String(i + 1).padStart(2, '0')}.jpg`);
  await renderStill({...opts, composition, frame, output, scale, imageFormat: 'jpeg', jpegQuality: 80});
  console.log('ok', output);
}
