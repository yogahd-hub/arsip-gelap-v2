// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import lawang_dalam from './backgrounds/lawang_dalam';
import lawang_luar from './backgrounds/lawang_luar';
import ruang_bawah from './backgrounds/ruang_bawah';
import kaca_jendela from './props/kaca_jendela';
import pilar_depan from './props/pilar_depan';
import kunti from './characters/kunti';

export const backgrounds: AssetMap = {
  lawang_dalam,
  lawang_luar,
  ruang_bawah,
};

export const props: AssetMap = {
  kaca_jendela,
  pilar_depan,
};

export const characters: AssetMap = {
  kunti,
};
