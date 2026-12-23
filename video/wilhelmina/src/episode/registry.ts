// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import wilhelmina from './backgrounds/wilhelmina';
import ceruk_depan from './props/ceruk_depan';
import genderuwo from './props/genderuwo';
import kabut_depan from './props/kabut_depan';
import kuntilanak from './props/kuntilanak';
import pemuda from './props/pemuda';

export const backgrounds: AssetMap = {
  wilhelmina,
};

export const props: AssetMap = {
  ceruk_depan,
  genderuwo,
  kabut_depan,
  kuntilanak,
  pemuda,
};

export const characters: AssetMap = {
};
