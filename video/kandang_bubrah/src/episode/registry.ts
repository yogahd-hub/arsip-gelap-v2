// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import kandang from './backgrounds/kandang';
import bambu_depan from './props/bambu_depan';
import genderuwo from './props/genderuwo';
import pocong from './props/pocong';
import tukang from './props/tukang';

export const backgrounds: AssetMap = {
  kandang,
};

export const props: AssetMap = {
  bambu_depan,
  genderuwo,
  pocong,
  tukang,
};

export const characters: AssetMap = {
};
