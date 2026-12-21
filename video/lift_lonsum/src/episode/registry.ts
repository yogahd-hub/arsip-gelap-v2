// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import gedung_luar from './backgrounds/gedung_luar';
import interior from './backgrounds/interior';
import lift from './backgrounds/lift';
import kuntilanak from './props/kuntilanak';
import pocong from './props/pocong';
import teralis_depan from './props/teralis_depan';

export const backgrounds: AssetMap = {
  gedung_luar,
  interior,
  lift,
};

export const props: AssetMap = {
  kuntilanak,
  pocong,
  teralis_depan,
};

export const characters: AssetMap = {
};
