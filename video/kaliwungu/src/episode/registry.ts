// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import kaliwungu from './backgrounds/kaliwungu';
import kabut_depan from './props/kabut_depan';
import kuntilanak from './props/kuntilanak';
import pagar_depan from './props/pagar_depan';
import penumpang from './props/penumpang';
import pocong from './props/pocong';

export const backgrounds: AssetMap = {
  kaliwungu,
};

export const props: AssetMap = {
  kabut_depan,
  kuntilanak,
  pagar_depan,
  penumpang,
  pocong,
};

export const characters: AssetMap = {
};
