// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import gelap_hijau from './backgrounds/gelap_hijau';
import halaman_jemuran from './backgrounds/halaman_jemuran';
import jendela_gang from './backgrounds/jendela_gang';
import pohon_bawah from './backgrounds/pohon_bawah';
import daster from './props/daster';
import kaca_embun from './props/kaca_embun';
import kunti from './characters/kunti';
import pocong from './characters/pocong';

export const backgrounds: AssetMap = {
  gelap_hijau,
  halaman_jemuran,
  jendela_gang,
  pohon_bawah,
};

export const props: AssetMap = {
  daster,
  kaca_embun,
};

export const characters: AssetMap = {
  kunti,
  pocong,
};
