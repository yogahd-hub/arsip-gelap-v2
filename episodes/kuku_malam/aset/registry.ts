// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import kamar_tidur from './backgrounds/kamar_tidur';
import lantai_kamar from './backgrounds/lantai_kamar';
import pintu_kamar from './backgrounds/pintu_kamar';
import seprai_pagi from './backgrounds/seprai_pagi';
import teras_belakang from './backgrounds/teras_belakang';
import daun_depan from './props/daun_depan';
import gunting_kuku from './props/gunting_kuku';
import jari from './props/jari';
import kuku from './props/kuku';
import tangan from './props/tangan';
import makhluk from './characters/makhluk';
import nenek from './characters/nenek';
import pria from './characters/pria';

export const backgrounds: AssetMap = {
  kamar_tidur,
  lantai_kamar,
  pintu_kamar,
  seprai_pagi,
  teras_belakang,
};

export const props: AssetMap = {
  daun_depan,
  gunting_kuku,
  jari,
  kuku,
  tangan,
};

export const characters: AssetMap = {
  makhluk,
  nenek,
  pria,
};
