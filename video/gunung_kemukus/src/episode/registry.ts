// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import kemukus from './backgrounds/kemukus';
import dahan_depan from './props/dahan_depan';
import genderuwo from './props/genderuwo';
import kuntilanak from './props/kuntilanak';
import motor from './props/motor';
import pemuda from './props/pemuda';
import tiang_depan from './props/tiang_depan';

export const backgrounds: AssetMap = {
  kemukus,
};

export const props: AssetMap = {
  dahan_depan,
  genderuwo,
  kuntilanak,
  motor,
  pemuda,
  tiang_depan,
};

export const characters: AssetMap = {
};
