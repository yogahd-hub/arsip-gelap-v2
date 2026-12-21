// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import pendem from './backgrounds/pendem';
import jeruji_depan from './props/jeruji_depan';
import kuntilanak from './props/kuntilanak';
import pengunjung from './props/pengunjung';
import pocong from './props/pocong';

export const backgrounds: AssetMap = {
  pendem,
};

export const props: AssetMap = {
  jeruji_depan,
  kuntilanak,
  pengunjung,
  pocong,
};

export const characters: AssetMap = {
};
