// Render opsi sampul sebagai gambar penuh 1080×1920.  Pakai: node tools/cover.mjs <outDir> <i1,i2,...>  (i=-1: sampul terpilih)
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';

const [outDir, idxArg] = process.argv.slice(2);
const browser = [process.env.REMOTION_BROWSER, '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser']
  .find((p) => p && fs.existsSync(p));
fs.mkdirSync(outDir, {recursive: true});
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
for (const i of idxArg.split(',').map(Number)) {
  const opts = {serveUrl, id: 'Cover', inputProps: {i}, browserExecutable: browser ?? null, chromiumOptions: {gl: 'swangle'}};
  const composition = await selectComposition(opts);
  const output = path.join(outDir, i < 0 ? 'sampul.jpg' : `opsi_${i + 1}.jpg`);
  await renderStill({...opts, composition, frame: 0, output, imageFormat: 'jpeg', jpegQuality: 92});
  console.log('ok', output);
}
