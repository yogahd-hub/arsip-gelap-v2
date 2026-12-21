// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import benteng from './backgrounds/benteng';
import sel from './backgrounds/sel';
import jeruji_depan from './props/jeruji_depan';
import kuntilanak from './props/kuntilanak';
import pengunjung from './props/pengunjung';
import pocong from './props/pocong';
import tangan_juru from './props/tangan_juru';

export const backgrounds: AssetMap = {
  benteng,
  sel,
};

export const props: AssetMap = {
  jeruji_depan,
  kuntilanak,
  pengunjung,
  pocong,
  tangan_juru,
};

export const characters: AssetMap = {
};
