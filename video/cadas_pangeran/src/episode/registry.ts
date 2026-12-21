// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import cadas from './backgrounds/cadas';
import akar_depan from './props/akar_depan';
import genderuwo from './props/genderuwo';
import pocong from './props/pocong';
import semak_depan from './props/semak_depan';

export const backgrounds: AssetMap = {
  cadas,
};

export const props: AssetMap = {
  akar_depan,
  genderuwo,
  pocong,
  semak_depan,
};

export const characters: AssetMap = {
};
