// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import saranjana from './backgrounds/saranjana';
import genderuwo from './props/genderuwo';
import kuntilanak from './props/kuntilanak';
import mobil from './props/mobil';
import semak_depan from './props/semak_depan';
import sopir from './props/sopir';
import tiang_depan from './props/tiang_depan';

export const backgrounds: AssetMap = {
  saranjana,
};

export const props: AssetMap = {
  genderuwo,
  kuntilanak,
  mobil,
  semak_depan,
  sopir,
  tiang_depan,
};

export const characters: AssetMap = {
};
