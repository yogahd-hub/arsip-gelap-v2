// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import sasaksaat from './backgrounds/sasaksaat';
import kuntilanak from './props/kuntilanak';
import pintu_depan from './props/pintu_depan';
import pocong from './props/pocong';

export const backgrounds: AssetMap = {
  sasaksaat,
};

export const props: AssetMap = {
  kuntilanak,
  pintu_depan,
  pocong,
};

export const characters: AssetMap = {
};
