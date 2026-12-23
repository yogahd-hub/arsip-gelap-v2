// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import emen from './backgrounds/emen';
import kuntilanak from './props/kuntilanak';
import mobil from './props/mobil';
import pocong from './props/pocong';
import spion_depan from './props/spion_depan';

export const backgrounds: AssetMap = {
  emen,
};

export const props: AssetMap = {
  kuntilanak,
  mobil,
  pocong,
  spion_depan,
};

export const characters: AssetMap = {
};
