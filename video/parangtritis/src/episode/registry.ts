// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import parangtritis from './backgrounds/parangtritis';
import bambu_depan from './props/bambu_depan';
import kuntilanak from './props/kuntilanak';
import pocong from './props/pocong';
import semak_depan from './props/semak_depan';

export const backgrounds: AssetMap = {
  parangtritis,
};

export const props: AssetMap = {
  bambu_depan,
  kuntilanak,
  pocong,
  semak_depan,
};

export const characters: AssetMap = {
};
