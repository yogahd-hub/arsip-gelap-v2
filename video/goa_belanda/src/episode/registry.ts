// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import goabelanda from './backgrounds/goabelanda';
import ambang_depan from './props/ambang_depan';
import genderuwo from './props/genderuwo';
import kuntilanak from './props/kuntilanak';
import pemuda from './props/pemuda';
import tiang_depan from './props/tiang_depan';

export const backgrounds: AssetMap = {
  goabelanda,
};

export const props: AssetMap = {
  ambang_depan,
  genderuwo,
  kuntilanak,
  pemuda,
  tiang_depan,
};

export const characters: AssetMap = {
};
