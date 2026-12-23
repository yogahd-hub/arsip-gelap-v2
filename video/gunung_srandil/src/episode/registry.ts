// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import srandil from './backgrounds/srandil';
import akar_depan from './props/akar_depan';
import batu_depan from './props/batu_depan';
import genderuwo from './props/genderuwo';
import kuntilanak from './props/kuntilanak';
import motor from './props/motor';
import pemuda from './props/pemuda';

export const backgrounds: AssetMap = {
  srandil,
};

export const props: AssetMap = {
  akar_depan,
  batu_depan,
  genderuwo,
  kuntilanak,
  motor,
  pemuda,
};

export const characters: AssetMap = {
};
