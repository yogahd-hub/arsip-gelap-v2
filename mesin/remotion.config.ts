import {Config} from '@remotion/cli/config';
import fs from 'node:fs';

Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);
Config.setCodec('h264');
Config.setPixelFormat('yuv420p');
Config.setCrf(20);
// WebGL lewat software, supaya latar 3D (Three.js) bisa dirender tanpa GPU.
Config.setChromiumOpenGlRenderer('swangle');

// Pakai Chrome yang sudah ada di sandbox kalau ada; kalau tidak, Remotion mengunduh
// Chrome Headless Shell sendiri (butuh remotion.media di daftar situs yang diizinkan).
const local = [
  process.env.REMOTION_BROWSER,
  '/usr/bin/google-chrome',
  '/usr/bin/google-chrome-stable',
  '/usr/bin/chromium',
  '/usr/bin/chromium-browser',
].find((p) => p && fs.existsSync(p));
if (local) Config.setBrowserExecutable(local);
