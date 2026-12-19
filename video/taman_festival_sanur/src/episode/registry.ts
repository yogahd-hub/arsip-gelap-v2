// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import pantai from './backgrounds/pantai';
import taman from './backgrounds/taman';
import genderuwo from './props/genderuwo';
import kuntilanak from './props/kuntilanak';

export const backgrounds: AssetMap = {
  pantai,
  taman,
};

export const props: AssetMap = {
  genderuwo,
  kuntilanak,
};

export const characters: AssetMap = {
};
