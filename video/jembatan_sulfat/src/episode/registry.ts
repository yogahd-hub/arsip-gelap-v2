// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import jembatan from './backgrounds/jembatan';
import sungai from './backgrounds/sungai';
import kuntilanak from './props/kuntilanak';
import pejalan from './props/pejalan';
import pocong from './props/pocong';

export const backgrounds: AssetMap = {
  jembatan,
  sungai,
};

export const props: AssetMap = {
  kuntilanak,
  pejalan,
  pocong,
};

export const characters: AssetMap = {
};
