// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import detail_motor from './backgrounds/detail_motor';
import kabin_mobil from './backgrounds/kabin_mobil';
import makam_layang from './backgrounds/makam_layang';
import terowongan from './backgrounds/terowongan';
import kuntilanak from './props/kuntilanak';

export const backgrounds: AssetMap = {
  detail_motor,
  kabin_mobil,
  makam_layang,
  terowongan,
};

export const props: AssetMap = {
  kuntilanak,
};

export const characters: AssetMap = {
};
