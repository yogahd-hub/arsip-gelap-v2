// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import roban from './backgrounds/roban';
import batang_depan from './props/batang_depan';
import kuntilanak from './props/kuntilanak';
import pocong from './props/pocong';
import tangan from './props/tangan';

export const backgrounds: AssetMap = {
  roban,
};

export const props: AssetMap = {
  batang_depan,
  kuntilanak,
  pocong,
  tangan,
};

export const characters: AssetMap = {
};
