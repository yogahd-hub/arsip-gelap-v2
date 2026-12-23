// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import jalan_taman from './backgrounds/jalan_taman';
import kaki_patung from './backgrounds/kaki_patung';
import langit_bawah from './backgrounds/langit_bawah';
import perunggu_arsip from './backgrounds/perunggu_arsip';
import peta_maluku from './backgrounds/peta_maluku';
import taman_maluku from './backgrounds/taman_maluku';
import patung from './props/patung';
import stang_motor from './props/stang_motor';

export const backgrounds: AssetMap = {
  jalan_taman,
  kaki_patung,
  langit_bawah,
  perunggu_arsip,
  peta_maluku,
  taman_maluku,
};

export const props: AssetMap = {
  patung,
  stang_motor,
};

export const characters: AssetMap = {
};
