// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import cemorosewu from './backgrounds/cemorosewu';
import cemara_depan from './props/cemara_depan';
import genderuwo from './props/genderuwo';
import kuntilanak from './props/kuntilanak';
import semak_depan from './props/semak_depan';

export const backgrounds: AssetMap = {
  cemorosewu,
};

export const props: AssetMap = {
  cemara_depan,
  genderuwo,
  kuntilanak,
  semak_depan,
};

export const characters: AssetMap = {
};
